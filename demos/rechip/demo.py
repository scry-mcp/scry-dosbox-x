"""The ReChip! demo on DOSBox-X: SCRY drives the tracker with the mouse, opens PopCorn's MIDI
through the program's own File > Open song dialog, and switches the crossfader between the
original MIDI and its AY conversion while the song plays. The pointer crosses the screen a move
at a time, so the program's own cursor is seen travelling in the film, and not only at the
control it lands on. The film is one continuous shot of that switch, its sound the run's own
over the same frames. `--help` says how to run it. The program is the reader's copy (`--cwd`),
built with its log and its symbols; nothing of it is in this repository.
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from scry_core import demo as core
from scry_core import wav
from scry_core.demo import (
    DISPLAY,
    Demo,
    Moment,
    Reply,
    Run,
    Step,
    expect,
    window_args,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # so `demos` imports as it checks
from demos.host import (  # noqa: E402
    INPUT_TIMING,
    NORMAL_CORE,
    VOLATILE,
    checkout,
    isolated_store,
    missing_under,
    pictured,
    precheck,
    quit_cleanly,
    started,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
#: What the built copy holds: the start profile, the DEV build and the conf the profile names.
PROFILE = Path(".scry/start/dev.json")
SYMBOLS = Path("build/RECHIPD.SYM")
BUILT = (Path("build/RECHIPD.EXE"), Path("build/mcp.conf"), SYMBOLS)
#: The copy's own settings: its interface must read English, or the clip does not.
SETTINGS = Path("build/RECHIP.CFG")
#: The program, started with no song: the only way the MIDI comes in is the dialog's.
PROGRAM = "RECHIPD.EXE -a"
#: The folder the dialog opens in, whose entries the clicks are placed by (C: is the copy's
#: build directory, the program's own folder), and the songs the demo opens from it.
LIBRARY = Path("build/MIDI")
SONG = "POPCORN.MID"
WARMUP = "AXELF.MID"
#: Where the profile writes the program's E9 log, the guest channel `log_wait` reads.
LOG = Path("build/mcp.log")
#: What the app opens, the filter the dialog starts with.
EXTENSIONS = frozenset({"mid", "mod", "s3m", "xm", "it", "pt3"})
#: The tracker's screen, its controls and where the program keeps its own pointer.
SCREEN_MAP = HERE / "rechip-screen-map.json"
#: The lines the DEV build writes to its E9 channel.
FILE_DIALOG = r"filedlg opens dir="
DIALOG_DIR = r"filedlg dir=(?P<dir>.*?) n="
SCAN_ROOT = r"filedlg scan done dir=C:\\ entries="
SCAN_LIBRARY = r"filedlg scan done dir=C:\\MIDI\\ entries="
ENTERED_LIBRARY = r"filedlg dir=C:\\MIDI\\ "
OPENED = rf"open file=.*{re.escape(SONG)}"
WARMED = rf"open file=.*{re.escape(WARMUP)}"
SOUNDING = r"PERF  \. audio play=1"
FADER = r"fader=(\d+)%"
REWOUND = r"ACT   \. seek ms=0"
PAUSED = r"ACT   \. play=0"
PLAYING = r"ACT   \. play=1"
MIX = r"ACT   \. fader=0%"
CHIP = r"ACT   \. fader=100%"
CAPTURED = r"CAPTURE WAV off path=(?P<path>\S+)"
#: One display frame at the mode's 70 Hz, the rate every moment's frames are counted in.
HZ = 70
#: The film's seconds, the owner's sequence: MIDI, AY, MIDI, AY, and the AY again. The last
#: stretch runs long so the melody is heard; the loop's webp is lossless within scry-core's
#: budget.
FILM_S = (4, 2, 2, 4, 4)
#: The dialog's first row (the parent) and the pitch between rows, in screen pixels.
ROW0_Y, ROW_H = 160, 18
#: The moves a pointer's cross is sent in on the tracker: enough for the hand to start and stop,
#: and few, because the server waits for the program to take each move and a two-second stretch
#: of the film holds only a few such waits.
CROSS_MOVES = 4
#: How far short of a control the cross stops: the click that follows lands the last pixels, so
#: its own move goes in as motion and the program reads it.
APPROACH_PX = 2
#: The list column a click lands in: the name, not the stars.
LIST_X = 330
WAIT_S = 120
VOLATILE_PROGRAM = {**VOLATILE,
                    "conf": "where the reader's copy keeps its derived conf",
                    "state_dir": "a directory in the session's own temporary directory",
                    "window": "the host's display and the window it fits",
                    "file": "where the reader's copy keeps its store",
                    "conf_digest": "the conf holds the copy's own paths"}
#: What a mouse call reports that depends on where the program's pointer was and how many nudges
#: the driver took: the frames it ran, the stop it landed at, and the driver's own coordinates.
MOUSE_TIMING = {**INPUT_TIMING,
                "summary": "it quotes the driver's coordinates and the range it set",
                "waited_s": "wall-clock time the wait took",
                "line": "the program's own clock stamp on the line",
                "polls": "it counts the frames the machine ran while the move went in",
                "pc": "where the host's retrace stop landed",
                "regs": "the registers at the host's stop",
                "instruction": "the instruction the host's stop landed on",
                "following": "the instructions after the host's stop",
                "cause": "it names the address the host's stop landed at",
                "e9": "the log's tail at the host's stop",
                "cpu_mode": "the mode at the host's stop",
                "stop_seq": "it counts the stop the host reached",
                "frame": "it follows where the host stopped it",
                "screen": "the driver's screen coordinates, which its rounding can put a pixel off",
                "mouse": "the driver's own coordinates, which follow the range it set",
                "corrections": "how many nudges the driver took to reach the aim, which follows "
                               "where the pointer started",
                "range_widened": "the driver range the server set once, which follows the "
                                 "screen and the program's scale",
                "asked": "the driver coordinates sent, which follow the range the server set",
                "driver_arrived": "the driver's own pointer, which the program's pointer may "
                                  "not follow"}
#: What a wait on the program's log reports that depends on when the host got there.
LOG_TIMING = {**INPUT_TIMING,
              "summary": "it carries how long the wait took",
              "waited_s": "wall-clock time the wait took",
              "line": "the program's own clock stamp on the line",
              "already": "whether the line was there before the wait began",
              "arrived_during": "how many lines arrived while waiting",
              "lines_examined": "how many lines were read"}
#: What a report read off the log carries that is the host's own pace.
READ_TIMING = {"summary": "it carries how long the read took",
               "lines_total": "how many lines the program had written when the read ran",
               "lines": "the program's own clock stamp on each line"}
#: A note a stop carries only when it landed in a ROM handler, which is the host's.
NOTE = {"note": "it comes only when the stop landed in a ROM handler, which is the host's"}
#: What a stop, and a run that ends at one, report that follows where the host stopped it.
STOP_TIMING = {"summary": "it carries how long the call took",
               "pc": "the instruction the host's retrace stop landed on",
               "regs": "the registers at the host's stop",
               "instruction": "the instruction the host's stop landed on",
               "following": "the instructions after the host's stop",
               "cause": "it names the address the host's stop landed at",
               "e9": "the log's tail at the host's stop",
               "cpu_mode": "the mode at the host's stop",
               "stop_seq": "it counts the stop the host reached",
               "emulated_before_s": "it follows where the stop landed",
               "emulated_after_s": "it follows where the stop landed",
               "cycles": "the emulator's own count, a few cycles apart from run to run",
               "polls": "it counts the frames the host's poll ran",
               "runs_to_protected": "how many short runs reached the program, which follows "
                                    "where the host stopped it",
               "path": "where the reader's copy keeps its symbol table",
               "frame": "it follows where the stop landed",
               "frame_before": "it follows where the stop landed",
               "frame_after": "it follows where the stop landed"}


def checked(run: Run) -> str:
    """The copy must hold the program, its profile and its English settings."""
    why = precheck(run) or missing_under(
        run, (PROFILE, *BUILT), "a built copy of ReChip!: its .scry/ holds the start profile, "
        "and its build/ the program, its symbols and its conf")
    if why:
        return why
    settings = checkout(run) / SETTINGS
    if not settings.is_file():
        return (f"no {SETTINGS} under --cwd: the demo shows ReChip!'s English interface, which "
                "its own Settings writes as `lang=en` in that file")
    if not re.search(r"^lang=en\r?$", settings.read_text(encoding="latin-1"), re.MULTILINE):
        return (f"{SETTINGS} does not say `lang=en`: the demo shows the English interface, and "
                "the tracker's own Settings sets it")
    return ""


def video(run: Run) -> Path:
    """Where the session records itself: the film's AVIs and the captured WAV."""
    return run.dir / "video"


