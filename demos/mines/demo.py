"""The Minesweeper demo: `MINES.COM`, a game this repository builds, played at VESA 800 x 600 by
the calls the README's prompt asks an MCP client to make, each answer checked. `--help` says how
to run it.

It walks a debugger through a program with several screens: every screen recognised off the
screen map before a click lands on it, the menu used by name, the mines read out of the game's
memory by symbol, and the board cleared without a miss with the program's own arrow travelling
from cell to cell. The film is one continuous stretch of the session's own video: it starts at
the title, shows the clicks that start the board, the read, the first safe click and the walk
that opens the rest, and ends on the win dialog. Its sound is the run's own, captured off the
Sound Blaster over the same retraces.

After the film a mine is stepped on on purpose, so the explosion can be recorded off the Sound
Blaster and held, sample for sample, against the recording committed beside this file
(`boom.wav`). That recording starts where the click's post leaves the machine, a few retraces
after the game took the click, so it holds the explosion from there on: what it holds is decided
by the game's sound and timing and by the input route's own pacing, and a change to any of them
makes that check fail. The run's own `run.wav`, beside its transcript, is then the new reference
to copy over it. The session is windowed so the game can be watched; nothing in it needs the
window.
"""

from __future__ import annotations

import json
import shutil
import sys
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
    StepFailed,
    window_args,
)

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # so `demos` imports as it checks
from demos.host import (  # noqa: E402
    INPUT_TIMING,
    RETRACE_STOP,
    VOLATILE,
    expect,
    isolated_store,
    loaded,
    pictured,
    precheck,
    seen,
    started,
    symbols_at,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
#: These mirror mines.asm: a beginner's board, its cells' size, and where the pointer waits
#: while a screen is read, off every region the map signs.
ROWS, COLS, MINES, CELL = 9, 9, 10, 24
PARK = (790, 590)
#: How many retraces a still screen is held for in the film: the title before the game starts,
#: and the board while its mines are read.
TITLE_FRAMES = 60
MINES_FRAMES = 90
#: The retraces a mouse move and a click take, read off the run's own replies: the input route's
#: frame spacing and the game's loop spend them whether the pointer is still or pressing.
MOVE_FRAMES, CLICK_FRAMES = 15, 25
#: The most frames one of the clear's moments may hold: a moment lasts at most four seconds at
#: the game's 70 retraces a second.
CLEAR_MOMENT_FRAMES = 280
#: The performs the clear is cut into, one moment each: a loop shows at most five moments and
#: the film spends two on the title and the safe click.
CLEAR_GROUPS = 3
#: Retraces recorded from where the click's post leaves the machine: the explosion lasts 0.6 s,
#: the screen retraces 70 times a second, and the post has already run a few of them.
BOOM_FRAMES = 45
#: The retraces run at the win, which the explosion's reference sound was made with.
WIN_FRAMES = 240
#: The retraces a second the game's display runs at, which the film's cuts are counted in.
HZ = 70
WAIT_S = 60


def video(run: Run) -> Path:
    """Where the session records itself: the film's AVIs and the captured WAV."""
    return run.dir / "video"


def boot(run: Run) -> dict[str, Any]:
    """A fresh log, state directory and video of this demo's own under the run's: the server
    writes no file over an existing one."""
    (run.dir / "mines-e9.log").unlink(missing_ok=True)
    (run.dir / "run.wav").unlink(missing_ok=True)
    shutil.rmtree(video(run), ignore_errors=True)
    states = run.dir / "mines-states"
    shutil.rmtree(states, ignore_errors=True)
    return {**window_args(run), "conf": HERE / "mines.conf", "cwd": HERE, "session_seconds": 900,
            "program": "MINES.COM", "break_on_int3": True,
            "logfile": run.dir / "mines-e9.log", "state_dir": states,
            "capture_video": True, "captures_dir": video(run)}


def at_ready(reply: Reply, run: Run) -> str:
    expect(reply["instruction"]["text"] == "int 3", f"stopped at {reply['instruction']}")
    cs = str(reply["pc"]).split(":")[0]
    return f"the program's own int 3, in VBE mode 103h, loaded at {cs}"


def found(name: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply["matched"] is True and reply["screen"] == name,
               f"screen_map_find answered {reply.get('screen', 'no screen')}, not {name}")
        named = ", ".join(c["name"] for c in reply["controls"])
        return f"the {name} screen, its controls {named}"
    return check


def size(reply: Reply, run: Run) -> str:
    rows, cols = bytes.fromhex(reply["hex"])
    expect((rows, cols) == (ROWS, COLS), f"a {rows} x {cols} board, not {ROWS} x {COLS}")
    return f"rows {rows}, cols {cols}"


def mines_of(reply: Reply) -> list[tuple[int, int]]:
    cells = bytes.fromhex(reply["hex"])
    return [divmod(i, COLS) for i, b in enumerate(cells) if b]


def mines_read(reply: Reply, run: Run) -> str:
    at = mines_of(reply)
    expect(len(at) == MINES, f"{len(at)} mines in the board, not {MINES}")
    return "mines at " + ", ".join(f"{r},{c}" for r, c in at)


def origin(run: Run, step: str = "origin") -> tuple[int, int]:
    raw = bytes.fromhex(run.replies[step]["hex"])
    return int.from_bytes(raw[:2], "little"), int.from_bytes(raw[2:], "little")


def origin_read(reply: Reply, run: Run) -> str:
    raw = bytes.fromhex(reply["hex"])
    x, y = int.from_bytes(raw[:2], "little"), int.from_bytes(raw[2:], "little")
    expect((x, y) == ((800 - COLS * CELL) // 2, 24 + (552 - ROWS * CELL) // 2),
           f"the board's corner at {x},{y}")
    return f"the board's top-left corner at pixel {x},{y}"


def centre(run: Run, row: int, col: int) -> tuple[int, int]:
    x, y = origin(run)
    return x + col * CELL + CELL // 2, y + row * CELL + CELL // 2


def controls() -> dict[str, tuple[int, int]]:
    """Each control's centre on the game's screens, from the map this demo carries."""
    document = json.loads((HERE / "mines-screen-map.json").read_text(encoding="utf-8"))
    found: dict[str, tuple[int, int]] = {}
    for screen in document["screens"]:
        for control in screen.get("controls", []):
            x, y, width, height = control["rect"]
            found.setdefault(control["name"], (x + width // 2, y + height // 2))
    return found


def plan(mines: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """The fewest clicks that open every safe cell, the game's own flood fill played out: a cell
    with no mine around it opens its neighbours, so one click opens a whole empty region. Only
    cells the memory says are safe are clicked: a click on a mine loses the game."""
    mined = set(mines)

    def around(r: int, c: int) -> list[tuple[int, int]]:
        return [(r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1)
                if (dr or dc) and 0 <= r + dr < ROWS and 0 <= c + dc < COLS]

    opened: set[tuple[int, int]] = set()
    clicks = []
    for cell in ((r, c) for r in range(ROWS) for c in range(COLS)):
        if cell in mined or cell in opened:
            continue
        clicks.append(cell)
        todo = [cell]
        opened.add(cell)
        while todo:
            here = todo.pop()
            if any(n in mined for n in around(*here)):
                continue
            for n in around(*here):
                if n not in mined and n not in opened:
                    opened.add(n)
                    todo.append(n)
    return clicks


def eased_path(start: tuple[int, int], end: tuple[int, int],
               moves: int) -> list[tuple[int, int]]:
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


def travel(start: tuple[int, int], end: tuple[int, int]) -> list[dict[str, Any]]:
    """The moves a hand makes between two clicks: none when the click lands the last pixels,
    one midpoint for a short leg, two for a long one."""
    span = max(abs(end[0] - start[0]), abs(end[1] - start[1]))
    if span <= CELL:
        return []
    moves = 3 if span > 3 * CELL else 2
    return [{"op": "send_mouse", "x": x, "y": y} for x, y in eased_path(start, end, moves)]


def walk(start: tuple[int, int], cells: list[tuple[int, int]],
         run: Run) -> list[list[dict[str, Any]]]:
    """One leg per cell: the pointer eased to it, then the click that opens it."""
    legs = []
    spot = start
    for r, c in cells:
        end = centre(run, r, c)
        steps = travel(spot, end)
        steps.append({"op": "send_mouse", "x": end[0], "y": end[1], "button": "left",
                      "expect": f"REVEAL {r} {c} "})
        legs.append(steps)
        spot = end
    return legs


def leg_frames(leg: list[dict[str, Any]]) -> int:
    return MOVE_FRAMES * (len(leg) - 1) + CLICK_FRAMES


def split_film(legs: list[list[dict[str, Any]]]) -> list[list[list[dict[str, Any]]]]:
    """The legs cut into the performs the film's clear moments show, the longest moment as
    short as a moment can be: the pointer is never teleported over a cut, because each perform
    starts where the one before ended."""
    n = len(legs)
    if n < CLEAR_GROUPS:
        raise AssertionError(f"{n} legs cannot make {CLEAR_GROUPS} performs")
    frames = [leg_frames(leg) for leg in legs]
    best: tuple[int, int, int] | None = None
    for i in range(1, n - 1):
        for j in range(i + 1, n):
            worst = max(sum(frames[:i]), sum(frames[i:j]), sum(frames[j:]))
            if best is None or worst < best[0]:
                best = (worst, i, j)
    assert best is not None
    worst, i, j = best
    if worst > CLEAR_MOMENT_FRAMES:
        raise AssertionError(f"the clickiest perform would hold {worst} frames, past the "
                             f"{CLEAR_MOMENT_FRAMES} one moment shows")
    return [legs[:i], legs[i:j], legs[j:]]


def groups(run: Run) -> list[list[list[dict[str, Any]]]]:
    """The clear as the three performs the film shows, each a list of legs of steps."""
    cells = plan(mines_of(run.replies["mines"]))[1:]
    return split_film(walk(centre(run, *first_safe(run)), cells, run))


def first_safe(run: Run) -> tuple[int, int]:
    """The first cell the memory says is safe, and the one its own click opens."""
    return plan(mines_of(run.replies["mines"]))[0]


def between(start: str, end: str) -> Any:
    """A perform that walks the pointer from one control's centre to another's."""
    def args(run: Run) -> dict[str, Any]:
        return {"steps": travel(controls()[start], controls()[end]), "summaries": True}
    return args


def safe_walk(run: Run) -> dict[str, Any]:
    """The pointer's walk from the control that started the board to the first safe cell; the
    click that opens it is the step after, so the walk is shown before the board changes."""
    return {"steps": travel(controls()["beginner"], centre(run, *first_safe(run))),
            "summaries": True}


def walked(reply: Reply, run: Run) -> str:
    ran = list(reply.get("ran") or [])
    expect(reply["steps_completed"] == len(ran),
           f"{reply['steps_completed']} of {len(ran)} moves have a reply, failed at "
           f"{reply['failed_at']}")
    expect(all((row.get("reply") or {}).get("status") == "ok" for row in ran),
           "a move was refused")
    return f"the pointer walked {len(ran)} moves"


def safe_click(run: Run) -> dict[str, Any]:
    r, c = first_safe(run)
    x, y = centre(run, r, c)
    return {"x": x, "y": y, "button": "left", "expect": f"REVEAL {r} {c} "}


def safe_opened(reply: Reply, run: Run) -> str:
    r, c = first_safe(run)
    expect(reply["verify"]["seen"] is True, f"verify {reply['verify']}")
    return f"a left click on the safe cell at {r},{c}: the game revealed it"


def clear_args(part: int) -> Any:
    def args(run: Run) -> dict[str, Any]:
        cut = groups(run)[part]
        return {"steps": [step for leg in cut for step in leg], "summaries": True}
    return args


def cleared(part: int) -> Any:
    def check(reply: Reply, run: Run) -> str:
        cut = groups(run)[part]
        wanted = sum(len(leg) for leg in cut)
        expect(reply["steps_completed"] == wanted,
               f"{reply['steps_completed']} of {wanted} steps, failed at {reply['failed_at']}")
        return f"{len(cut)} clicks, the pointer walked to each: every cell they open is safe"
    return check


def drawn(what: str) -> Any:
    """A run to the game's loop, which it re-enters only once a click's drawing is done."""
    def check(reply: Reply, run: Run) -> str:
        expect(reply["verdict"] == "TARGET", f"verdict {reply['verdict']}")
        return what
    return check


def back_in_loop(name: str, what: str) -> Step:
    return Step(name, "run_to", {"ref": "main_loop", "control": "retrace", "seconds": WAIT_S},
                drawn(what))


def won(reply: Reply, run: Run) -> str:
    expect(reply["lines_total"] == 1, f"the game logged WIN {reply['lines_total']} times")
    return "the game logged WIN"


def parked(reply: Reply, run: Run) -> str:
    expect(reply["driver_arrived"] is True,
           f"the pointer read back at {reply['pointer']['screen']}")
    return f"the pointer parked at {PARK[0]},{PARK[1]}, off every region the map signs"


def first_mine(run: Run) -> tuple[int, int]:
    return mines_of(run.replies["next mines"])[0]


def step_on(run: Run) -> dict[str, Any]:
    r, c = first_mine(run)
    x, y = centre(run, r, c)
    return {"x": x, "y": y, "button": "left", "expect": f"BOOM {r} {c}$"}


def stepped(reply: Reply, run: Run) -> str:
    r, c = first_mine(run)
    expect(reply["driver_arrived"] is True,
           f"the pointer read back at {reply['pointer']['screen']}")
    expect(reply["verify"]["seen"] is True, f"verify {reply['verify']}")
    return (f"a left click on the mine at {r},{c}, the machine left stopped a few retraces "
            f"later, the explosion already sounding")


def boom_said(reply: Reply, run: Run) -> str:
    r, c = first_mine(run)
    lines = [ln.split(": ", 1)[-1] for ln in reply["lines"]]
    expect(lines == [f"BOOM {r} {c}"], f"the game logged {lines}")
    return f"the game logged BOOM {r} {c}"


def recorded(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED", f"verdict {reply['verdict']}")
    return f"{BOOM_FRAMES} retraces recorded from where the click left the machine"


def heard(reply: Reply, run: Run) -> str:
    left = reply["measures"][0]
    expect(left["silent"] is False, f"the recording is silent: {left}")
    return f"a sound, peaking at {left['peak_dbfs']} dBFS"


def exact(reply: Reply, run: Run) -> str:
    expect(reply["exact"] is True, f"the explosion differs from boom.wav: {reply['class']}, "
                                   f"{reply['snr_db']} dB")
    return "the explosion is boom.wav, sample for sample"


def film_sound(run: Run) -> Path:
    """Where the film's WAV is, read off the debugger's own answer."""
    closed = run.replies.get("film sound off")
    captures = closed.get("captures") if closed is not None else None
    for entry in captures or []:
        if entry.get("kind") == "wav" and entry.get("path"):
            return Path(str(entry["path"]))
    return Path()


def captured(reply: Reply, run: Run) -> str:
    """The WAV the debugger closed: finished, audible, and the film's own length."""
    path = film_sound(run)
    expect(path.is_file(), f"the debugger closed no WAV: {reply.get('captures')}")
    head = wav.header(path)
    if head is None:
        raise StepFailed(f"{path} is not a finished WAV")
    expect(head.samples > 0, f"{path} holds no sample")
    lo, hi = wav.levels(path)
    expect(hi > 0 or lo < 0, f"the film's sound is silent: levels {lo}..{hi}")
    span = head.samples / head.sample_rate
    want = (int(run.replies["cleared drawn"]["frame"])
            - int(run.replies["title"]["frame"])) / HZ
    expect(abs(span - want) <= 0.5,
           f"the WAV spans {span:.3f} s where the film's frames are {want:.3f} s")
    return (f"the film's sound: {head.samples} samples, {span:.2f} s at {head.sample_rate} Hz, "
            f"peaks {lo}..{hi}")


STEPS = [
    Step("start", "start", boot, started, options=frozenset({"binary", "display"}),
         volatile={"summary": "it carries how long the debugger took to answer"}),
    Step("ready", "resume", {"seconds": WAIT_S}, at_ready),
    Step("symbols", "symbols_load", symbols_at(HERE / "mines.sym"), loaded),
    Step("map", "screen_map_write", {"method": "load", "path": HERE / "mines-screen-map.json"},
         lambda reply, run: f"{reply['screens']} screens and {reply['controls']} controls "
                            "loaded"),
    Step("title", "run_to", {"ref": "main_loop", "control": "retrace", "seconds": WAIT_S},
         drawn("the game's loop reached: the title drawn and the pointer up"),
         title="Run to a routine by its name",
         ask="Run the game until it reaches `main_loop`.",
         shown=("summary", "verdict"),
         reads=("`TARGET` means the run stopped at `main_loop`, where the game goes once its "
                "title is drawn. So the screen read next is whole on any computer.")),
    Step("is title", "screen_map_find", {}, found("title")),
    # The film starts here: the debugger writes the mixer's output from this stop, and the
    # video the session records itself carries the same frames.
    Step("film sound on", "debug", {"command": "CAPTURE WAV ON"},
         lambda reply, run: "the mixer writes the film's sound from here",
         volatile={"output": "the debugger's own line, whose path is empty until the first data",
                   "summary": "it carries the length of the debugger's own line, which names "
                              "the run's directory"}),
    Step("title hold", "run_for", {"frames": TITLE_FRAMES, "seconds": WAIT_S},
         lambda reply, run: f"{TITLE_FRAMES} retraces with the title up",
         volatile={**RETRACE_STOP,
                   **{key: "it names the instruction or the clock a retrace stop lands on, "
                           "which drift with the host's cycles"
                      for key in ("summary", "emulated_before_s", "emulated_after_s")},
                   "cycles": "the emulator's own count, a few cycles apart from run to run"},
         optional={"note": "it comes only when the stop landed in a ROM handler, which is the "
                           "host's"}),
    Step("play", "send_mouse", {"target": "start", "button": "left", "expect": "NEW 9 9 10$"},
         seen("a click on the title started a beginner's game"), volatile=INPUT_TIMING),
    back_in_loop("board drawn", "the board drawn"),
    Step("is board", "screen_map_find", {}, found("board")),
    Step("menu walk", "perform", between("start", "game"), walked),
    Step("menu", "send_mouse", {"target": "game", "button": "left", "expect": "MENU OPEN$"},
         seen("Game opened the menu"), volatile=INPUT_TIMING),
    back_in_loop("menu drawn", "the menu drawn"),
    Step("is menu", "screen_map_find", {}, found("menu")),
    Step("level walk", "perform", between("game", "beginner"), walked),
    Step("level", "send_mouse", {"target": "beginner", "button": "left", "expect": "NEW 9 9 10$"},
         seen("Beginner started a new beginner's game"), volatile=INPUT_TIMING),
    back_in_loop("board again", "the new board drawn"),
    Step("is board again", "screen_map_find", {}, found("board")),
    Step("size", "read_memory", {"ref": "rows", "length": 2}, size),
    Step("mines", "read_memory", {"ref": "mines", "length": ROWS * COLS}, mines_read,
         title="Read the board out of memory",
         ask="Read the 81 bytes at `mines`, the game's own table of where the mines are.",
         shown=("summary", "length"),
         reads=("`mines` is a symbol of the build, one byte per cell. Where the mines are is "
                "data the server can read and a player cannot.")),
    Step("mines hold", "run_for", {"frames": MINES_FRAMES, "seconds": WAIT_S},
         lambda reply, run: f"{MINES_FRAMES} retraces with the board up while its mines are read",
         volatile={**RETRACE_STOP,
                   **{key: "it names the instruction or the clock a retrace stop lands on, "
                           "which drift with the host's cycles"
                      for key in ("summary", "emulated_before_s", "emulated_after_s")},
                   "cycles": "the emulator's own count, a few cycles apart from run to run"},
         optional={"note": "it comes only when the stop landed in a ROM handler, which is the "
                           "host's"}),
    Step("origin", "read_memory", {"ref": "board_x", "length": 4}, origin_read),
    Step("safe walk", "perform", safe_walk, walked),
    Step("safe", "send_mouse", safe_click, safe_opened, volatile=INPUT_TIMING),
    back_in_loop("safe drawn", "the first safe cell and its neighbours opened"),
    Step("clear a", "perform", clear_args(0), cleared(0),
         title="Walk the pointer over the safe cells",
         ask=("Open every safe cell, walking the pointer to each and waiting for the game to "
              "log its reveal."),
         shown=("summary", "steps_completed"),
         reads=("Each click waits for the line the game logs when it reveals that cell, so a "
                "click that missed fails at once; the pointer's moves are cells it passes.")),
    Step("clear b", "perform", clear_args(1), cleared(1)),
    Step("clear c", "perform", clear_args(2), cleared(2)),
    back_in_loop("cleared drawn", "the last reveal and the win dialog drawn"),
    Step("film sound off", "debug", {"command": "CAPTURE WAV OFF"}, captured,
         volatile={"output": "the debugger's own line, which names the file it closed",
                   "summary": "it carries the length of the debugger's own line, which names "
                              "the run's directory"}),
    Step("won", "log", {"channel": "guest", "pattern": "WIN$"}, won),
    Step("park", "send_mouse", {"x": PARK[0], "y": PARK[1]}, parked),
    Step("is win", "screen_map_find", {}, found("win")),
    Step("screen", "screen_view", lambda run: {"dest": run.dir / "screen.png"}, pictured),
    # These retraces are part of what the explosion is compared from, sample for sample: the
    # reference was recorded with as many between the win and the click that follows.
    Step("win", "run_for", {"frames": WIN_FRAMES, "seconds": WAIT_S},
         lambda reply, run: f"{WIN_FRAMES} retraces with the win dialog up",
         volatile={**RETRACE_STOP,
                   **{key: "it names the instruction or the clock a retrace stop lands on, "
                           "which drift with the host's cycles"
                      for key in ("summary", "emulated_before_s", "emulated_after_s")},
                   "cycles": "the emulator's own count, a few cycles apart from run to run"},
         optional={"note": "it comes only when the stop landed in a ROM handler, which is the "
                           "host's"}),
    Step("again", "send_mouse", {"target": "ok", "button": "left", "expect": "NEW 9 9 10$"},
         seen("OK started the next game"), volatile=INPUT_TIMING),
    back_in_loop("next board drawn", "the next board drawn"),
    Step("next mines", "read_memory", {"ref": "mines", "length": ROWS * COLS}, mines_read),
    Step("mine", "send_mouse", step_on, stepped, volatile=INPUT_TIMING),
    Step("boom", "log", {"channel": "guest", "pattern": "BOOM"}, boom_said),
    Step("record", "audio_record", lambda run: {"frames": BOOM_FRAMES,
                                                "dest": run.dir / "run.wav"}, recorded,
         volatile={"path": "the run's own directory"}),
    Step("exact", "audio_compare", lambda run: {"method": "diff", "a": run.dir / "run.wav",
                                                "b": HERE / "boom.wav", "align": False},
         exact, volatile={"a": "the run's own directory"},
         title="Compare a sound with its reference",
         ask="Compare the explosion you recorded with `boom.wav`, sample by sample.",
         shown=("summary", "exact"),
         reads=("`exact` is true only when every sample is equal. The recording comes from the "
                "emulated Sound Blaster's digital output, not from the speakers.")),
    Step("heard", "audio_compare", lambda run: {"method": "measure",
                                                "path": run.dir / "run.wav"}, heard,
         volatile={"path": "the run's own directory"}),
    Step("park again", "send_mouse", {"x": PARK[0], "y": PARK[1]}, parked),
    Step("is lose", "screen_map_find", {}, found("lose")),
    Step("close", "close", {}, lambda reply, run: f"closed: {reply['ended_by']}"),
]


DEMO = Demo(
    name="mines", root=ROOT, server=[sys.executable, "-m", "scry_dosbox_x.server"],
    readme=HERE / "README.md", steps=STEPS,
    capture=lambda run: run.dir / "screen.png",
    moments=(Moment("title", "board again",
                    "The title, and the Game menu's Beginner: SCRY starts the board it will "
                    "read."),
             Moment("board again", "safe drawn",
                    "It reads the 81 bytes that say where the mines are, then clicks a cell "
                    "they say is safe."),
             Moment("safe drawn", "clear a",
                    "The pointer walks from cell to cell, opening the board the memory mapped."),
             Moment("clear a", "clear b",
                    "Each click waits for the game's own reveal, so none lands on a mine."),
             Moment("clear b", "cleared drawn",
                    "The last safe cells open, and the game says every safe cell is open.")),
    alt="Minesweeper's board cleared without a miss: SCRY reads where the mines are, then walks "
        "the pointer from cell to cell and opens every safe cell",
    video=video,
    sound_path=film_sound,
    precheck=precheck, offers=frozenset({"display"}),
    host_args={"display": DISPLAY,
               "captures_dir": "the run's own directory"},
    volatile=VOLATILE)


if __name__ == "__main__":
    isolated_store("mines")
    sys.exit(core.main(DEMO))
