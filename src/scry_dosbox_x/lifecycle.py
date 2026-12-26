"""The bodies of the `start`, `window` and `close` tools, which the server registers."""

from __future__ import annotations

import os
import sys
import time
from collections.abc import Callable, Collection
from dataclasses import replace
from pathlib import Path
from typing import Any

from scry_core import log_marks, naming, narrowing, project_store, session_block, window_size
from scry_core import overlay as ov
from scry_core import reply_contract as contract
from scry_core import window as core_window

from scry_dosbox_x import (
    arming,
    hardware,
    inputs,
    knowledge,
    machine,
    paths,
    placement,
    run_state,
    running,
    sequence,
    start_symbols,
)
from scry_dosbox_x import binary as binaries
from scry_dosbox_x import conf as dconf
from scry_dosbox_x import debugger as dbg
from scry_dosbox_x import declarations as dec
from scry_dosbox_x import dos_calls as dos_calls_trace
from scry_dosbox_x import guest_files as guest
from scry_dosbox_x import launch as dlaunch
from scry_dosbox_x import presence as dpresence
from scry_dosbox_x import session as ds
from scry_dosbox_x import state as st
from scry_dosbox_x.state import STATE

#: How a refusal names the default state directory.
DEFAULT_STATE_DIR = ("the default state directory (the session's scratch, gone at `close`; "
                     "`state_dir` names another)")
#: The bound a session gets when neither the call nor a profile names one.
DEFAULT_SESSION_SECONDS = 3600


def _judge_window(wanted: core_window.WindowRequest | None, conf: Path | None,
                  flags: list[str]) -> core_window.WindowRequest | None:
    """What the conf's `sdl output` decides about the request: `surface` fills the display by
    switching its video mode, leaving the window off screen, and ignores a size. A watched window
    with no stated size gets the largest 4:3 one the usable area holds, where the output takes
    one and the conf gives none of its own."""
    if wanted is None:
        return None
    wanted = replace(wanted, dpi_aware=dconf.dpi_awareness(conf, flags))
    output = dconf.sdl_output(conf, flags)
    if wanted.fullscreen and output == "surface":
        raise ds.Invalid("bad_argument",
                         "`fullscreen` with `sdl output=surface` switches the display's video "
                         "mode and leaves the window off screen: leave `output` to the conf's "
                         "other choices (`opengl`, `openglnb`), or start with `fullscreen=false`")
    honoured = dconf.honours_window_size(output, sys.platform)
    if wanted.size is not None and not honoured:
        raise ds.Invalid("bad_argument",
                         f"`size` is ignored under `sdl output={output}` on this host: the window "
                         "would keep the conf's size. Use an OpenGL or Direct3D `output`, or "
                         "start without `size`")
    own = dconf.states_window_size(conf, flags)
    if not honoured or own:
        return wanted
    return core_window.fit_size(
        wanted, lambda usable, scale: window_size.aspect_fit((4, 3), usable, scale, sys.platform))


#: Ports only that device answers, for one the conf cannot move. A probe for a device's absence
#: needs every way of having it: any of the parallel ports, any disk controller.
SIGNATURES = {"adlib": (0x38A,), "disk": (0x1F0, 0x170, 0x1E8, 0x168, 0x3F2),
              "parallel": (0x378, 0x278, 0x3BC), "tandysound": (0xC1,)}
#: Never absent, or with no port that says so.
ALWAYS_INSTALLED = frozenset({"motherboard", "video", "gameport", "serial"})
DISK_SECTIONS = ("ide, primary", "ide, secondary", "ide, tertiary", "ide, quaternary",
                 "fdc, primary", "fdc, secondary")
#: The bases DOSBox-X takes for a card; another is replaced by its default.
SBLASTER_BASES = range(0x220, 0x2E1, 0x20)
GUS_BASES = (0x210, 0x220, 0x230, 0x240, 0x250, 0x260, 0x280, 0x2A0, 0x2C0, 0x2E0, 0x300)