def boot(run: Run) -> dict[str, Any]:
    """The profile boots the DEV build with no song, so the song can only come in through the
    dialog; the session records itself, so the pointer's moves are inside a stretch the machine
    ran."""
    shutil.rmtree(video(run), ignore_errors=True)
    return {**window_args(run), "profile": str(checkout(run) / PROFILE),
            "program": PROGRAM, "symbols": str(checkout(run) / SYMBOLS), "flags": NORMAL_CORE,
            "capture_video": True, "captures_dir": video(run)}


def targeted(what: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply["verdict"] == "TARGET", f"verdict {reply['verdict']}: {reply.get('note')}")
        return what
    return check


def released(what: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply["session"].get("running") is True,
               f"the guest did not run: {reply['session']}")
        return what
    return check


def located(what: str) -> Any:
    """A mouse call that reached its control: the program's own pointer is on it, and the move
    went in as motion too, which is what the program reads."""
    def check(reply: Reply, run: Run) -> str:
        expect(reply.get("arrived") is True, f"the pointer ended at {reply.get('pointer')}")
        expect(reply.get("motion") is True, f"the move did not go in as motion: "
                                            f"{reply.get('motion')}")
        expect(reply["verify"]["seen"] is True, f"verify {reply['verify']}")
        return what
    return check


