"""How a session is launched: `Launch`, its command line and environment, the input listener,
and the files a saved state carries.

Headless is `-set "sdl videodriver=dummy"`: unlike `-silent` it keeps real audio, and
`-silent` exits after AUTOEXEC.BAT.

Every launch is bounded: DOSBox-X does not refuse an option it does not know (`-loadstate 1`
never returns), so a bad flag hangs, and the bound is all that ends it.

Caller strings land in argv. `validate` checks the conf when one is given, the cwd, the
logfile directory, the flags and the bound; `start` has made the two directories absolute
and created them; `program` is a DOS command line and is not inspected. No shell is
involved, so a caller string is one argument.
"""

from __future__ import annotations

import hashlib
import lzma
import os
import socket
import struct
import sys
import zipfile
import zlib
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from scry_core import reply_contract as contract
from scry_core import state_files, window_words
from scry_core import vocabulary as vocab
from scry_core import window as core_window
from scry_core.reply_contract import Invalid

from scry_dosbox_x import binary as binaries
from scry_dosbox_x import conf as dconf
from scry_dosbox_x import control, paths

# A ceiling as well as a floor: a bound so large it bounds nothing is no bound.
MAX_SECONDS = 4 * 60 * 60
INPUT_PORT_MIN, INPUT_PORT_MAX = 1024, 65535


#: The emulator's `[log]` categories, as its `LOG::Init` registers them, and the levels its
#: `ParseEnableSetting` reads (`true` and `false` are older spellings of `normal` and `error`).
LOG_CATEGORIES = ("vga", "vgagfx", "vgamisc", "int10", "sblaster", "dma_control", "fpu", "cpu",
                  "paging", "fcb", "files", "ioctl", "exec", "dosmisc", "pit", "keyboard", "pic",
                  "mouse", "bios", "gui", "misc", "io", "pci", "sst")
LOG_LEVELS = ("debug", "normal", "warn", "error", "fatal", "never")


@dataclass
class Launch:
    """Everything a session needs to be reproducible, resolved before it is launched."""

    # None runs DOSBox-X's own default configuration, its config file unread.
    conf: Path | None
    cwd: Path
    seconds: int
    # The window a watched start asked for; None is a headless run.
    window: core_window.WindowRequest | None = None
    # Every flag but placement, so a headless session carries them too.
    flags: list[str] = field(default_factory=list)
    # `[dos] break on int3`: a guest's own `int 3` stops at the debugger.
    break_on_int3: bool = False
    program: str | None = None
    capture_video: bool = False
    captures_dir: Path | None = None
    logfile: Path | None = None
    # `[log]` category -> level, each a `-set log <category>=<level>`.
    log_categories: dict[str, str] = field(default_factory=dict)
    # The absolute path `start` resolved; the bare name is the PATH's.
    binary: str = binaries.EXECUTABLE_NAME
    # The `.app` the caller named instead of an executable; empty goes through `Popen`.
    bundle: str = ""
    # TCP port the emulator's COM1 dials, read by `guest/SCRY.COM`; 0 takes a free one.
    input_port: int | None = None
    # Chosen once at `start`, so later replies name the drive used.
    stub_drive: str = ""
    background: bool = True
    # The `-savedir` slot directory; `start` names it (the session's scratch if none is given).
    state_dir: Path | None = None
    # The conf that gives an app bundle its working directory (`write_working_conf`).
    working_conf: Path | None = None
    control_port: int | None = None
    # Whether the build's debugger runs with no screen (`binaries.debugger_headless`), and which
    # optional debugger commands it has (`binaries.debugger_commands`), read once at `start`.
    debugger_headless: bool = False
    debugger_commands: frozenset[str] = frozenset()
    core: str = "auto"            # `conf.cpu_core`, read once at `start`

    @property
    def watched(self) -> bool:
        return self.window is not None


def _short(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:16]