def _said(launch: dlaunch.Launch, section: str, key: str) -> str:
    """`[section] key` as the conf or a `-set` states it, empty when neither does."""
    return dconf.setting(launch.conf, launch.flags, section, key, "")


def _base(text: str, default: int) -> int | None:
    """The port base `text` states, `default` when empty, None when it is no number."""
    try:
        return int(text, 16) if text else default
    except ValueError:
        return None


def _installed(session: ds.Session, launch: dlaunch.Launch) -> frozenset[str]:
    """The devices that may be there: every one the ports or the conf do not rule out. A card the
    conf moved is asked at its base, and whatever is left in doubt counts as there."""
    def answers(*ports: int) -> bool:
        return any(any(hardware.devices_at(session, p).values()) for p in ports)

    there = set(ALWAYS_INSTALLED)
    there.update(device for device, ports in SIGNATURES.items() if answers(*ports))
    if any("base:" in _said(launch, "parallel", f"parallel{n}") for n in range(1, 10)):
        there.add("parallel")
    if any(_said(launch, section, "io") for section in DISK_SECTIONS):
        there.add("disk")
    # An MPU-401 base DOSBox-X does not take, `0` included, is 0x330.
    moved = _base(_said(launch, "midi", "mpubase"), 0x330)
    if answers(*{0x330, moved or 0x330}):
        there.add("mpu401")
    gus = _base(_said(launch, "gus", "gusbase"), 0x240)
    # No Sound Blaster reaches 0x102 past the base; another device answering there is doubt.
    if gus is None or gus not in GUS_BASES or answers(gus + 0x102):
        there.add("gus")
    sb = _base(_said(launch, "sblaster", "sbbase"), 0x220)
    if sb is not None and 0xD2 <= sb <= 0xDE:      # the PC-98 spelling, which a PC translates
        sb = 0x200 + ((sb & 0xF) << 4)
    second = _said(launch, "sblaster2", "sbtype") not in ("", "none")
    if sb is None or sb not in SBLASTER_BASES or second:
        there.add("sblaster")
    elif sb == gus and "gus" in there:
        # The GUS answers every port of the card: only the conf can rule it out.
        if _said(launch, "sblaster", "sbtype") != "none":
            there.add("sblaster")
    elif answers(sb + 0xC):
        there.add("sblaster")
    return frozenset(there)


def _answering(session: ds.Session, scopes: tuple[str, ...],
               installed: frozenset[str]) -> frozenset[int]:
    """The ports that answer, of those where the base holds an installed device beside something
    else: the only ones whose name depends on it."""
    base = knowledge.base()
    ports = {p for e in base.entries()
             if e.kind == "port" and e.scope in scopes and e.device in installed
             and e.lo is not None and e.hi is not None for p in range(e.lo, e.hi + 1)}

    def contested(port: int) -> bool:
        held = naming.first_scope(scopes, lambda scope: base.covering("port", port, (scope,)))
        return any(e.device not in installed for e in held or [])

    return frozenset(p for p in sorted(ports) if contested(p)
                     and any(hardware.devices_at(session, p).values()))


def this_machine(session: ds.Session, launch: dlaunch.Launch
                 ) -> tuple[tuple[str, ...], frozenset[str] | None, frozenset[int]]:
    """The knowledge scopes of the machine just booted, its installed devices, None when they
    cannot be told, and `_answering`. Never refuses: names are no reason to fail a `start`."""
    try:
        model = machine.parse_emu_machine(session.command("EMU MACHINE"))
    except (ds.Invalid, machine.Unreadable):
        model = ""
    scopes = knowledge.TANDY_SCOPES if model.startswith("Tandy") else (knowledge.SCOPE,)
    # The signatures are a PC's, so an unread model knows nothing either.
    if not model or model.startswith(("PC-98", "FM Towns")) or not session.has(hardware.PORTINFO):
        return scopes, None, frozenset()
    try:
        installed = _installed(session, launch)
        return scopes, installed, _answering(session, scopes, installed)
    except ds.Invalid:
        return scopes, None, frozenset()