def clicked(what: str) -> Any:
    """A click that lands where the pointer already is: only the program's pointer is judged."""
    def check(reply: Reply, run: Run) -> str:
        expect(reply.get("arrived") is True, f"the pointer ended at {reply.get('pointer')}")
        return what
    return check


def picked(what: str) -> Any:
    """A dialogue row the pointer double-clicked: the program answered with the line the step
    waits for, and that line is the dialogue's own report."""
    def check(reply: Reply, run: Run) -> str:
        expect(reply["verify"]["seen"] is True, f"verify {reply['verify']}")
        return what
    return check


def screen_is(want: str) -> Any:
    """The map names the screen the machine shows; anything else is a different state."""
    def check(reply: Reply, run: Run) -> str:
        expect(reply.get("matched") is True, f"the map matched no screen: {reply}")
        expect(reply.get("screen") == want, f"the map names {reply.get('screen')!r}, not {want!r}")
        return f"the map names the screen {reply['screen']}"
    return check


def opened(what: str) -> Any:
    """A wait whose line is the program's own answer: the file it opened."""
    def check(reply: Reply, run: Run) -> str:
        expect(reply["verdict"] == "TARGET", f"verdict {reply['verdict']}: {reply.get('note')}")
        line = str(reply.get("line", ""))
        expect(SONG in line, f"the line does not name {SONG}: {line}")
        return what
    return check


def dialog_dir(reply: Reply, run: Run) -> str:
    """The folder the program opened its file dialog in, read off its own line."""
    lines = [line for line in reply["lines"] if "filedlg dir=" in line]
    expect(bool(lines), f"no line holds `filedlg dir=`: {reply['lines']}")
    found = re.search(DIALOG_DIR, lines[-1])
    expect(found is not None, f"the line holds no folder: {lines[-1]}")
    assert found is not None
    return f"the dialog opens in {found['dir'] or 'the drive list'}"


def fader_is(want: int) -> Any:
    """The crossfader's value as the program's own report writes it, once a second."""
    def check(reply: Reply, run: Run) -> str:
        lines = [line for line in reply["lines"] if "fader=" in line]
        expect(bool(lines), f"no report line holds `fader=`: {reply['lines']}")
        found = re.search(FADER, lines[-1])
        got = int(found.group(1)) if found is not None else None
        expect(got is not None, f"the last report line holds no fader: {lines[-1]}")
        expect(got == want, f"the program reports fader={got}%, not {want}%")
        return f"the program reports fader={got}%"
    return check


def row_y(index: int) -> int:
    """The screen pixel a dialog row's centre sits at, from the dialog's own layout."""
    return ROW0_Y + index * ROW_H


def _bucket(name: str) -> int:
    """The dialog's file buckets: digits, then the letters, then everything else."""
    first = name[:1]
    if first.isdigit():
        return 1
    if first.isalpha() and first.isascii():
        return 2 + (ord(first.upper()) - ord("A"))
    return 0


def rows(folder: Path) -> list[str]:
    """The dialog's rows for `folder`: the parent first, then the folders and the files, sorted
    exactly as the browser orders them (`ui_name_cmp`: the folder bucket first, then the letter
    bucket, then the name folded to lower case)."""
    folders = sorted((p.name for p in folder.iterdir() if p.is_dir()),
                     key=lambda name: (_bucket(name), name.lower()))
    files = sorted((p.name for p in folder.iterdir()
                    if p.is_file() and p.suffix[1:].lower() in EXTENSIONS),
                   key=lambda name: (_bucket(name), name.lower()))
    return ["..", *folders, *files]


def row_of(folder: Path, name: str) -> int:
    """The display row `name` is at, or a failure naming what the dialog holds instead."""
    found = rows(folder)
    expect(name in found, f"{name} is not in the dialog's listing of {folder}: {found[:12]}")
    return found.index(name)