def digest(path: Path) -> str:
    """A short content digest of the conf."""
    return _short(path.read_bytes())


_digests: dict[Path, tuple[tuple[int, int, int], str]] = {}


def current_digest(path: Path) -> str:
    """`digest`, re-read only when the file's size, mtime or inode moved: every reply carries it."""
    st = path.stat()
    key = (st.st_size, st.st_mtime_ns, st.st_ino)
    seen = _digests.get(path)
    if seen is None or seen[0] != key:
        seen = _digests[path] = (key, digest(path))
    return seen[1]


def fingerprint(conf: Path) -> str:
    """`digest`, or of the path's own name once the conf is gone."""
    return digest(conf) if conf.exists() else _short(str(conf).encode())


def build_argv(launch: Launch) -> list[str]:
    """The command line: our options with the caller's values, then the caller's `flags`."""
    argv = [launch.binary]
    if launch.conf is not None:
        argv += ["-conf", str(launch.conf)]
    elif launch.working_conf is None:
        # Built-in defaults, not the host's file; it skips every `-conf`, the working one too.
        argv += ["-defaultconf"]
    argv += ["-time-limit", str(launch.seconds),
             "-break-start", "-fastlaunch", binaries.NO_FOLDER_PROMPT,
             # With a program loaded a TERM raises a quit dialog nobody answers.
             "-set", "dosbox quit warning=false"]
    # A debugger with no screen needs no terminal or console to stop at `-break-start`; a build
    # without the option is given one (`process`).
    if launch.debugger_headless:
        argv += ["-set", "dosbox debugger headless=true"]
    # With `saveremark` on, `Save state` opens a dialog that hangs the window.
    argv += ["-set", "dosbox saveremark=false"]
    if launch.working_conf is not None:
        argv += ["-conf", str(launch.working_conf)]
    if launch.state_dir is not None:
        argv += ["-savedir", str(launch.state_dir)]
    if launch.window is None:
        argv += ["-set", "sdl videodriver=dummy"]
    else:
        argv += window_words.dosbox_x(launch.window)
    if launch.break_on_int3:
        argv += ["-set", "dos break on int3=true"]
    if launch.logfile is not None:
        argv += ["-set", f"log logfile={launch.logfile}"]
    for category, level in launch.log_categories.items():
        argv += ["-set", f"log {category}={level}"]
    if launch.input_port is not None:
        # The integration device is read from `[cpu]`; under `[dosbox]` it is ignored.
        # `transparent`: else the nullmodem takes a 0xFF as its own escape.
        argv += ["-set", "cpu integration device=true",
                 "-set", f"serial serial1=nullmodem server:{INPUT_HOST} port:{launch.input_port} "
                         "transparent:1"]
    if launch.captures_dir is not None:
        argv += ["-set", f"dosbox captures={launch.captures_dir}"]
    if launch.control_port is not None:
        argv += ["-set", f"dosbox mcp_server={launch.control_port}"]
    # After every `-set` of ours, so the caller's of the same key wins.
    argv += launch.flags
    if launch.program:
        # DX-CAPTURE is the only capture with nobody at the keyboard. `-c` runs after the
        # conf's `[autoexec]`, so a conf ending in `exit` never reaches `program`.
        cmd = f"DX-CAPTURE /V {launch.program}" if launch.capture_video else launch.program
        if launch.input_port is not None:
            # The stub goes in first so the program finds it resident.
            drive = launch.stub_drive or stub_drive(launch.conf)
            argv += ["-c", f'mount {drive} "{GUEST_DIR}"', "-c", f"{drive}:\\{STUB_FILE}"]
        argv += ["-c", cmd]
    return argv