def _refuse_unreaped(session: ds.Session, cause: ds.Invalid) -> None:
    """A start that failed after the emulator was killed, if the kill did not reap it."""
    if session.reap_failed:
        raise ds.Invalid("session_broken", f"{cause} -- and worse, {session.reap_failed}, so an "
                         f"emulator may still be running. Check for a stray "
                         f"`dosbox-x` before starting again") from None


#: `start`'s arguments that hold paths, which a profile resolves against its store's base.
START_PATHS = ("conf", "cwd", "captures_dir", "logfile", "state_dir", "binary", "symbols",
               "guest_files")


def with_profile(profile: str, *, keys: Collection[str], arguments: dict[str, Any],
                 given: Collection[str]) -> tuple[dict[str, Any], dict[str, Any]]:
    """`arguments`, every one `start` takes, with the profile `profile` filling only the names
    `given` does not carry; and the reply's `profile` block. The store is looked for from this
    process's directory, then from `cwd`, which names the guest and not its repository."""
    starting = [os.getcwd()]
    cwd = str(arguments.get("cwd") or "")
    if cwd:
        starting.append(cwd)
    try:
        found = project_store.applied(profile, starting=starting, keys=keys,
                                      path_keys=START_PATHS, given=given, arguments=arguments)
    except ds.Invalid as e:
        if not cwd and not project_store.absolute(profile) and "searched" in e.fields:
            raise ds.Invalid(e.code, f"{e}. Pass `cwd` to name the repository that holds "
                             f"`.scry/`: a named profile is looked for only from this server's "
                             f"own directory and from `cwd`, so without one the recipe in the "
                             f"repository you are working in is never found",
                             **e.fields) from None
        raise
    return found.arguments, found.shown()