def row_args(folder: Path, name: str) -> Any:
    """A double click on `name`'s row of `folder`, placed from the copy's own listing."""
    def args(run: Run) -> dict[str, Any]:
        return {"x": LIST_X, "y": row_y(row_of(checkout(run) / folder, name)),
                "button": "left", "action": "double"}
    return args


def pointer_spot(args: Mapping[str, Any], reply: Reply) -> tuple[int, int] | None:
    """Where a mouse call left the pointer, in screen pixels: the program's own pointer when
    the reply names it, else the driver's, else the place it was sent."""
    pointer = reply.get("pointer")
    if isinstance(pointer, Mapping):
        for side in ("program", "screen", "mouse"):
            spot = pointer.get(side)
            if isinstance(spot, Mapping) and type(spot.get("x")) is int \
                    and type(spot.get("y")) is int:
                return int(spot["x"]), int(spot["y"])
    x, y = args.get("x"), args.get("y")
    return (x, y) if type(x) is int and type(y) is int else None


def controls() -> dict[str, tuple[int, int]]:
    """Each control's centre on the tracker's screen, from the map this demo carries."""
    document = json.loads(SCREEN_MAP.read_text(encoding="utf-8"))
    found: dict[str, tuple[int, int]] = {}
    for screen in document["screens"]:
        for control in screen.get("controls", []):
            x, y, width, height = control["rect"]
            found.setdefault(control["name"], (x + width // 2, y + height // 2))
    return found


def left_at(run: Run) -> tuple[int, int]:
    """Where the run's last mouse call left the pointer."""
    for reply in reversed(list(run.replies.values())):
        spot = pointer_spot({}, reply)
        if spot is not None:
            return spot
    raise AssertionError("no mouse call of the run says where the pointer is")


def eased_path(start: tuple[int, int], end: tuple[int, int],
               moves: int = CROSS_MOVES) -> list[tuple[int, int]]:
    """The points a hand's cross passes, from `start` to `end`: smoothstep spacing, so the
    pointer gathers speed and slows down instead of stepping evenly."""
    points: list[tuple[int, int]] = []
    for n in range(1, moves + 1):
        t = n / moves
        share = t * t * (3 - 2 * t)
        spot = (round(start[0] + (end[0] - start[0]) * share),
                round(start[1] + (end[1] - start[1]) * share))
        if spot != start and (not points or spot != points[-1]):
            points.append(spot)
    return points


def cross(name: str) -> Any:
    """A `perform` that walks the pointer from where it is to just short of `name`'s centre,
    one move at a time: the emulator's driver jumps, so a visible cross is several positions in
    a row, and the click that follows is the move that lands it."""
    def args(run: Run) -> dict[str, Any]:
        centre_x, centre_y = controls()[name]
        return {"steps": [{"op": "send_mouse", "x": x, "y": y}
                          for x, y in eased_path(left_at(run),
                                                 (centre_x - APPROACH_PX, centre_y))],
                "settle_seconds": 30}
    return args


def crossed(what: str) -> Any:
    """A cross the machine took: every move of it has an `ok` reply."""
    def check(reply: Reply, run: Run) -> str:
        ran = list(reply.get("ran") or [])
        total = reply.get("steps_completed")
        expect(isinstance(total, int) and total == len(ran),
               f"{total} of {len(ran)} moves have a reply: the list stopped at "
               f"{reply.get('failed_at')}")
        expect(bool(ran) and all((row.get("reply") or {}).get("status") == "ok" for row in ran),
               f"a move was refused: {ran[-1].get('reply') if ran else 'no move ran'}")
        return what
    return check


def library_args(run: Run) -> dict[str, Any]:
    """The double click that enters the MIDI folder from the root of C:, and its proof."""
    return {"x": LIST_X, "y": row_y(row_of(checkout(run) / "build", "MIDI")),
            "button": "left", "action": "double", "expect": ENTERED_LIBRARY, "seconds": 30}


def _split(folder: str) -> tuple[str, int]:
    """A dialog folder as its drive and how many folders deep it is: `C:\\MIDI\\` is one below
    the root, a bare `F:\\` is none, and the drive list (no drive) is none."""
    drive = folder[:2] if len(folder) >= 2 and folder[1] == ":" else ""
    parts = [part for part in folder[2 if drive else 0:].split("\\") if part]
    return drive.upper(), len(parts)


def route(start: str) -> list[dict[str, Any]]:
    """The mouse's walk from the folder the dialog opened in up to the root of C: (and, from
    another drive, on to the drive list and back into C:). Every click is a double click: the
    parent row climbs, and the drive list's first row is C:\\."""
    drive, deep = _split(start)
    ups = deep if drive in ("", "C:") else deep + 1
    steps: list[dict[str, Any]] = [{"op": "send_mouse", "x": LIST_X, "y": row_y(0),
                                    "button": "left", "action": "double"} for _ in range(ups)]
    if drive != "C:":            # the drive list: its first row is C:\
        steps.append({"op": "send_mouse", "x": LIST_X, "y": row_y(0), "button": "left",
                      "action": "double"})
    return steps or [{"op": "run_for", "frames": 2, "seconds": 10}]


def walked(reply: Reply, run: Run) -> str:
    """A perform of the dialog's clicks: every step ran and the program took each one."""
    ran = list(reply.get("ran") or [])
    total = reply.get("steps_completed")
    expect(isinstance(total, int) and total == len(ran),
           f"{total} of {len(ran)} steps have a reply: the list stopped at "
           f"{reply.get('failed_at')}")
    expect(bool(ran) and all((row.get("reply") or {}).get("status") == "ok" for row in ran),
           f"a click was refused: {ran[-1].get('reply') if ran else 'no step ran'}")
    return f"the pointer walked the dialog in {len(ran)} clicks"


def route_args(run: Run) -> dict[str, Any]:
    line = [ln for ln in run.replies["dialog dir"]["lines"] if "filedlg dir=" in ln][-1]
    found = re.search(DIALOG_DIR, line)
    return {"steps": route(found["dir"] if found is not None else ""), "settle_seconds": 30}


def sounding_args(run: Run) -> dict[str, Any]:
    """Wait for PopCorn's own `play=1`: the warm-up's is still in the log, so the wait starts at
    the log's size now, which is past PopCorn's open line and before its first report."""
    return {"pattern": SOUNDING, "channel": "guest", "seconds": WAIT_S,
            "since_mark": (checkout(run) / LOG).stat().st_size}


def sound_frames(run: Run) -> int:
    """The frames the captured WAV spans: from the rewind right before the capture to the film's
    last stop, which is exactly the stretch the loop's cuts show."""
    return int(run.replies["film end"]["frame"]) - int(run.replies["rewind"]["frame"])


def padded(start: str, prev: str, total: int) -> Any:
    """`run_for`'s arguments for the frames that fill a moment to `total`: a mouse call takes a
    few frames more or less from host to host, and the loop's moments must last the same."""
    def args(run: Run) -> dict[str, Any]:
        used = int(run.replies[prev]["frame"]) - int(run.replies[start]["frame"])
        return {"frames": max(1, total - used), "seconds": 30}
    return args


def captured(reply: Reply, run: Run) -> str:
    """The WAV the debugger closed: finished, audible, and the film's own length."""
    found = re.search(CAPTURED, str(reply.get("output", "")))
    expect(found is not None, f"the debugger named no WAV: {reply.get('output')!r}")
    assert found is not None
    path = Path(found["path"])
    expect(path.is_file(), f"the WAV is not there: {path}")
    head = wav.header(path)
    expect(head is not None, f"{path} is not a finished WAV")
    assert head is not None
    expect(head.samples > 0, f"{path} holds no sample")
    lo, hi = wav.levels(path)
    expect(hi > 0 or lo < 0, f"the film's sound is silent: levels {lo}..{hi}")
    span = head.samples / head.sample_rate
    want = sound_frames(run) / HZ
    expect(abs(span - want) <= 0.1,
           f"the WAV spans {span:.3f} s where the film's frames are {want:.3f} s")
    return (f"the film's sound: {head.samples} samples, {span:.2f} s at {head.sample_rate} Hz, "
            f"peaks {lo}..{hi}")


def film_sound(run: Run) -> Path:
    """Where the film's WAV is, read off the debugger's own answer."""
    found = re.search(CAPTURED, str(run.replies["capture off"].get("output", "")))
    return Path(found["path"]) if found is not None else Path()


STEPS = [
    Step("start", "start", boot, started, options=frozenset({"binary", "cwd", "display"}),
         volatile={"summary": "it carries how long the debugger took to answer",
                   "cwd": "where the reader's copy sits on the host",
                   "conf": "where the reader's copy keeps its derived conf",
                   "name": "where the reader's copy keeps its profile",
                   "held": "where the reader's copy keeps its symbol table",
                   "against": "where the reader's copy keeps its build",
                   "logfile": "where the reader's copy keeps the program's log"}),
    Step("run", "resume", {"seconds": 0},
         released("DOS boots and the autoexec hands over to the program")),
    Step("ready", "log_wait", {"pattern": r"PERF  \.", "channel": "guest", "seconds": WAIT_S},
         targeted("the program reports its own idle loop"), volatile=LOG_TIMING),
    Step("stop", "stop", {"until": "protected"},
         lambda reply, run: "the machine stopped in the program, its symbols placed",
         volatile=STOP_TIMING, optional=NOTE),
    Step("map", "screen_map_write", {"method": "load", "path": SCREEN_MAP},
         lambda reply, run: f"{reply['screens']} screen and {reply['controls']} controls, with "
                            "the program's own pointer"),
    Step("find", "screen_map_find", {}, screen_is("song"),
         volatile=STOP_TIMING, optional=NOTE),
    # The warm-up: a short song first, so the soundbank is loaded before PopCorn and the film
    # shows no load bar.
    Step("dialog", "send_mouse", {"target": "abrir", "button": "left", "expect": FILE_DIALOG,
                                  "seconds": 20},
         located("the pointer opened the program's own file dialog"), volatile=MOUSE_TIMING),
    Step("map dialog", "screen_map_find", {}, screen_is("dialog"),
         volatile=STOP_TIMING, optional=NOTE),
    Step("dialog dir", "log", {"pattern": DIALOG_DIR, "channel": "guest", "limit": 5},
         dialog_dir, volatile=READ_TIMING),
    Step("walk", "perform", route_args, walked, volatile=STOP_TIMING),
    Step("resume root", "resume", {"seconds": 0}, released("the machine lists the root")),
    Step("root", "log_wait", {"pattern": SCAN_ROOT, "channel": "guest", "seconds": WAIT_S},
         targeted("the dialog lists the root of C:"), volatile=LOG_TIMING),
    Step("stop root", "stop", {"until": "protected"},
         lambda reply, run: "the machine stopped in the program", volatile=STOP_TIMING,
         optional=NOTE),
    Step("library", "send_mouse", library_args, picked("the pointer entered the MIDI folder"),
         volatile=MOUSE_TIMING),
    Step("resume library", "resume", {"seconds": 0}, released("the machine lists the library")),
    Step("library list", "log_wait", {"pattern": SCAN_LIBRARY, "channel": "guest",
                                      "seconds": WAIT_S},
         targeted("the dialog lists the MIDI library"), volatile=LOG_TIMING),
    Step("stop library", "stop", {"until": "protected"},
         lambda reply, run: "the machine stopped in the program", volatile=STOP_TIMING,
         optional=NOTE),
    Step("warm up", "send_mouse", lambda run: {**row_args(LIBRARY, WARMUP)(run),
                                               "expect": WARMED, "seconds": 180},
         picked("the pointer opened the warm-up song and the soundbank loaded"),
         volatile=MOUSE_TIMING),
    Step("resume warm", "resume", {"seconds": 0}, released("the warm-up song starts")),
    Step("warm ready", "log_wait", {"pattern": SOUNDING, "channel": "guest", "seconds": WAIT_S},
         targeted("the warm-up song sounds"), volatile=LOG_TIMING),
    Step("stop warm", "stop", {"until": "protected"},
         lambda reply, run: "the machine stopped in the program again",
         volatile=STOP_TIMING, optional=NOTE),
    Step("warm tracker", "screen_wait", {"screen": "song", "seconds": WAIT_S},
         lambda reply, run: "the tracker is back after the warm-up", volatile=STOP_TIMING,
         optional=NOTE),
    Step("find warm", "screen_map_find", {}, screen_is("song"),
         volatile=STOP_TIMING, optional=NOTE),
    # PopCorn, through the same dialog and only with the mouse.
    Step("dialog again", "send_mouse", {"target": "abrir", "button": "left",
                                       "expect": FILE_DIALOG, "seconds": 20},
         located("the pointer opened the file dialog again"), volatile=MOUSE_TIMING),
    Step("dialog dir again", "log", {"pattern": DIALOG_DIR, "channel": "guest", "limit": 5},
         dialog_dir, volatile=READ_TIMING),
    Step("walk again", "perform", route_args, walked, volatile=STOP_TIMING),
    Step("resume root again", "resume", {"seconds": 0}, released("the machine lists the root")),
    Step("root again", "log_wait", {"pattern": SCAN_ROOT, "channel": "guest", "seconds": WAIT_S},
         targeted("the dialog lists the root of C: again"), volatile=LOG_TIMING),
    Step("stop root again", "stop", {"until": "protected"},
         lambda reply, run: "the machine stopped in the program", volatile=STOP_TIMING,
         optional=NOTE),
    Step("library again", "send_mouse", library_args,
         picked("the pointer entered the MIDI folder again"), volatile=MOUSE_TIMING),
    Step("resume library again", "resume", {"seconds": 0}, released("the machine lists it")),
    Step("library list again", "log_wait", {"pattern": SCAN_LIBRARY, "channel": "guest",
                                            "seconds": WAIT_S},
         targeted("the dialog lists the MIDI library again"), volatile=LOG_TIMING),
    Step("stop library again", "stop", {"until": "protected"},
         lambda reply, run: "the machine stopped in the program", volatile=STOP_TIMING,
         optional=NOTE),
    Step("popcorn", "send_mouse",
         lambda run: {**row_args(LIBRARY, SONG)(run), "expect": OPENED, "seconds": 180},
         picked("the pointer opened PopCorn and the program logged it"), volatile=MOUSE_TIMING),
    Step("opened", "log_wait", {"pattern": OPENED, "channel": "guest", "seconds": WAIT_S},
         opened("the program's own line names POPCORN.MID"), volatile=LOG_TIMING,
         title="Open PopCorn with the mouse",
         ask="Open ReChip and play PopCorn for ten seconds.",
         shown=("verdict", "pattern"),
         reads=("The pointer double-clicks the song in the program's own file dialog, and the "
                "program answers with the line it opened: the line names `POPCORN.MID`.")),
    Step("resume sounding", "resume", {"seconds": 0}, released("PopCorn starts playing")),
    Step("sounding", "log_wait", sounding_args,
         targeted("PopCorn sounds"), volatile=LOG_TIMING),
    Step("stop film", "stop", {"until": "protected"},
         lambda reply, run: "the machine stopped in the program before the film",
         volatile=STOP_TIMING, optional=NOTE),
    Step("tracker", "screen_wait", {"screen": "song", "seconds": WAIT_S},
         lambda reply, run: "the tracker is back: no load bar", volatile=STOP_TIMING,
         optional=NOTE),
    Step("settle", "run_for", {"frames": 90, "seconds": 30},
         lambda reply, run: "the program is idle on the tracker before the film",
         volatile=STOP_TIMING, optional=NOTE),
    Step("find film", "screen_map_find", {}, screen_is("song"),
         volatile=STOP_TIMING, optional=NOTE),
    Step("rewind", "send_mouse", {"target": "rewind", "button": "left", "expect": REWOUND,
                                  "seconds": 10},
         located("the pointer put the song at its first row"), volatile=MOUSE_TIMING),
    Step("at mid", "log", {"pattern": FADER, "channel": "guest", "limit": 5}, fader_is(0),
         volatile=READ_TIMING),
    # The film starts here: the capture and the cut begin at the same stop.
    Step("capture on", "debug", {"command": "CAPTURE WAV ON"},
         lambda reply, run: "the mixer writes the film's sound from here",
         volatile={"output": "the debugger's own line, whose path is empty until the first data"}),
    Step("mark", "log", {"pattern": r"PERF  \.", "channel": "guest", "limit": 1},
         lambda reply, run: "the loop's first frame is the one the picture stands on",
         volatile=READ_TIMING),
    Step("mid pad", "run_for", {"frames": FILM_S[0] * HZ, "seconds": 30},
         lambda reply, run: f"the original MIDI plays {FILM_S[0]} s",
         volatile=STOP_TIMING, optional=NOTE),
    Step("cross to ay", "perform", cross("ay"),
         crossed("the pointer crossed the screen to the AY snap"), volatile=STOP_TIMING),
    Step("ay", "send_mouse", {"target": "ay", "button": "left", "expect": CHIP, "seconds": 10},
         located("the pointer put the crossfader on the AY chip"), volatile=MOUSE_TIMING,
         title="Switch to the AY chip with the mouse",
         ask="Switch the crossfader to the AY chip.",
         shown=("target", "arrived"),
         reads=("The map names the crossfader's AY snap. The program logs `fader=100%` at the "
                "click, so the step proves the switch in the program's own words.")),
    Step("ay pad", "run_for", padded("mid pad", "ay", FILM_S[1] * HZ),
         lambda reply, run: f"the chip plays {FILM_S[1]} s",
         volatile=STOP_TIMING, optional=NOTE),
    Step("cross to mid", "perform", cross("mid"),
         crossed("the pointer crossed back to the MIDI snap"), volatile=STOP_TIMING),
    Step("mid again", "send_mouse", {"target": "mid", "button": "left", "expect": MIX,
                                     "seconds": 10},
         located("the pointer put the crossfader back on the MIDI"), volatile=MOUSE_TIMING,
         title="Switch back to the MIDI with the mouse",
         ask="Switch the crossfader back to the MIDI.",
         shown=("target", "arrived"),
         reads=("The same map control, the other snap: the program logs `fader=0%` at the "
                "click, so the switch is the program's own report, not the pointer's.")),
    Step("mid pad again", "run_for", padded("ay pad", "mid again", FILM_S[2] * HZ),
         lambda reply, run: f"the original MIDI plays {FILM_S[2]} s",
         volatile=STOP_TIMING, optional=NOTE),
    Step("cross to ay again", "perform", cross("ay"),
         crossed("the pointer crossed to the AY snap again"), volatile=STOP_TIMING),
    Step("ay again", "send_mouse", {"target": "ay", "button": "left", "expect": CHIP,
                                    "seconds": 10},
         located("the pointer put the crossfader on the AY chip again"), volatile=MOUSE_TIMING),
    Step("ay pad again", "run_for", padded("mid pad again", "ay again", FILM_S[3] * HZ),
         lambda reply, run: f"the chip plays {FILM_S[3]} s",
         volatile=STOP_TIMING, optional=NOTE),
    Step("film end", "run_for", {"frames": FILM_S[4] * HZ, "seconds": 30},
         lambda reply, run: f"the chip plays the last {FILM_S[4]} s",
         volatile=STOP_TIMING, optional=NOTE),
    Step("capture off", "debug", {"command": "CAPTURE WAV OFF"}, captured,
         volatile={"output": "the debugger's own line, which names the file it closed"}),
    # The still must read the same on every run: the song is paused, rewound and given a full
    # bar, the pointer parked off every control.
    Step("pause", "send_mouse", {"target": "play", "button": "left", "expect": PAUSED,
                                 "seconds": 10},
         located("the song paused"), volatile=MOUSE_TIMING),
    Step("rewind again", "send_mouse", {"target": "rewind", "button": "left", "expect": REWOUND,
                                        "seconds": 10},
         located("the song back at its first row"), volatile=MOUSE_TIMING),
    Step("resume for the still", "send_mouse", {"target": "play", "button": "left",
                                                "expect": PLAYING, "seconds": 10},
         located("the song playing again to fill the bar"), volatile=MOUSE_TIMING),
    Step("fill", "run_for", {"frames": 220, "seconds": 30},
         lambda reply, run: "the bar's pre-buffer filled", volatile=STOP_TIMING, optional=NOTE),
    Step("pause for the still", "send_mouse", {"target": "play", "button": "left",
                                               "expect": PAUSED, "seconds": 10},
         clicked("the song paused where the bar is full"), volatile=MOUSE_TIMING),
    Step("rewind for the still", "send_mouse", {"target": "rewind", "button": "left",
                                                "expect": REWOUND, "seconds": 10},
         located("the song back at its first row"), volatile=MOUSE_TIMING),
    Step("park", "send_mouse", {"target": "pattern"},
         clicked("the pointer off every control"), volatile=MOUSE_TIMING),
    Step("still", "run_for", {"frames": 200, "seconds": 30},
         lambda reply, run: "the meter has fallen and the picture is still",
         volatile=STOP_TIMING, optional=NOTE),
    Step("screen", "screen_view", lambda run: {"dest": run.dir / "screen.png"}, pictured),
    Step("close", "close", {}, quit_cleanly,
         volatile={"cwd": "where the reader's copy sits on the host",
                   "captures": "the run's own directory"}),
]

DEMO = Demo(
    name="rechip", root=ROOT, server=[sys.executable, "-m", "scry_dosbox_x.server"],
    readme=HERE / "README.md", steps=STEPS,
    capture=lambda run: run.dir / "screen.png",
    moments=(Moment("mark", "mid pad",
                    "The original MIDI plays for four seconds."),
             Moment("mid pad", "ay pad",
                    "The pointer snaps the crossfader to AY: the chip's conversion, alone."),
             Moment("ay pad", "mid pad again",
                    "It snaps back to MIDI: the original, still in step with the pattern."),
             Moment("mid pad again", "ay pad again",
                    "AY again: the pointer snaps to the chip, and its conversion plays."),
             Moment("ay pad again", "film end",
                    "The AY conversion carries the melody, uncut, to the end of the film.")),
    alt="SCRY opening PopCorn in ReChip! with the mouse and switching the crossfader between the "
        "original MIDI and the AY chip through a sixteen-second stretch, the song playing "
        "throughout",
    video=video,
    sound_path=film_sound,
    offers=frozenset({"cwd", "display"}), reads=frozenset({"cwd"}), precheck=checked,
    volatile=VOLATILE_PROGRAM,
    host_args={"cwd": "the reader's copy of the program",
               "display": DISPLAY,
               "profile": "the reader's copy of the program",
               "captures_dir": "the run's own directory",
               "symbols": "the reader's copy of the program",
               "since_mark": "a byte position in the log, where it ended before the wait: how "
                             "much the program wrote is the host's pace",
               "milliseconds": "how far the stop was from the pulse's next lit half, which "
                               "follows where the host stopped it"})

if __name__ == "__main__":
    isolated_store("rechip")
    sys.exit(core.main(DEMO))