GUEST_DIR = Path(__file__).resolve().with_name("guest")
#: The resident stub the input route runs in the guest (`guest/scry.asm`).
STUB_FILE = "SCRY.COM"
# Drives for the stub: late first, where a conf rarely mounts, never one its `[autoexec]` mounted.
STUB_DRIVES = "YXWVUTSRQPONMLKJIHGFED"
#: The one wording `start`, `run_to` and `breakpoint_at` share.
DYNAMIC_CORE_BREAKPOINTS = (
    "this session runs the dynamic core, which checks breakpoints only between compiled blocks, so "
    "a code breakpoint inside one can be passed over and a run that never reaches it proves "
    "nothing. Start on the normal core: `start(flags=[\"-set\", \"cpu core=normal\"])`")


def store_identity(launch: Launch) -> str:
    """What keys a guest's declarations: its conf (or, with none, the working directory its own
    configuration is read from), and the program run under it (its name, not its arguments),
    since one conf can run an application one day and a utility the next."""
    program = (launch.program or "").split(maxsplit=1)
    at = (str(launch.conf.resolve()) if launch.conf is not None
          else f"({launch.cwd.resolve()})")
    return at + (f"|{program[0].casefold()}" if program else "")


def is_dynamic(core: str) -> bool:
    """Whether `core` is a dynamic recompiler."""
    return core.startswith("dynamic")


AUTO_CORE_BREAKPOINTS = (
    "this session's core is auto: protected-mode code runs on the dynamic core, which checks "
    "breakpoints only between compiled blocks, so a code breakpoint there can be passed over. "
    "For a protected-mode program start on `flags=[\"-set\", \"cpu core=normal\"]`")

AUTO_CORE_TAPS = (
    "this session's core is auto: protected-mode code runs on the dynamic core, which the "
    "debugger refuses a new tap on and which this tap is not proved to see. For a "
    "protected-mode program start on `flags=[\"-set\", \"cpu core=normal\"]`")


def with_auto_core_tap_note(reply: dict[str, Any], launch: Launch) -> dict[str, Any]:
    """A tap's reply, its `note` carrying the auto core's limit when the session runs on it."""
    if launch.core != "auto":
        return reply
    return {**reply, "note": "; ".join(n for n in (reply.get("note"), AUTO_CORE_TAPS) if n)}


def with_dynamic_core_note(reply: dict[str, Any], launch: Launch) -> dict[str, Any]:
    """A code breakpoint's reply, its `note` carrying the core's limit (dynamic, or `auto`)."""
    limit = (DYNAMIC_CORE_BREAKPOINTS if is_dynamic(launch.core)
             else AUTO_CORE_BREAKPOINTS if launch.core == "auto" else None)
    if limit is None:
        return reply
    return {**reply, "note": "; ".join(n for n in (reply.get("note"), limit) if n)}


def stub_drive(conf: Path | None) -> str:
    """The first of `STUB_DRIVES` the conf leaves free, else a refusal."""
    mounted = dconf.conf_mounts(conf)
    free = [d for d in STUB_DRIVES if d not in mounted]
    if not free:
        raise Invalid("bad_argument",
            f"no drive from {STUB_DRIVES[0]}: to {STUB_DRIVES[-1]}: is free for the input stub: "
            f"the conf's [autoexec] mounts {', '.join(f'{d}:' for d in mounted)}. Leave one "
            f"unmounted, or load the stub from the conf (`G:\\{STUB_FILE}` after mounting this "
            f"package's guest directory) and run the program from there")
    return free[0]


INPUT_CONNECT_S = 8.0     # seconds to wait for the emulator's serial port to dial


INPUT_HOST = control.LOCAL_HOST


def launch_environment(background: bool, terminal: bool = False) -> dict[str, str]:
    """The spawn environment, the background hint set or removed by scry-core's.

    The terminal and its size go only to a debugger that draws on the terminal nobody reads:
    Windows' release build, handed `LINES` and `COLUMNS`, resizes its console and dies."""
    spawned = {k: v for k, v in os.environ.items() if k not in ("LINES", "COLUMNS")}
    if terminal:
        spawned.update(TERM="xterm-256color", LINES="50", COLUMNS="132")
    return core_window.launch_environment(spawned, background)