def start(conf: str, cwd: str, session_seconds: int | None, shared: bool,
          flags: list[str] | None, break_on_int3: bool,
          program: str, logfile: str, capture_video: bool, captures_dir: str,
          plan: list[dict[str, Any]] | None, settle_seconds: float | None, input_port: int,
          state_dir: str, binary: str, background: bool | None, presence: bool,
          overlay: ov.Overlay,
          dos_calls: bool, log_categories: dict[str, str] | None, guest_files: list[str] | None,
          progress: ds.Progress, ops: Callable[[], sequence.Ops], *, symbols: str = "",
          base_from: str = start_symbols.PROGRAM, display: int | None = None,
          fullscreen: bool | None = None, size: str | None = None) -> dict[str, Any]:
    """The body of the `start` tool; `ops` is the server's step vocabulary, for a `plan`."""
    # What neither the call nor a profile gave runs on a default, named back: DOSBox-X's own
    # configuration, this server's directory, and an hour.
    defaults = [name for name, fell_back in (("conf", not conf), ("cwd", not cwd),
                                             ("session_seconds", session_seconds is None))
                if fell_back]
    if not cwd:
        try:
            cwd = os.getcwd()
        except OSError as e:
            raise ds.Invalid("bad_argument",
                             f"cwd: this server's own directory cannot be read ({e}), so a start "
                             "with no `cwd` has none: pass `cwd`") from None
    if session_seconds is None:
        session_seconds = DEFAULT_SESSION_SECONDS
    layers = dpresence.overlay_of(overlay)
    # Paths first: refused before anything acts (an expired session closed, symbols forgotten).
    cwd_given = paths.absolute("cwd", cwd)
    conf_path = paths.absolute("conf", conf) if conf else None
    captures_path = paths.absolute("captures_dir", captures_dir) if captures_dir else None
    logfile_path = paths.dest_file("logfile", logfile) if logfile else None
    state_path = paths.absolute("state_dir", state_dir) if state_dir else None
    if binary:
        paths.absolute("binary", binary)
    guest_paths = guest.check_guest_files(guest_files)
    held = start_symbols.check(symbols, base_from)
    wanted = _judge_window(core_window.requested(shared, display, fullscreen, size,
                                                 emulator="dosbox-x"),
                           conf_path, list(flags or []))
    if STATE.session is not None:
        if STATE.session.alive():
            raise ds.Invalid("session_live", "a session is already live. `close` it first: two "
                             "emulators sharing one machine make every timing on it "
                             "a measurement of the neighbour as much as of the guest")
        # An expired session still owns its channel. Not consuming `reap_failed` is deliberate:
        # under `not alive()` `close()` never signals, so it is never set.
        STATE.session.close()
        STATE.session = None
        STATE.clear_running_state()     # its stop and its queue, whatever this start then does
    # A new process at a new base: the previous table must not survive, and `start` mostly
    # arrives with no session at all, so clearing only on the expired branch would miss it.
    STATE.forget_symbols()
    resolved = binaries.resolve(binary)
    commands_built = frozenset(binaries.debugger_commands(resolved.path))
    if dos_calls and dos_calls_trace.DOSTRACE not in commands_built:
        raise dbg.missing(dos_calls_trace.DOSTRACE, "`start(dos_calls=True)`")

    cwd_path = paths.resolved("cwd", cwd_given)
    launch = dlaunch.Launch(
        conf=conf_path, cwd=cwd_path, seconds=session_seconds,
        window=wanted,
        flags=list(flags or []),
        core=dconf.cpu_core(conf_path, list(flags or [])),
        break_on_int3=break_on_int3,
        program=program or None,
        capture_video=capture_video,
        captures_dir=captures_path,
        logfile=logfile_path,
        log_categories=dict(log_categories or {}),
        # Input reaches the guest through this socket alone.
        input_port=input_port,
        state_dir=(state_path if state_path is not None
                   else STATE.session_scratch() / dlaunch.DEFAULT_STATE_SUBDIR),
        binary=resolved.path,
        bundle=resolved.bundle or "",
        debugger_headless=binaries.debugger_headless(resolved.path),
        debugger_commands=commands_built,
        background=core_window.judge_background(background, shared),
    )
    dlaunch.validate(launch)
    if launch.program and launch.input_port is not None:
        launch = replace(launch, stub_drive=dlaunch.stub_drive(launch.conf))
    # Built before the emulator boots: a corrupt persisted file then fails as a clean INVALID
    # with nothing to clean up. Keyed by the resolved conf path, so two spellings are one identity.
    store = placement.to_invalid(lambda: dec.DeclarationStore(dlaunch.store_identity(launch)))
    # The emulator creates neither directory (a save into a missing one logs `SAVE_FAILED`).
    state_name = "state_dir" if state_path is not None else DEFAULT_STATE_DIR
    for name, made in (("captures_dir", launch.captures_dir), (state_name, launch.state_dir)):
        if made is not None:
            paths.make_directory(name, made)
    # The probe is part of the start: what it spends comes off the wait for the debugger.
    asked = time.monotonic()
    binary_facts = dlaunch.binary_facts(resolved, binaries.VERSION_TIMEOUT_S)
    # Taken before the emulator boots: a file the guest writes later is then never "before".
    STATE.guest_files = guest.take(guest_paths)
    # Windows: a start behind keeps the foreground where it is until its window is proved.
    with core_window.foreground_kept(launch.background and wanted is not None):
        session = ds.Session(launch)
        STATE.starting = session
        try:
            ready = session.wait_ready(
                timeout=max(run_state.READY_TIMEOUT_S - (time.monotonic() - asked), 0.0),
                progress=progress)
        except ds.Invalid as e:
            # Closed before the refusal goes out, or an emulator keeps running behind an INVALID.
            # `wait_ready` raising with the child alive is where a stray emulator is most likely.
            session.close(progress=progress)
            _refuse_unreaped(session, e)
            raise
        except BaseException:
            session.close(progress=progress)
            raise
        finally:
            STATE.starting = None
        STATE.session = session
        STATE.maps.started()
        STATE.store = store
        STATE.session_origin = STATE.origin()
        STATE.conf_fingerprint = (dlaunch.fingerprint(launch.conf)
                                  if launch.conf is not None else None)
        # Cleared first, or the clearing takes the first stop record with it.
        STATE.clear_running_state()
        if dos_calls:
            try:
                STATE.dos_calls = dos_calls_trace.begin(session)
            except BaseException as e:
                session.close(progress=progress)
                STATE.session = None
                STATE.store = None
                STATE.clear_running_state()
                if isinstance(e, ds.Invalid):
                    _refuse_unreaped(session, e)
                raise
        STATE.scopes, STATE.installed, STATE.answering = this_machine(session, launch)
        STATE.start_symbols = held
        # Before the park's survey, so the first stop lists them.
        rearm = arming.arm_at_start(session)
        running.observe_stop(session)     # the park at the debugger is the session's first stop
        STATE.found_stop_last = {}        # ...its own, and never a stop "on its own" beside it
        # A refusal here leaves the session live (its message says so): `window` and `close` act.
        seen: dict[str, Any] = {}
        try:
            if wanted is not None:
                proved = core_window.prove(session.pid, wanted)
                if not launch.background and sys.platform == "win32":
                    # DOSBox-X's SDL1 window opens without asking Windows for the foreground;
                    # one Windows keeps covered is answered as it is (`front` false).
                    where = core_window.host()
                    try:
                        proved = core_window.bring_front(session.pid, where, core_window.WAIT_S,
                                                         launched_behind=False)
                    except contract.Invalid:
                        proved = core_window.observe(session.pid, where)
                seen = {"window": proved.block()}
        finally:    # the live session a refusal leaves carries the presence it was asked for
            session.presence = dpresence.open_shown(session, presence, shared, layers)
            if capture_video:
                # DX-CAPTURE records the program from its first instruction to its exit.
                session.presence.recording("video", True)
    commands: dict[str, Any] = ({"debugger_commands": sorted(session.commands)}
                                if session.commands else {})
    channels: dict[str, Any] = {}
    if launch.logfile is not None:
        channels["logfile"] = str(launch.logfile)
    if STATE.dos_calls is not None:
        channels["dos_calls"] = str(STATE.dos_calls.path)
    if launch.log_categories:
        channels["log_categories"] = dict(launch.log_categories)
    if STATE.guest_files:
        channels["guest_files"] = [{"path": str(p), "before": f.shown()}
                                   for p, f in STATE.guest_files.items()]
    holding: dict[str, Any] = ({"symbols": {"held": held.path, "base_from": held.base_from,
                                            "checked": held.checked}}
                               if held is not None else {})
    started = st.reply(**st.process_facts(), shared=shared,
                       ready_after_s=ready, defaults=defaults,
                       argv=session.argv, **binary_facts,
                       **commands,
                       stub=str(dlaunch.GUEST_DIR / dlaunch.STUB_FILE),
                       input_port=contract.or_unavailable(session.launch.input_port,
                                                          "no input route was opened"),
                       background=launch.background, presence=dpresence.of(session).reply(),
                       **dpresence.overlay_shown(dpresence.of(session)),
                       **seen, **channels, **rearm,
                       **holding,
                       **_notes(launch))
    if not plan:
        return started
    # A failing plan leaves the session open where it stopped, as `perform` does.
    settle = sequence.SETTLE_DEFAULT_S if settle_seconds is None else settle_seconds
    # A PLAN DRIVES THE MACHINE as `perform` does, so the window is lit while it runs.
    with dpresence.of(session).driving():
        ran = sequence.run_steps(session, plan, settle, ops())
    return st.extend(ran, start={k: v for k, v in started.items()
                                 if k not in ("status", "session")})


