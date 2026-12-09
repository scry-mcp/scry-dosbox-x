"""Save states through the debugger's own commands, `SAVESTATE <file>` and `LOADSTATE <file>`
over the debugger channel (a DOSBox-X that carries them). They need the debugger stopped, so
a running guest is stopped for them and released again. A state is a
ZIP naming its `Program_Name`, `Machine_Type`, `Memory_Size`, `Time_Stamp` and
`DOSBox-X_Version`. The tools are `state_write(method="save", name)`, `state_write(method="load",
name)` and `state_list`; the
`snapshot` tool, which shares their doubles, is here too."""
from __future__ import annotations

import asyncio
import dataclasses
import struct
import threading
import time
import zipfile
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast

import pytest
from scry_core import cancel
from scry_core.host_program import MODE_BITS, POSIX_NAMES
from window_double import window_if

from scry_dosbox_x import binary as binaries
from scry_dosbox_x import debugger as dbg
from scry_dosbox_x import inputs, server
from scry_dosbox_x import launch as dlaunch
from scry_dosbox_x import mcp as dosbox_mcp
from scry_dosbox_x import pointer as dpointer
from scry_dosbox_x import session as ds
from scry_dosbox_x import state as dstate

META = {"DOSBox-X_Version": "DOSBox-X 2026.08.02 (SDL2)", "Program_Name": "PROBE",
        "Machine_Type": "svga_s3", "Memory_Size": "16", "Time_Stamp": "2026-09-10 03:58",
        "Save_Remark": ""}