# On Windows DOSBox-X's `-version` opens a console and waits for a key: it never returns.
VERSION_PROBE_HANGS = sys.platform == "win32"


if sys.platform == "win32":
    def file_version(path: str) -> str | None:
        """The `FileVersion` of an executable's version resource; None when it has none."""
        import ctypes
        api = ctypes.windll.version
        size = api.GetFileVersionInfoSizeW(path, None)
        data = ctypes.create_string_buffer(size)
        if not size or not api.GetFileVersionInfoW(path, 0, size, data):
            return None
        where, length = ctypes.c_void_p(), ctypes.c_uint()
        if not api.VerQueryValueW(data, "\\VarFileInfo\\Translation", ctypes.byref(where),
                                  ctypes.byref(length)) or not where.value or length.value < 4:
            return None
        lang, page = struct.unpack("<HH", ctypes.string_at(where, 4))
        if not api.VerQueryValueW(data, f"\\StringFileInfo\\{lang:04x}{page:04x}\\FileVersion",
                                  ctypes.byref(where), ctypes.byref(length)) or not where.value:
            return None
        return ctypes.wstring_at(where.value, length.value).rstrip("\0") or None
else:
    def file_version(path: str) -> str | None:
        """Only a Windows executable has a version resource to read."""
        return None


def binary_facts(resolved: binaries.Resolved, seconds: float) -> dict[str, Any]:
    """The build's facts, its `-version` probe spawned behind and bounded; where that probe never
    returns, the version is read from the file."""
    if not VERSION_PROBE_HANGS:
        return binaries.facts(resolved, env=launch_environment(True), seconds=seconds)
    found = file_version(resolved.path)
    return {"binary": resolved.path, "binary_origin": resolved.origin,
            "version": (f"DOSBox-X version {found} (from the file's version resource: `-version` "
                        f"waits for a key on Windows)" if found else contract.unavailable(
                "DOSBox-X's `-version` on Windows waits for a key, so it is not run, and the "
                "file has no version resource"))}


def listen_input(port: int) -> socket.socket:
    """The input route's listener, up before the emulator exists; 0 takes any free port."""
    try:
        return control.listen_local(port)
    except OSError as e:
        if not port:
            raise Invalid("host_failed", f"the kernel would not hand out a free port for the "
                          f"input route ({e})") from None
        raise Invalid("host_failed", f"input_port {port} is already in use on this host ({e}): "
                      f"the session cannot listen there for the emulator. Pick another port, "
                      f"or omit it") from None


def accept_input(listener: socket.socket, seconds: float,
                  exited: Callable[[], int | None]) -> socket.socket:
    """The emulator's dial, accepted within the bound, then the listener closed."""
    port = listener.getsockname()[1]
    try:
        got = control.await_dial(listener, seconds, exited)
    finally:
        listener.close()
    if isinstance(got, int):
        raise Invalid("session_broken",
            f"the emulator exited (code {got}) before it dialled the serial input port {port}")
    if got is None:
        raise Invalid("session_broken",
            f"the emulator never dialled the serial input port {port} within {seconds}s: the "
                      f"serial input route cannot be used, and a guest polling that port with no "
                      f"client would block the emulator")
    got.setblocking(True)
    return got


# What a named argument owns, so `flags` cannot retune it, each with the argument that sets it.
OWNED_OPTIONS = {"-conf": "conf", "-time-limit": "session_seconds", "-break-start": "start",
                 "-savedir": "state_dir", "-c": "program", "-fullscreen": "fullscreen"}


OWNED_SETS = {"sdl videodriver": "shared", "sdl display": "display",
              "sdl windowposition": "display", "sdl fullscreen": "fullscreen",
              "sdl windowresolution": "size", "dos break on int3": "break_on_int3",
              "log logfile": "logfile", "serial serial1": "input_port",
              "cpu integration device": "input_port", "dosbox captures": "captures_dir",
              **{f"log {category}": "log_categories" for category in LOG_CATEGORIES}}