def _notes(launch: dlaunch.Launch) -> dict[str, str]:
    """What `start` has to say beyond its facts: the dynamic core's limit, and a stub the conf runs
    that speaks another protocol than this server, which would only show at the first input."""
    said = [dlaunch.DYNAMIC_CORE_BREAKPOINTS] if dlaunch.is_dynamic(launch.core) else []
    said += [f"the conf runs {where}, a stub of protocol {proto}, and this server speaks "
             f"{inputs.STUB_PROTOCOL}: its first key or mouse call will be refused (`no_channel`); "
             f"mount this package's `guest` directory instead"
             for where, proto in dconf.stub_protocols(launch.conf, launch.cwd)
             if proto != inputs.STUB_PROTOCOL]
    return {"note": " ".join(said)} if said else {}


def window(session: ds.Session, front: bool) -> dict[str, Any]:
    """The body of the `window` tool: where the watched window is, brought forward on `front`."""
    fields = core_window.answer(session.pid, session.launch.window, front=front,
                                launched_behind=session.launch.background)
    size = fields.get("size")
    if (isinstance(size, dict) and size.get("matches") is False and session.parked
            and session.stop_count <= 1 and "note" not in fields):
        fields["note"] = ("the window takes the size asked at the guest's first video mode, so it "
                          "reads the emulator's own size until the guest has run: `resume` it and "
                          "read `window` again")
    return st.reply(**fields)