def write_state(path: Path, **meta: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as z:
        for k, v in {**META, **meta}.items():
            z.writestr(k, v)
        z.writestr("Memory", b"\0" * 64)
    return path


class Channel:
    """The emulator's end of the debugger channel as a build carrying the two commands answers
    them: a save writes the file, a load reads it; `carries=False` answers as a build without
    them."""

    def __init__(self, session: StateFake, carries: bool = True) -> None:
        self.session, self.carries = session, carries
        self.sent: list[str] = []
        self.refuse = ""                     # the emulator's own refusal, when set
        self.logged: list[str] = []          # what its log says before the refusal
        self.partial = False                 # a failed save leaves a half-written file
        self.raises: ds.Invalid | None = None

    def request(self, command: str, seconds: float = 5.0,
                poll: Any = None, *, unless_silent: bool = False) -> tuple[bool, list[str]]:
        self.sent.append(command)
        assert self.session.parked, "a state command was sent with the guest running"
        if poll is not None:
            poll()                           # the wait for the reply polls, as the real one
        verb, _, path = command.removeprefix("EXEC ").partition(" ")
        if self.raises is not None:
            raise self.raises
        if not self.carries:
            return False, ["*** Debugger command not recognized"]
        if self.refuse:
            if self.partial:
                Path(path).write_bytes(b"PK half")
            return False, [*self.logged, f"DEBUG: {verb} {self.refuse}"]
        if verb == "SAVESTATE":
            write_state(Path(path))
            return True, [f"DEBUG: Saved {path}"]
        log = self.session.launch.logfile
        if log is not None:
            with log.open("a", encoding="utf-8") as fh:
                fh.write("Bochs port E9h: after the load\n")
        return True, [f"DEBUG: Loaded {path}"]


class StateFake:
    """The seams `state_write(method="save")`/`state_write(method="load")` rest on: the launch,
    whether the machine is parked,
    the break-in and the release, and the channel. The helpers are the REAL ones."""

    def __init__(self, state_dir: Path, *, parked: bool = True, carries: bool = True,
                 watched: bool = False) -> None:
        self.launch = dlaunch.Launch(conf=state_dir.parent / "g.conf", cwd=state_dir.parent,
                                seconds=60, window=window_if(watched), state_dir=state_dir)
        self.parked = parked
        self.control = Channel(self, carries)
        self.moves: list[str] = []
        self.altered = False
        self.machine_replaced = False
        self.pointer_owed: dpointer.Owed | None = None
        self._link: Any = None
        self.keys_held: set[str] = set()
        self._held_by_state: dict[str, set[str]] = {}
        self.stop_count = 0
        self.halts_on_release = False
        self.release_s = 0.0
        self.release_raises: BaseException | None = None
        self.break_raises: ds.Invalid | None = None
        self.lives = True
        self.commands = frozenset(binaries.COMMANDS)

    def has(self, command: str) -> bool:
        return command in self.commands

    def at_debugger(self) -> bool:
        return self.parked

    def exec(self, command: str, seconds: float | None = None) -> tuple[bool, list[str]]:
        """The real `exec`'s own request, its survey cache aside."""
        return dbg.exec_lines(cast(ds.Session, self), command, seconds)

    def break_in(self, seconds: float = 5.0) -> float:
        if self.break_raises is not None:
            raise self.break_raises
        self.moves.append("break")
        self.parked = True
        return 0.05

    def resume(self) -> dict[str, object]:
        self.moves.append("resume")
        time.sleep(self.release_s)
        if self.release_raises is not None:
            raise self.release_raises
        self.parked = self.halts_on_release
        return {"halted": self.halts_on_release}

    def alive(self) -> bool:
        return self.lives


    def state(self, *, unless_silent: bool = False) -> dict[str, object]:
        return {"alive": True, "running": not self.parked, "altered": self.altered}

    e9_mark = ds.Session.e9_mark
    state_dir = ds.Session.state_dir
    state_command = ds.Session.state_command
    save_state = ds.Session.save_state
    load_state = ds.Session.load_state
    state_list = ds.Session.state_list


def as_session(fake: StateFake) -> ds.Session:
    return cast(ds.Session, fake)


@pytest.fixture(autouse=True)
def clean_session() -> Any:
    dstate.STATE.session = None
    dstate.STATE.clear_running_state()
    yield
    dstate.STATE.session = None
    dstate.STATE.clear_running_state()


def test_the_launch_turns_the_remark_dialog_off_and_names_the_save_directory(
        tmp_path: Path) -> None:
    """With `saveremark` at its default a save opens a dialog that takes the window
    away and writes nothing. So every session turns it off, and the slot directory is the
    caller's `state_dir`, passed as the option the build documents."""
    argv = dlaunch.build_argv(dlaunch.Launch(conf=tmp_path / "g.conf", cwd=tmp_path, seconds=60,
                                   state_dir=tmp_path / "states"))
    assert argv[argv.index("-savedir") + 1] == str(tmp_path / "states")
    i = argv.index("dosbox saveremark=false")
    assert argv[i - 1] == "-set"
    plain = dlaunch.build_argv(dlaunch.Launch(conf=tmp_path / "g.conf", cwd=tmp_path, seconds=60))
    assert "-savedir" not in plain and "dosbox saveremark=false" in plain


def test_state_save_sends_savestate_of_the_named_file_and_reads_it_back(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    out = ds.Session.save_state(as_session(fake), "boot", 5.0)
    dest = tmp_path / "save" / "boot.sav"
    assert fake.control.sent == [f"EXEC SAVESTATE {dest}"]
    assert out["name"] == "boot" and Path(str(out["path"])) == dest and dest.is_file()
    assert out["program"] == "PROBE" and out["saved_at"] == "2026-09-10 03:58"
    assert out["machine"] == "svga_s3" and out["memory_mb"] == 16
    assert out["version"] == "DOSBox-X 2026.08.02 (SDL2)" and cast(int, out["bytes"]) > 0
    assert out["paused"] is False and fake.moves == [], "a parked machine is left parked"
    assert fake.altered is False, "saving alters nothing"
    with pytest.raises(ds.Invalid, match="already exists"):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    with pytest.raises(ds.Invalid, match="letter or digit"):
        ds.Session.save_state(as_session(fake), "_", 5.0)
    assert len(fake.control.sent) == 1, "a refused save sends nothing"


def test_a_running_guest_is_stopped_for_the_command_and_released_again(tmp_path: Path) -> None:
    """The commands need the debugger stopped (a load replaces the timer's tick handlers, and
    the channel is served from one while the guest runs), so the session breaks in, sends,
    and releases: the machine is left as it was found, and `paused` says it was stopped."""
    fake = StateFake(tmp_path / "save", parked=False)
    out = ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert out["paused"] is True and fake.moves == ["break", "resume"] and fake.parked is False
    loaded = ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert loaded["paused"] is True and fake.moves[2:] == ["break", "resume"]
    fake.control.refuse = "failed: x (the log says why)"
    with pytest.raises(ds.Invalid):
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert fake.moves[4:] == ["break", "resume"], "released again even when the load is refused"


def test_a_dangling_link_named_like_the_state_is_refused_and_nothing_written_through(
        tmp_path: Path) -> None:
    """A dangling link at `<state_dir>/<name>.sav` is a file there, or the save would land
    wherever it points."""
    fake = StateFake(tmp_path / "save")
    target = tmp_path / "elsewhere" / "theirs.sav"
    (tmp_path / "save").mkdir(exist_ok=True)
    (tmp_path / "save" / "boot.sav").symlink_to(target)
    with pytest.raises(ds.Invalid, match="already exists"):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert fake.control.sent == [] and not target.exists()


def test_a_build_without_the_commands_is_no_channel_naming_the_command(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save", carries=False)
    with pytest.raises(ds.Invalid) as exc:
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    said = str(exc.value)
    assert exc.value.code == "no_channel", said
    assert "`SAVESTATE` came back without the debugger's own answer to it" in said, said
    assert "has no" not in said, "a cause the server did not see is named"
    assert "REFERENCE.md, Saved states" in said
    write_state(tmp_path / "save" / "boot.sav")
    with pytest.raises(ds.Invalid) as exc:
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert exc.value.code == "no_channel"


@pytest.mark.parametrize("verb", ["SAVESTATE", "LOADSTATE"])
def test_a_build_whose_binary_lacks_the_command_is_refused_before_the_guest_is_stopped(
        tmp_path: Path, verb: str) -> None:
    fake = StateFake(tmp_path / "save", parked=False)
    fake.commands = frozenset(binaries.COMMANDS) - {verb}
    if verb == "LOADSTATE":
        write_state(tmp_path / "save" / "boot.sav")
    act = ds.Session.save_state if verb == "SAVESTATE" else ds.Session.load_state
    with pytest.raises(ds.Invalid) as exc:
        act(as_session(fake), "boot", 5.0)
    assert exc.value.code == "no_channel" and f"`{verb}`" in str(exc.value), exc.value
    assert "Debugger commands" in str(exc.value) and fake.moves == [], fake.moves


def test_the_emulators_own_refusal_is_unexpected_answer_saying_why(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    for refusal in ("failed: x (the log says why)", "requires the debugger to be stopped",
                    "slot must be 1 to 100"):
        fake.control.refuse = refusal
        with pytest.raises(ds.Invalid) as exc:
            ds.Session.load_state(as_session(fake), "boot", 5.0)
        assert exc.value.code == "unexpected_answer" and refusal in str(exc.value)


def test_a_state_of_a_program_not_running_says_to_run_it_first_and_loads_nothing(
        tmp_path: Path) -> None:
    """The lines a build answered at the stop before DOS boots, to a state saved in a game."""
    fake = StateFake(tmp_path / "save")
    source = write_state(tmp_path / "save" / "boot.sav")
    fake.control.refuse = f"failed: {source} (the log says why)"
    fake.control.logged = [f"Loading state from slot: 1 ({source})",
                           "Aborted. Check your program name: PROBE"]
    with pytest.raises(ds.Invalid) as exc:
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    said = str(exc.value)
    assert exc.value.code == "needs_call", exc.value
    assert "PROBE" in said and "`resume`" in said and "nothing was loaded" in said, said
    assert fake.altered is False, "a state the emulator would not take replaced nothing"


def test_a_loaded_state_owes_no_pointer_move_of_the_machine_it_replaced(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    fake.pointer_owed = dpointer.Owed(None)
    ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert fake.pointer_owed is None


def test_state_load_needs_a_named_state_and_marks_altered(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    source = write_state(tmp_path / "save" / "boot.sav", Time_Stamp="2026-09-09 20:53")
    out = ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert fake.control.sent == [f"EXEC LOADSTATE {source}"]
    assert out["name"] == "boot" and out["saved_at"] == "2026-09-09 20:53"
    assert out["paused"] is False and fake.parked is True, "a parked machine stays parked"
    assert fake.altered is True
    with pytest.raises(ds.Invalid, match="no state named") as exc:
        ds.Session.load_state(as_session(fake), "nope", 5.0)
    assert exc.value.code == "unknown_ref" and len(fake.control.sent) == 1


def test_a_state_saved_as_boss_1_is_the_file_boss_1_and_loads_and_lists_by_that_name(
        tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    saved = ds.Session.save_state(as_session(fake), "Boss_1", 5.0)
    dest = tmp_path / "save" / "boss-1.sav"
    assert (saved["name"], saved["path"]) == ("boss-1", str(dest))
    assert [p.name for p in dest.parent.iterdir()] == ["boss-1.sav"]
    for spelling in ("boss-1", "Boss_1", "BOSS 1"):
        loaded = ds.Session.load_state(as_session(fake), spelling, 5.0)
        assert (loaded["name"], loaded["path"]) == ("boss-1", str(dest)), spelling
    with pytest.raises(ds.Invalid, match="already exists"):
        ds.Session.save_state(as_session(fake), "boss 1", 5.0)
    listed = cast(list[dict[str, Any]], ds.Session.state_list(as_session(fake))["states"])
    assert [(s["name"], "note" in s) for s in listed] == [("boss-1", False)]


def test_a_saved_state_carries_the_keys_held_when_it_was_saved(tmp_path: Path) -> None:
    """`down shift`, save, `up shift`, load leaves the guest holding shift, so the session's
    set comes back with the state instead of staying empty. The carry is keyed by the
    normalized state name, so any spelling of a name loads the set its save left."""
    fake = StateFake(tmp_path / "save")
    fake.keys_held.add("shift")     # what a `down shift` holds
    ds.Session.save_state(as_session(fake), "Boss_1", 5.0)
    fake.keys_held.clear()           # what an `up shift` lets go
    ds.Session.load_state(as_session(fake), "boss 1", 5.0)
    assert fake.keys_held == {"shift"}


def test_the_default_state_directory_is_one_spelling_for_start_and_the_session(
        tmp_path: Path) -> None:
    bare = dlaunch.Launch(conf=tmp_path / "g.conf", cwd=tmp_path, seconds=60)
    assert dlaunch.state_dir_of(bare) == dlaunch.default_state_dir(tmp_path) == tmp_path / "save"


def test_state_list_reads_every_state_with_its_metadata_and_needs_no_window(
        tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    empty = ds.Session.state_list(as_session(fake))
    assert (empty["state_dir"], empty["states"]) == (str(tmp_path / "save"), [])
    assert cast(dict[str, Any], empty["working_slot"])["available"] is False, empty
    write_state(tmp_path / "save" / "boot.sav")
    write_state(tmp_path / "save" / "1.sav", Program_Name="OTHER")
    (tmp_path / "save" / "junk.sav").write_bytes(b"not a zip")
    out = ds.Session.state_list(as_session(fake))
    names = [s["name"] for s in cast(list[dict[str, Any]], out["states"])]
    assert names == ["boot", "junk"]
    by = {s["name"]: s for s in cast(list[dict[str, Any]], out["states"])}
    assert by["boot"]["program"] == "PROBE"
    assert cast(dict[str, Any], out["working_slot"])["program"] == "OTHER"
    assert "not a save state" in str(by["junk"]["note"])
    assert cast(dict[str, Any], by["junk"]["program"])["available"] is False, by["junk"]


def test_a_state_file_named_outside_a_states_name_is_listed_saying_how_load_spells_it(
        tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "Boss_1.sav")
    write_state(tmp_path / "save" / "_.sav")
    write_state(tmp_path / "save" / "1_.sav")
    by = {s["name"]: s for s in cast(list[dict[str, Any]],
                                     ds.Session.state_list(as_session(fake))["states"])}
    assert "reads boss-1.sav" in str(by["Boss_1"]["note"]), by
    assert by["Boss_1"]["program"] == "PROBE"
    assert by["_"]["note"] == by["1_"]["note"] == (
        "the file is named as no state is: rename it to load it"), by


def test_a_name_that_holds_no_state_is_listed_saying_what_is_there_never_raised(
        tmp_path: Path) -> None:
    """A dangling `.sav` link and a `.sav` directory take the name all the same: the listing
    shows each with its readings unavailable, saying what is there, rather than failing whole;
    `state_write(method="load")` refuses them `unknown_ref` saying the same."""
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    (tmp_path / "save" / "x.sav").symlink_to("/nowhere.zip")
    (tmp_path / "save" / "d.sav").mkdir()
    out = ds.Session.state_list(as_session(fake))
    by = {s["name"]: s for s in cast(list[dict[str, Any]], out["states"])}
    assert sorted(by) == ["boot", "d", "x"], by
    assert by["x"]["note"] == ("the file is a link to /nowhere.zip, and no file is reached "
                               "through it")
    assert by["d"]["note"] == "the file is a directory, not a state"
    for name in ("x", "d"):
        for key in ("bytes", "program", "saved_at"):
            assert by[name][key] == {"available": False, "why": by[name]["note"]}, by[name]
    with pytest.raises(ds.Invalid, match="a directory, not a state") as exc:
        ds.Session.load_state(as_session(fake), "d", 5.0)
    assert exc.value.code == "unknown_ref"


def test_a_state_whose_compressed_member_is_corrupt_is_listed_saying_so(tmp_path: Path) -> None:
    """A ZIP member stored with LZMA decodes on read; garbage in it is a row's note, not a raise."""
    path = tmp_path / "cut.sav"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_LZMA) as z:
        z.writestr(dlaunch.STATE_META["version"], "DOSBox-X 2026.10.01 " * 200)
    with zipfile.ZipFile(path) as z:
        info = z.getinfo(dlaunch.STATE_META["version"])
    raw = bytearray(path.read_bytes())
    name_len, extra_len = struct.unpack("<HH", raw[info.header_offset + 26:info.header_offset + 30])
    data = info.header_offset + 30 + name_len + extra_len
    raw[data + 12:data + info.compress_size] = b"\xff" * (info.compress_size - 12)
    path.write_bytes(bytes(raw))
    row = dlaunch.state_meta(path)
    assert str(row["note"]).startswith("the file could not be read"), row


def test_the_tools_carry_the_envelope_and_the_summaries_name_the_state(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save", parked=False)
    dstate.STATE.session = fake  # type: ignore[assignment]
    saved = cast(dict[str, Any], server.state_write("save", name="boot"))
    assert saved["status"] == "ok" and saved["session"]["altered"] is False
    assert saved["summary"] == (f"state_write save: boot, {saved['bytes']} bytes, "
                                "PROBE 2026-09-10 03:58")
    listed = cast(dict[str, Any], server.state_list())
    assert listed["summary"] == "state_list: 1 state in " + str(tmp_path / "save")
    loaded = cast(dict[str, Any], server.state_write("load", name="boot"))
    assert loaded["status"] == "ok" and loaded["session"]["altered"] is True
    assert loaded["summary"] == "state_write load: boot, loaded"
    for name in ("state_write", "state_list"):
        assert name in dosbox_mcp.registered_tools()
    assert "state_list" in dosbox_mcp._ANSWERS_WHILE_RUNNING
    assert "state_write" in dosbox_mcp._ANSWERS_WHILE_RUNNING, "every method answers: listed whole"


def test_state_list_keeps_the_working_slot_apart_from_the_named_states(tmp_path: Path) -> None:
    """Counting the emulator's own slot file as a state reports one state too many: it sits
    in `states` beside the copy under the name. The numbered slot is the working file and is
    reported as such, once; `states` holds the names."""
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    write_state(tmp_path / "save" / "1.sav", Program_Name="OTHER")
    out = ds.Session.state_list(as_session(fake))
    assert [s["name"] for s in cast(list[dict[str, Any]], out["states"])] == ["boot"]
    slot = cast(dict[str, Any], out["working_slot"])
    assert slot["name"] == "1" and slot["program"] == "OTHER"
    (tmp_path / "save" / "1.sav").unlink()
    gone = ds.Session.state_list(as_session(fake))["working_slot"]
    assert cast(dict[str, Any], gone)["available"] is False


# ------------------------------------------------------------------ the screenshot

class ShotFake(StateFake):
    """The screenshot's seam: the stub's `S` command writes `<captures_dir>/<stem>_NNN.png`
    (tests/fixtures/states/snapshot-name.json, whose conf and program share the stem),
    on a running machine only (parked, the guest runs nothing, the stub included)."""

    def __init__(self, state_dir: Path, **kw: Any) -> None:
        super().__init__(state_dir, **{"parked": False, **kw})
        self.launch = dlaunch.Launch(conf=state_dir.parent / "g.conf", cwd=state_dir.parent,
                                seconds=60, window=self.launch.window,
                                captures_dir=state_dir.parent / "caps",
                                logfile=state_dir.parent / "e9.log")
        self.shots = 0
        self.sent: list[list[bytes]] = []
        self.writes = True                   # False: the stub took the command, nothing came
        self.stub_protocol = inputs.STUB_PROTOCOL

    def send_commands(self, commands: list[bytes]) -> list[str]:
        self.sent.append(list(commands))
        if commands == [ds.SCREENSHOT_COMMAND] and self.writes and not self.parked:
            assert self.launch.captures_dir is not None
            self.launch.captures_dir.mkdir(exist_ok=True)
            shot = self.launch.captures_dir / f"g_{self.shots:03d}.png"
            shot.write_bytes(b"\x89PNG" + bytes(20))
            self.shots += 1
        return []


def test_snapshot_refuses_a_dangling_link_dest_and_sends_nothing(tmp_path: Path) -> None:
    fake = ShotFake(tmp_path / "save")
    link = tmp_path / "shot.png"
    link.symlink_to(tmp_path / "nowhere" / "x.png")
    with pytest.raises(ds.Invalid, match="already exists"):
        ds.Session.snapshot(as_session(fake), link, 5.0)
    assert fake.sent == [] and link.is_symlink()


def test_snapshot_sends_the_stub_s_command_and_hands_back_the_new_png_or_moves_it_to_dest(
        tmp_path: Path) -> None:
    fake = ShotFake(tmp_path / "save", watched=False)      # headless: no window is needed
    out = ds.Session.snapshot(as_session(fake), None, 5.0)
    assert fake.sent == [[b"S"]]
    assert Path(str(out["path"])) == tmp_path / "caps" / "g_000.png" and out["bytes"] == 24
    assert out["route"] == "guest" and "waited_s" not in out
    dest = tmp_path / "shot.png"
    again = ds.Session.snapshot(as_session(fake), dest, 5.0)
    assert again["path"] == str(dest) and dest.is_file()
    assert not (tmp_path / "caps" / "g_001.png").exists(), "moved, not copied"
    with pytest.raises(ds.Invalid, match="exists"):
        ds.Session.snapshot(as_session(fake), dest, 5.0)
    with pytest.raises(ds.Invalid, match="relative"):
        ds.Session.snapshot(as_session(fake), Path("shot.png"), 5.0)


def test_a_snapshot_whose_dest_appeared_during_the_shot_leaves_it_where_it_was(
        tmp_path: Path) -> None:
    fake = ShotFake(tmp_path / "save")
    dest = tmp_path / "shot.png"
    send = fake.send_commands

    def somebody_writes_first(commands: list[bytes]) -> list[str]:
        sent = send(commands)
        dest.write_bytes(b"somebody's")
        return sent
    fake.send_commands = somebody_writes_first  # type: ignore[method-assign]
    with pytest.raises(ds.Invalid) as e:
        ds.Session.snapshot(as_session(fake), dest, 5.0)
    left = list((tmp_path / "caps").glob("*.png"))
    assert e.value.code == "readback_refused" and len(left) == 1, (e.value, left)
    assert str(left[0]) in str(e.value) and dest.read_bytes() == b"somebody's"


@MODE_BITS
def test_a_snapshot_that_cannot_be_moved_is_host_failed_naming_where_the_png_is(
        tmp_path: Path) -> None:
    fake = ShotFake(tmp_path / "save")
    shut = tmp_path / "shut"
    shut.mkdir()
    shut.chmod(0o555)
    try:
        with pytest.raises(ds.Invalid) as e:
            ds.Session.snapshot(as_session(fake), shut / "s.png", 5.0)
    finally:
        shut.chmod(0o755)
    left = list((tmp_path / "caps").glob("*.png"))
    assert e.value.code == "host_failed" and len(left) == 1 and str(left[0]) in str(e.value)
    assert not (shut / "s.png").exists()


def test_snapshot_refuses_parked_and_a_command_that_produced_no_file(tmp_path: Path) -> None:
    """Parked at the debugger the stub never runs, so it is refused there with
    nothing sent; and a command with no new PNG behind it within the bound is a wait that
    expired, naming the directory watched."""
    parked = ShotFake(tmp_path / "save", parked=True)
    with pytest.raises(ds.Invalid, match="draws none.*`screen_view`") as exc:
        ds.Session.snapshot(as_session(parked), None, 5.0)
    assert exc.value.code == "not_running" and parked.sent == [], "nothing is sent parked"
    silent = ShotFake(tmp_path / "save")
    silent.writes = False
    with pytest.raises(ds.Invalid, match="no new PNG") as exc:
        ds.Session.snapshot(as_session(silent), None, 0.3)
    assert exc.value.code == "wait_expired" and str(tmp_path / "caps") in str(exc.value)


def test_a_snapshot_whose_emulator_died_is_refused_at_once_not_at_its_bound(
        tmp_path: Path) -> None:
    """A dead emulator writes no picture: the wait says it is gone at its first poll rather than
    sitting out its bound to report a picture that never came."""
    dead = ShotFake(tmp_path / "save")
    dead.writes, dead.lives = False, False
    began = time.monotonic()
    with pytest.raises(ds.Invalid) as exc:
        ds.Session.snapshot(as_session(dead), None, 5.0)
    assert exc.value.code == "session_broken" and "GONE" in str(exc.value), exc.value
    assert time.monotonic() - began < 1.0, "the dead emulator's wait sat out its bound"


def test_a_state_command_under_an_emulator_that_died_says_it_is_gone(tmp_path: Path) -> None:
    """A dead emulator closes the channel, which reads as a drop it redials: the state command
    says the emulator is gone instead, since nothing will answer again."""
    fake = StateFake(tmp_path / "save")
    fake.lives = False
    fake.control.raises = ds.Invalid("session_broken", "debugger channel dropped; it redials")
    with pytest.raises(ds.Invalid) as exc:
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert exc.value.code == "session_broken" and "GONE" in str(exc.value), exc.value


def test_the_snapshot_tool_carries_the_envelope_and_is_named_like_the_siblings(
        tmp_path: Path) -> None:
    fake = ShotFake(tmp_path / "save")

    def through_the_real_one(dest: Path | None = None, seconds: float = 10.0,
                             progress: ds.Progress = ds.no_progress) -> dict[str, object]:
        return ds.Session.snapshot(as_session(fake), dest, seconds, progress)
    fake.snapshot = through_the_real_one  # type: ignore[attr-defined]
    dstate.STATE.session = fake  # type: ignore[assignment]
    out = cast(dict[str, Any], server.snapshot())
    assert out["status"] == "ok" and out["route"] == "guest"
    assert out["summary"] == f"snapshot: {out['bytes']} bytes at {out['path']}"
    fake.stub_protocol = ""                         # a guest that never announced the stub
    fake.launch = dataclasses.replace(fake.launch, logfile=tmp_path / "e9.log")
    fake.e9_since_mark = lambda mark: []  # type: ignore[attr-defined]
    refused = cast(dict[str, Any], server.snapshot())
    assert refused["status"] == "INVALID" and refused["code"] == "no_channel", refused
    assert "snapshot" in dosbox_mcp.registered_tools()
    assert "snapshot" in dosbox_mcp._ANSWERS_WHILE_RUNNING


def test_a_save_that_failed_leaves_no_file_holding_the_name(tmp_path: Path) -> None:
    """The emulator removes the target and writes in place, so a failure part-way leaves a
    broken file; the session removes it, or the name is refused for ever after."""
    fake = StateFake(tmp_path / "save")
    fake.control.refuse, fake.control.partial = "failed: x (the log says why)", True
    with pytest.raises(ds.Invalid):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert not (tmp_path / "save" / "boot.sav").exists()
    fake.control.refuse = ""
    assert ds.Session.save_state(as_session(fake), "boot", 5.0)["name"] == "boot"


def test_waited_s_is_the_command_alone_not_the_release(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save", parked=False)
    fake.release_s = 0.3
    out = ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert out["paused"] is True and "waited_s" not in out


def test_the_released_guest_is_the_session_blocks_to_say(tmp_path: Path) -> None:
    """Whether the guest runs after a save is `session.running`, never a field of the save:
    a running guest is released again, and one that halted on its release is parked."""
    fake = StateFake(tmp_path / "save", parked=False)
    assert "running" not in ds.Session.save_state(as_session(fake), "a", 5.0)
    assert fake.state()["running"] is True
    fake.parked, fake.halts_on_release = False, True
    ds.Session.save_state(as_session(fake), "b", 5.0)
    assert fake.state()["running"] is False
    parked = StateFake(tmp_path / "other")
    ds.Session.save_state(as_session(parked), "c", 5.0)
    assert parked.state()["running"] is False, "a parked guest stays parked"


def test_a_release_that_fails_does_not_hide_the_command_s_own_failure(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save", parked=False)
    fake.control.raises = ds.Invalid("host_failed", "the reply never ended")
    fake.release_raises = ds.Invalid("session_broken", "the emulator is gone")
    with pytest.raises(ds.Invalid) as exc:
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert exc.value.code == "host_failed" and fake.moves == ["break", "resume"]


def test_a_break_in_that_fails_sends_nothing_and_releases_nothing(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save", parked=False)
    fake.break_raises = ds.Invalid("unexpected_answer", "no prompt")
    with pytest.raises(ds.Invalid):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert fake.control.sent == [] and fake.moves == []


@POSIX_NAMES
def test_a_path_of_two_lines_is_refused_before_the_break_in(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "sa\nve", parked=False)
    with pytest.raises(ds.Invalid) as exc:
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert exc.value.code == "bad_argument" and fake.moves == [] and fake.control.sent == []


def test_a_missing_channel_names_the_command_and_alters_nothing(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    # The channel's own wording, which ends without a full stop.
    fake.control.raises = ds.Invalid("no_channel", "the emulator never dialled the debugger "
                                     "channel, so a running guest cannot be reached")
    with pytest.raises(ds.Invalid) as exc:
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert exc.value.code == "no_channel" and "`LOADSTATE` debugger command" in str(exc.value)
    assert "REFERENCE.md, Saved states" in str(exc.value)
    assert "cannot be reached. The saved states" in str(exc.value), "one sentence each"
    assert fake.altered is False
    fake.control.raises = None
    fake.control.carries = False
    with pytest.raises(ds.Invalid):
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert fake.altered is False


def test_a_parked_load_is_a_stop_of_its_own(tmp_path: Path) -> None:
    """The record of the stop before describes a machine the load replaced: the count moves,
    so the next reader surveys again instead of naming the old position."""
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert fake.stop_count == 1
    running = StateFake(tmp_path / "save", parked=False)
    ds.Session.load_state(as_session(running), "boot", 5.0)
    assert running.stop_count == 0, "a released guest's next stop is counted when it comes"


def test_a_snapshot_whose_call_is_cancelled_stops_waiting_for_the_picture(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import asyncio

    from scry_core import cancel

    def check() -> None:
        raise asyncio.CancelledError
    fake = ShotFake(tmp_path / "save", watched=False)
    fake.writes = False                                   # the picture never comes
    monkeypatch.setattr(cancel, "check", check)
    began = time.monotonic()
    with pytest.raises(asyncio.CancelledError):
        ds.Session.snapshot(as_session(fake), None, 5.0)
    assert time.monotonic() - began < 1.0, "the wait ran on to its bound"


def _cancelled() -> None:
    raise asyncio.CancelledError


def test_a_save_cancelled_in_its_wait_ends_as_its_bound_would(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """The wait for the emulator's answer polls for the cancel: a guest stopped for the command
    is released again, and the save leaves no file behind, as a save that ran out of time."""
    fake = StateFake(tmp_path / "save", parked=False)
    monkeypatch.setattr(cancel, "check", _cancelled)
    with pytest.raises(asyncio.CancelledError):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert fake.moves == ["break", "resume"] and fake.parked is False
    assert not (tmp_path / "save" / "boot.sav").exists()


def test_a_load_cancelled_in_its_wait_is_released_and_counts_as_altered(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save", parked=False)
    write_state(tmp_path / "save" / "boot.sav")
    monkeypatch.setattr(cancel, "check", _cancelled)
    with pytest.raises(asyncio.CancelledError):
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert fake.moves == ["break", "resume"] and fake.altered is True


def test_a_state_command_cancelled_while_it_breaks_in_releases_the_guest(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """The break-in's own wait polls for the cancel: a guest the command stopped is released
    again even when the cancel lands there, before anything was sent."""
    fake = StateFake(tmp_path / "save", parked=False)

    def break_in(seconds: float = 5.0) -> float:
        fake.moves.append("break")
        fake.parked = True                     # BREAK taken, then the wait met the cancel
        raise asyncio.CancelledError
    monkeypatch.setattr(fake, "break_in", break_in)
    with pytest.raises(asyncio.CancelledError):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert fake.moves == ["break", "resume"] and fake.control.sent == []


def test_a_state_command_cancelled_before_its_break_in_landed_still_releases_the_guest(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """BREAK taken and the cancel met before the prompt shows: the command finishes the break-in
    under the shield, then releases the guest it stopped, so the guest is left as found."""
    fake = StateFake(tmp_path / "save", parked=False)

    def break_in(seconds: float = 5.0) -> float:
        fake.moves.append("break")
        if cancel.shielding():
            fake.parked = True                 # the prompt, waited for this time
            return 0.01
        raise asyncio.CancelledError           # BREAK taken, the prompt not shown yet
    monkeypatch.setattr(fake, "break_in", break_in)
    with pytest.raises(asyncio.CancelledError):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert fake.moves[-1] == "resume" and fake.parked is False, fake.moves


def test_a_parked_load_cancelled_after_it_was_sent_counts_the_machine_as_replaced(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """The emulator may have loaded it, so the stop record before it may describe a machine
    that is gone: the load counts as a stop, as a load that answered does."""
    fake = StateFake(tmp_path / "save", parked=True)
    write_state(tmp_path / "save" / "boot.sav")
    monkeypatch.setattr(cancel, "check", _cancelled)
    with pytest.raises(asyncio.CancelledError):
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert fake.stop_count == 1 and fake.altered is True


def test_a_load_cancelled_before_anything_was_sent_leaves_the_session_unaltered(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """The cancel met in the break-in, before `LOADSTATE` went down the channel: nothing was
    loaded, so nothing was replaced, and the guest it stopped is released as found."""
    fake = StateFake(tmp_path / "save", parked=False)
    write_state(tmp_path / "save" / "boot.sav")

    def break_in(seconds: float = 5.0) -> float:
        fake.moves.append("break")
        fake.parked = True
        raise asyncio.CancelledError
    monkeypatch.setattr(fake, "break_in", break_in)
    with pytest.raises(asyncio.CancelledError):
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert fake.control.sent == [] and fake.altered is False and fake.stop_count == 0
    assert fake.moves == ["break", "resume"]


def test_a_release_that_fails_on_the_host_keeps_the_cancellation(
        monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A cancelled command releases the guest it stopped, best effort: an `OSError` from that
    release (the channel gone under it) is not the call's answer, so the cancellation goes on
    unwinding and the end reads what the machine was left as."""
    fake = StateFake(tmp_path / "save", parked=False)
    fake.release_raises = OSError("the channel went away")
    monkeypatch.setattr(cancel, "check", _cancelled)
    with pytest.raises(asyncio.CancelledError):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert fake.moves == ["break", "resume"]


@pytest.mark.parametrize("parked", [True, False], ids=["parked", "running"])
def test_a_load_marks_where_the_log_ended_as_it_was_sent_on_every_channel(
        tmp_path: Path, parked: bool) -> None:
    """The mark is the log's end with the guest parked and the load not yet sent: a line the
    loaded machine writes lands after it, so `since_mark` reads that line and not the ones
    before; one number per channel, since one file holds the three."""
    fake = StateFake(tmp_path / "save", parked=parked)
    log = tmp_path / "e9.log"
    log.write_text("Bochs port E9h: before the load\n", encoding="utf-8")
    fake.launch = dataclasses.replace(fake.launch, logfile=log)
    write_state(tmp_path / "save" / "boot.sav")
    before = log.stat().st_size
    got = ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert got["mark"] == {"guest": before, "emulator": before, "all": before}, got
    assert log.stat().st_size > before, "the loaded machine's line is after the mark"
    assert ("break" in fake.moves) is not parked, fake.moves


def test_a_load_marks_zero_before_the_log_exists_and_none_without_a_logfile(
        tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    got = ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert cast(dict[str, Any], got["mark"])["available"] is False, got
    fake.launch = dataclasses.replace(fake.launch, logfile=tmp_path / "later.log")
    fake.launch.logfile.unlink(missing_ok=True)  # type: ignore[union-attr]
    got = ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert got["mark"] == {"guest": 0, "emulator": 0, "all": 0}, got


def test_a_save_the_emulator_made_is_kept_when_only_the_release_after_it_failed(
        tmp_path: Path) -> None:
    """The emulator answered the save; the release that lets the guest run again refused. The
    file is whole, so the refusal is the release's and the state stays where it was written."""
    fake = StateFake(tmp_path / "save", parked=False)
    fake.release_raises = ds.Invalid("unexpected_answer", "the release could not be read")
    with pytest.raises(ds.Invalid, match="the release could not be read"):
        ds.Session.save_state(as_session(fake), "boot", 5.0)
    assert (tmp_path / "save" / "boot.sav").is_file(), "a save the emulator made was deleted"


class _Link:
    """The input link's half a load reaches: whether its sequence still has to be proved."""

    def __init__(self) -> None:
        self.unproved = 0

    def unprove(self) -> None:
        self.unproved += 1


def test_a_load_that_answered_or_was_cut_short_after_it_went_unproves_the_link(
        tmp_path: Path) -> None:
    """The guest's memory, the stub's last sequence with it, is the loaded one: the link proves
    its sequence again before a key counts on it, whether the load answered or was refused once
    sent; and the session says the machine was replaced, for the base's measure."""
    fake = StateFake(tmp_path / "save")
    link = _Link()
    fake._link = link
    write_state(tmp_path / "save" / "boot.sav")
    ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert link.unproved == 1 and fake.machine_replaced is True
    fake.control.refuse = "failed: x (the log says why)"
    with pytest.raises(ds.Invalid):
        ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert link.unproved == 2 and fake.machine_replaced is True


def test_a_state_command_waits_the_callers_bound(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    asked: list[float] = []
    request = fake.control.request

    def recorded(command: str, seconds: float = 5.0, poll: Any = None,
                 **_: Any) -> tuple[bool, list[str]]:
        asked.append(seconds)
        return request(command, seconds, poll)
    fake.control.request = recorded  # type: ignore[method-assign]
    ds.Session.save_state(as_session(fake), "boot", 7.0)
    ds.Session.load_state(as_session(fake), "boot", 9.0)
    assert asked == [7.0, 9.0], asked


def test_a_snapshot_onto_a_file_already_there_names_dest(tmp_path: Path) -> None:
    fake = ShotFake(tmp_path / "save")
    dest = tmp_path / "shot.png"
    dest.write_bytes(b"mine")
    with pytest.raises(ds.Invalid) as there:
        ds.Session.snapshot(as_session(fake), dest, 5.0)
    assert str(there.value).startswith("dest: ") and "already exists" in str(there.value)


def test_a_snapshot_waits_for_a_new_whole_png_and_only_for_one(tmp_path: Path) -> None:
    """A PNG already in the captures directory is not this call's; an empty one is not
    written yet; one that lands a moment after the command is waited for."""
    fake = ShotFake(tmp_path / "save")
    caps = tmp_path / "caps"
    caps.mkdir()
    (caps / "g_000.png").write_bytes(b"\x89PNG" + bytes(20))
    fake.writes = False
    with pytest.raises(ds.Invalid) as stale:
        ds.Session.snapshot(as_session(fake), None, 0.3)
    assert stale.value.code == "wait_expired", stale.value.code
    (caps / "g_000.png").unlink()

    def empty(commands: list[bytes]) -> list[str]:
        (caps / "g_000.png").write_bytes(b"")
        return []
    fake.send_commands = empty  # type: ignore[method-assign]
    with pytest.raises(ds.Invalid) as unwritten:
        ds.Session.snapshot(as_session(fake), None, 0.5)
    assert unwritten.value.code == "wait_expired", unwritten.value.code
    (caps / "g_000.png").unlink()

    def late(commands: list[bytes]) -> list[str]:
        threading.Timer(0.3, (caps / "g_001.png").write_bytes,
                        args=(b"\x89PNG" + bytes(20),)).start()
        return []
    fake.send_commands = late  # type: ignore[method-assign]
    got = ds.Session.snapshot(as_session(fake), None, 5.0)
    assert Path(str(got["path"])).name == "g_001.png", got


@MODE_BITS
def test_a_state_file_that_cannot_be_opened_is_a_row_with_a_note_never_a_failed_list(
        tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    locked = tmp_path / "save" / "locked.sav"
    write_state(locked)
    locked.chmod(0)
    try:
        out = ds.Session.state_list(as_session(fake))
    finally:
        locked.chmod(0o644)
    by = {s["name"]: s for s in cast(list[dict[str, Any]], out["states"])}
    assert by["boot"]["program"] == "PROBE"
    assert "Permission denied" in str(by["locked"]["note"]), by["locked"]
    assert cast(dict[str, Any], by["locked"]["program"])["available"] is False, by["locked"]


def test_a_state_removed_while_the_list_is_read_is_left_out_not_noted(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake = StateFake(tmp_path / "save")
    write_state(tmp_path / "save" / "boot.sav")
    write_state(tmp_path / "save" / "gone.sav")
    real = zipfile.ZipFile

    def vanishing(path: Any, *args: Any, **kwargs: Any) -> zipfile.ZipFile:
        if Path(path).name == "gone.sav":
            raise FileNotFoundError(2, "No such file or directory", str(path))
        return real(path, *args, **kwargs)

    monkeypatch.setattr(zipfile, "ZipFile", vanishing)
    out = ds.Session.state_list(as_session(fake))
    assert [s["name"] for s in cast(list[dict[str, Any]], out["states"])] == ["boot"], out


def test_a_load_forgets_which_registerpoint_made_the_stop_before_it(tmp_path: Path) -> None:
    fake = StateFake(tmp_path / "save")
    cast(Any, fake).fired_entry = "BPIF AX==1"
    ds.Session.save_state(as_session(fake), "boot", 5.0)
    ds.Session.load_state(as_session(fake), "boot", 5.0)
    assert cast(Any, fake).fired_entry is None


def test_forgetting_a_stop_forgets_the_registerpoint_that_made_it() -> None:
    session = cast(Any, SimpleNamespace(fired_entry="BPIF X", _at_debugger=True,
                                        _surveyed=object()))
    ds.Session.forget_stop(session)
    assert session.fired_entry is None and session._at_debugger is False