# Keys the session owns with no argument behind them: a caller's value would point the debugger
# channel where the session is not listening, or give a debugger that has no terminal a screen.
SESSION_SETS = {"dosbox mcp_server", "dosbox debugger headless"}


# A `-set` may carry no section; log categories stay out, as `cpu` is also a section.
_SECTIONLESS = {key.partition(" ")[2]: key for key in (*OWNED_SETS, *SESSION_SETS)
                if not key.startswith("log ") or key == "log logfile"}


def _set_key(token: str) -> str:
    """The `section key` a `-set` token names, with or without its section."""
    words, _ = dconf.split_set(token)
    for n in range(len(words), 1, -1):
        key = " ".join(words[:n])
        if key in OWNED_SETS or key in SESSION_SETS:
            return key
    for n in range(len(words), 0, -1):
        if (owned := _SECTIONLESS.get(" ".join(words[:n]))) is not None:
            return owned
    return " ".join(words)


def check_flags(flags: list[str]) -> None:
    """Argv tokens are separate non-empty strings, never a glued option and value; DOSBox-X
    hangs or ignores both. A token the session owns is refused with the argument that sets it."""
    for i, flag in enumerate(flags):
        if not isinstance(flag, str) or not flag:
            raise Invalid("bad_argument",
                f"flags must be separate non-empty strings; got {flag!r}")
        # An option is one word, a value may hold spaces.
        if flag.startswith("-") and flag.split() != [flag]:
            raise Invalid("bad_argument",
                f"{flag!r} is an option and a value GLUED into one token. "
                          f"They are separate argv entries -- ['-set', 'sdl "
                          f"display=1'], not ['-set \"sdl display=1\"'] -- because "
                          f"DOSBox-X does not refuse an argument it cannot parse, it "
                          f"hangs on it")
        if flag == "-set" and i + 1 >= len(flags):
            raise Invalid("bad_argument", f"flags: the `-set` at {i} has no token after it")
        owner = OWNED_OPTIONS.get(flag)
        if flag == "-set":
            token = str(flags[i + 1])
            key = _set_key(token)
            owner = OWNED_SETS.get(key)
            if key in SESSION_SETS:
                raise Invalid("bad_argument",
                    f"flags: the `-set` at {i} sets `{key}`, which every session sets "
                    f"for its own debugger channel; it is not the caller's to change")
            if owner is None and "=" not in token:
                raise Invalid("bad_argument",
                    f"flags: the `-set` at {i} is not followed by one `section key=value` "
                    f"token (or `key=value`). DOSBox-X ignores a `-set` with no `=` at rc 0, "
                    f"whether shredded or with the value after a space, so the setting would "
                    f"silently not apply")
        if owner is not None:
            raise Invalid("bad_argument",
                f"flags: {flag!r} at {i} sets what `{owner}` owns. Placed after this "
                f"server's own options it would quietly undo that argument, so set it "
                f"through `{owner}`")