def presence_shown(session: ds.Session) -> bool | dict[str, Any]:
    """What `status` says of the presence: the session's, and unavailable once its emulator has
    ended, whatever the last delivery said."""
    if not session.alive():
        return contract.unavailable("the session's emulator has ended")
    return dpresence.of(session).reply()


def presence_facts(session: ds.Session) -> dict[str, Any]:
    """`status`' `presence`, and its `overlay` while the presence is drawn."""
    facts: dict[str, Any] = {"presence": presence_shown(session)}
    if session.alive():
        facts |= dpresence.overlay_shown(dpresence.of(session))
    return facts


CLOSE_HOW = ("close(detail=True) keeps the emulator's last words on a clean quit too; once a close "
             "has answered its output is gone (the logfile stays at its path)")


def _log_tail(session: ds.Session) -> str | dict[str, Any]:
    """The logfile's last words, or why there are none."""
    logfile = session.launch.logfile
    if logfile is None:
        return contract.unavailable("this session was started without a logfile")
    try:
        return log_marks.tail(Path(logfile))
    except OSError as e:
        return contract.unavailable(f"the logfile could not be read: {e}")


def close(progress: ds.Progress, detail: bool = False) -> dict[str, Any]:
    """The body of the `close` tool."""
    if STATE.session is None:
        none = contract.unavailable("no session was running")
        return st.reply(closed=False, ended_by="none", pid=none, exit_code=none,
                        note=session_block.NO_SESSION_CLOSE_NOTE)
    # Read before the session ends, so `pid` is the process this call ended.
    facts = st.process_facts()
    rc = STATE.session.close(progress=progress)
    # After the exit, so every file the emulator held is closed and flushed.
    left = {"guest_files": guest.at_close()} if STATE.guest_files else {}
    # Read after the exit so the tails hold what the emulator said on the way out.
    clean = STATE.session.ended_how == "quit" and rc == 0
    tails = narrowing.last_words(
        {"stdout_tail": STATE.session.stdout_tail(log_marks.TAIL_CHARS),
         "errorlog_tail": _log_tail(STATE.session)}, clean=clean, detail=detail, how=CLOSE_HOW)
    # Set only by the close: a SIGKILLed, unreaped child has no exit code.
    unreaped = STATE.session.reap_failed
    drained = STATE.session.drain_failure
    ended_by = STATE.session.ended_how
    outside = STATE.session.outside_kill_note()
    STATE.session = None
    STATE.forget_symbols()
    STATE.clear_running_state()
    exit_code = contract.or_unavailable(
        None if unreaped else rc,
        f"the emulator was SIGKILLed and not reaped ({unreaped}): it may still be on the "
        f"machine" if unreaped else "the emulator's exit code could not be read")
    notes = [f"the emulator's output reader: {drained}"] if drained else []
    if outside:
        notes.append(outside)
    return {"status": "ok", "closed": True, **facts, "ended_by": ended_by,
            "exit_code": exit_code, **tails, **left,
            **({"note": " ".join(notes)} if notes else {}),
            "session": st.session_block()}