def _judge_files(launch: Launch) -> None:
    """The conf (when one is given), cwd and logfile directory exist; the logfile collides with
    none of them."""
    if launch.conf is not None and not launch.conf.is_file():
        raise Invalid("bad_argument", f"conf: no conf at {launch.conf}: a session that cannot be "
                      f"reproduced is refused before it exists")
    if not launch.cwd.is_dir():
        # A missing cwd makes `Popen` raise after the pty is opened.
        raise Invalid("bad_argument",
            f"cwd: no working directory at {launch.cwd}: a DOSBox-X conf mounts "
                      f"relative paths, so the directory is part of what makes the "
                      f"session reproducible")
    logfile = launch.logfile
    if logfile is not None:
        # A link is judged by the file it names, the one the emulator opens.
        log = paths.resolved("logfile", logfile)
        if not log.parent.is_dir() or log.is_dir():
            # The emulator says nothing when it cannot open its log.
            named = f" (a link to {log})" if logfile.is_symlink() else ""
            raise Invalid("bad_argument",
                f"logfile: {logfile}{named} " + ("is a directory" if log.is_dir() else
                                                 f"has no directory {log.parent}")
                + ": the emulator would write its log nowhere and say nothing")
        if launch.conf is not None and log.exists() and log.samefile(launch.conf):
            raise Invalid("bad_argument",
                f"logfile: {logfile} is the conf {launch.conf}: the emulator opens its log "
                f"afresh, so it would write the log over the conf this session boots from")
    for name, folder in (("captures_dir", launch.captures_dir), ("state_dir", launch.state_dir)):
        if logfile is not None and folder is not None and _same_file(logfile, folder):
            raise Invalid("bad_argument", f"logfile: {logfile} is also the directory `start` "
                          f"creates for {name}")


def _same_file(logfile: Path, folder: Path) -> bool:
    """Whether `folder` is where `logfile` is written. Compared without regard to case: the
    log's name is lowercased and the directory's kept, and a volume may fold the two."""
    return str(folder).casefold() == str(logfile).casefold()


def validate(launch: Launch) -> None:
    if launch.bundle and sys.platform != "darwin":
        raise Invalid("bad_argument",
                      f"`binary` names {launch.bundle}, an app bundle, and `open` launches one on "
                      "macOS alone: name the executable instead, or run on a Mac")
    """Everything that makes a session refusable, decided before any process exists, so a
    removed guard fails a test instead of starting a real emulator."""
    try:
        _judge_files(launch)
    except (OSError, ValueError) as e:     # a stat refused (before 3.14 it raises, not answers)
        raise Invalid("bad_argument",
                      f"a path of this launch cannot be looked at: {e}") from None
    check_flags(launch.flags)
    if launch.seconds <= 0:
        raise Invalid("bad_argument", "a session without a bound is refused: DOSBox-X does not "
                      "reject an option it does not know, it hangs, so the bound "
                      "is the only thing that ends an abandoned session. Note that "
                      "`-time-limit 0` is not a short bound, it is none at all")
    if launch.seconds > MAX_SECONDS:
        raise Invalid("bad_argument", f"{launch.seconds}s is not a bound, it is a formality: the "
                      f"ceiling is {MAX_SECONDS}s. A limit large enough to outlast "
                      f"the day protects nothing")
    if launch.capture_video and not launch.program:
        raise Invalid("bad_argument",
            "capture_video needs a program to capture: DX-CAPTURE wraps a "
                      "PROGRAM and stops when it exits, so without one the flag "
                      "would be accepted and quietly do nothing")
    if launch.program and launch.input_port is not None:
        stub_drive(launch.conf)
    check_log_categories(launch.log_categories, launch.logfile is not None)
    if launch.input_port and not INPUT_PORT_MIN <= launch.input_port <= INPUT_PORT_MAX:
        raise Invalid("bad_argument",
            f"input_port is the TCP port the emulator's COM1 dials, between "
                      f"{INPUT_PORT_MIN} and {INPUT_PORT_MAX}; got {launch.input_port}")


def check_log_categories(categories: object, logfile: bool) -> None:
    """`start`'s `log_categories`: known categories at known levels, with a logfile to land in."""
    if not isinstance(categories, dict):
        raise Invalid("bad_argument", "log_categories maps a `[log]` category to its level")
    for category, level in categories.items():
        vocab.one_of("log_categories key", category, LOG_CATEGORIES)
        vocab.one_of(f"log_categories[{category!r}]", level, LOG_LEVELS)
    if categories and not logfile:
        raise Invalid("bad_argument", "log_categories writes the emulator's own lines into the "
                      "session log, and this session has no `logfile` to hold them")


# Members of a state ZIP that identify it without loading it; memory is in megabytes.
STATE_META = {"version": "DOSBox-X_Version", "program": "Program_Name",
              "machine": "Machine_Type", "memory_mb": "Memory_Size",
              "saved_at": "Time_Stamp"}


#: Where an app bundle's working directory is declared, beside its slots.
WORKING_CONF = "working-directory.conf"
#: The folder states go in, under the session's scratch when `start` is given no `state_dir`.
DEFAULT_STATE_SUBDIR = "save"


def default_state_dir(cwd: Path) -> Path:
    """Where states go for a Launch with no `state_dir` (one `start` did not make)."""
    return cwd / DEFAULT_STATE_SUBDIR


def write_working_conf(launch: Launch) -> Path:
    """The conf that puts an app bundle in `cwd`. `open` gives the app `/`, and DOSBox-X reads
    this setting from its conf files only, before any `-set` applies."""
    conf = state_dir_of(launch) / WORKING_CONF
    conf.parent.mkdir(parents=True, exist_ok=True)
    conf.write_text("[dosbox]\nworking directory option=force\n"
                    f"working directory default={launch.cwd}\n", encoding="utf-8")
    return conf


def state_dir_of(launch: Launch) -> Path:
    """Where this session's states are written and listed."""
    return launch.state_dir if launch.state_dir is not None else default_state_dir(launch.cwd)

#: A file in the state directory that is no state: said in its row, never refused.
NOT_A_STATE = "not a save state: the file is not a ZIP the emulator wrote"


def state_fields(meta: dict[str, object]) -> dict[str, object]:
    """`STATE_META`'s fields as a reply carries them."""
    out: dict[str, object] = {}
    for key, member in STATE_META.items():
        value = meta.get(key)
        if value is None:
            out[key] = contract.unavailable(f"the state carries no `{member}`")
        elif key == "memory_mb":
            out[key] = int(str(value)) if str(value).isdigit() else contract.unavailable(
                f"the state's `{member}` is {value!r}, not a count of megabytes")
        else:
            out[key] = value
    return out


def check_state_name(name: object) -> str:
    """The name a state is saved and loaded under."""
    name = state_files.check_state_name(name, "a file name under the state directory")
    if name.isdigit():          # `1` is the emulator's own slot file
        raise Invalid("bad_argument",
            f"a state name of digits only, {name!r}, is the emulator's own slot file name "
            f"(`{name}.sav`): add a letter")
    return name


def state_meta(path: Path) -> dict[str, object]:
    """What a state file says about itself, read off the ZIP. Anything that is no state ZIP
    gets a `note`, not a refusal."""
    if (why := state_files.not_a_state(path)) is not None:
        gone = contract.unavailable(why)
        return {"name": path.stem, "path": str(path), "bytes": gone, "note": why,
                **{key: gone for key in STATE_META}}
    out: dict[str, object] = {"name": path.stem, "path": str(path),
                              "bytes": path.stat().st_size}
    read: dict[str, object] = {}
    try:
        with zipfile.ZipFile(path) as z:
            names = set(z.namelist())
            for key, member in STATE_META.items():
                if member in names:
                    read[key] = z.read(member).decode("utf-8", errors="replace").strip()
    except zipfile.BadZipFile:
        out["note"] = NOT_A_STATE
        return {**out, **{key: contract.unavailable(NOT_A_STATE) for key in STATE_META}}
    except FileNotFoundError:
        raise      # gone since it was listed: the caller leaves it out
    # A member's decompressor raises its own: zlib's, LZMA's, and EOFError for a stream cut short.
    except (OSError, zlib.error, lzma.LZMAError, EOFError, NotImplementedError,
            RuntimeError) as e:
        why = f"the file could not be read: {e}"
        return {**out, "note": why, **{key: contract.unavailable(why) for key in STATE_META}}
    return {**out, **state_fields(read)}
