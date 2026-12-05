"""The Monkey Island demo: LucasArts' The Secret of Monkey Island, the 1992 Enhanced CD, driven by
name off a screen map with the guest's own mouse, then written into while it is stopped: the
lookout on the opening cliff answers with a conversation of ours, and the CD plays the opening
theme from the bar where the logo enters, every answer checked. `--help` says how to run it.

Nothing of the game is in this repository: `--cwd` names the directory holding the reader's
disc image (`monkey.cue` and its BINs), mounted as the CD drive with its audio tracks, and the
demo refuses any other pressing, because the script's addresses and the theme's sectors are
that disc's.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
import wave
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from scry_core import demo as core
from scry_core import motion, timeline, wav
from scry_core.demo import (
    DISPLAY,
    Demo,
    Lead,
    Moment,
    Reply,
    Run,
    Step,
    window_args,
)
from scry_core.verdict import Invalid

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # so `demos` imports as it checks
from demos import host  # noqa: E402
from demos.host import VOLATILE, expect, isolated_store, started  # noqa: E402
from demos.monkey import lookout  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
#: The disc's files the demo reads, with their sha256: the CUE sheet, the data track (the game)
#: and track 18 (the opening theme), as the 1992 Enhanced CD, multilingual OEM, pressed them.
DISC = {"monkey.cue": "6a28d6f905010caef6b0582aaa0e0b60218d5aa3a5b2cc20a7b6265b5f996351",
        "monkey01.bin": "73cd16ea87fd65af852d06730bdd75cdf3260d0415173deb039af55c17ab5fc8",
        "monkey18.bin": "bebb584e1a2b8a03a4945c379576c631ba8915f1df6d696d7d86c23447189d5a"}
THEME = "monkey18.bin"
RAW_SECTOR = 2352
#: Red Book's lead-in: sector 0 of the first track is 2 seconds into the disc.
LEAD_IN = 150
#: Where the Monkey Island logo enters the intro, in CD sectors (75 a second) into the theme.
LOGO = 1567
#: Retraces the theme is recorded for once the drive is told where to start.
THEME_FRAMES = 560
#: The least SNR, in dB, at which a recording is the disc's own samples.
MIN_SNR_DB = 40
#: Samples DOSBox-X's mixer takes to hand out the drive's first one, the same on every run: the
#: reference is laid that late, and the two are held sample for sample, since aligning by onset
#: cannot place the theme's soft first bar to the sample.
MIXER_LAG = 2
#: Why a stop's place is hidden in the transcript: the game paces itself by where the CD has
#: played to, which follows the host's audio clock, so a retrace lands at another instruction of
#: the same wait loop from one run to the next while every screen and sample stays the same.
WAIT_LOOP = "where in the game's wait loop the stop landed, which follows the CD's playback"
#: Where a stop in the game's wait loop landed, as a reply shows it: a recording ends on such a
#: stop, and a state saved at one carries it to the first read after the load.
STOP_PLACE = {key: WAIT_LOOP for key in ("pc", "regs", "instruction", "cause")}
#: What a step that stops in the game's wait loop shows of where it stopped, its summary too.
STOP_IN_LOOP = {"summary": WAIT_LOOP, **STOP_PLACE}
#: Where the game keeps its own pointer, in its 320 x 200 units: two words of `MONKEY.EXE`'s main
#: block, this pressing and conf. Declared once the game runs, since the launcher's language menu
#: is another program and holds other data there.
GAME_POINTER = {"x": "2000:94EA", "y": "2000:94EC", "bytes": 2}
#: Where the pointer waits while a screen is judged: over the sky, off every region the map signs.
SKY = {"op": "send_mouse", "x": 250, "y": 20}
#: Where the pointer goes once a line is picked: above the menu, so the next one is judged whole.
AWAY = {"op": "send_mouse", "x": 160, "y": 60}
#: Where the pointer waits before the film, above the lookout's choices: the travel that follows
#: starts here and the game draws it as the hand moves.
PARK = (160, 60)
#: The moves the pointer's travel to the choice is sent in: enough for a hand to start and stop,
#: and few, because each move waits for the game to read it.
CROSS_MOVES = 6
#: Where the pointer comes to rest short of a control: the click that follows lands the last
#: pixels, so its own move goes in as motion the game reads.
APPROACH_PX = 4
#: One display frame a second: the mode's 70 Hz, the rate the film's frames are counted in.
HZ = 70
#: How long a step waits for the screen it brings: a walk or a speech ends well inside it on a
#: host of any speed, and the wait ends at the screen, never at the bound.
ARRIVE_S = 180
#: The launcher's language menu and the lookout's lines are judged every so many retraces: the
#: launcher has no symbols and no log, and the lines are paced by the CD (`line`); each judgement
#: stops the machine and reads the frame.
JUDGED_EVERY = 7
#: Where SCUMM leaves the loop that waits for its next tick (`MONKEY.EXE`'s code segment, this
#: pressing): by then it has copied the frame it built to the screen and set its palette, so a
#: screen judged after it is whole. The code segment is the program's PSP plus 0x10.
TICK_OFFSET = 0x011E
#: SCUMM's variables in its data segment (the PSP plus 0x10 plus `DATA_PARAGRAPHS`, this
#: pressing): the room is variable 4, two bytes each from `VARS`.
DATA_PARAGRAPHS, VARS = 0x1886, 0x73E2
ROOM = VARS + 4 * 2
#: The values the room variable takes from the double click to the intro's first scene, room 10
#: (the first ones are what SCUMM writes there while it starts, before any room), then the title
#: card, room 96. SCUMM takes a key that skips a scene only once the scene has begun, which no stop
#: marks, so from room 10 an Escape goes in after the first of `SKIP_TICKS` SCUMM ticks and every
#: `SKIP_EVERY`th past it: each lands at the same tick of the game's clock, so the same scenes are
#: skipped.
INTRO_ROOMS = (0x8B50, 0x8B50, 0, 0, 10)
TITLE_ROOM = 96
SKIP_EVERY, SKIP_TICKS = 5, 24
#: The bound of each wait for a write of the room variable: the intro's longest scene ends well
#: inside it on any host, and the wait ends at the write.
INTRO_S = 300
#: The retraces the game takes to answer the pointer once a screen is up, counted from the
#: screen and so the same on any host.
SETTLE = {"op": "run_for", "frames": 10}


def disc(run: Run) -> Path:
    return Path(run.options["cwd"]).expanduser()


def disc_check(run: Run) -> str:
    """Why the game cannot be run: no `--cwd`, a relative one, a file missing, another disc's."""
    where = run.options.get("cwd")
    if not where:
        return ("pass --cwd with the directory holding the Enhanced CD's monkey.cue and its BINs; "
                "this repository carries none of the game")
    if not Path(where).expanduser().is_absolute():
        return f"the server takes absolute or ~-led paths only: --cwd {where}"
    for name, want in DISC.items():
        path = disc(run) / name
        if not path.is_file():
            return f"no {name} in {where}: --cwd names the directory holding the disc image"
        with path.open("rb") as f:
            got = hashlib.file_digest(f, "sha256").hexdigest()
        if got != want:
            return (f"{path} is not the one this demo was written for (sha256 {got}): the "
                    "script's addresses and the theme's sectors are those of the 1992 Enhanced "
                    "CD as this CUE sheet lays it out")
    return ""


def precheck(run: Run) -> str:
    return disc_check(run) or host.precheck(run)


def video(run: Run) -> Path:
    """Where the session records itself: the run's whole screen, the film's frames among them."""
    return run.dir / "video"


def boot(run: Run) -> dict[str, Any]:
    """The conf with the reader's CUE written in, the emulator started in the run's directory
    (where the conf's C: is), a fresh log, the saved states there too, and the session recording
    itself, so the film is one continuous stretch of the machine's own frames."""
    drive_c = run.dir / "c"
    shutil.rmtree(drive_c, ignore_errors=True)
    drive_c.mkdir()
    conf = run.dir / "monkey.conf"
    conf.write_text((HERE / "monkey.conf").read_text(encoding="utf-8")
                    .replace("@CD@", str(disc(run) / "monkey.cue")), encoding="utf-8")
    for stale in ("monkey-e9.log", "theme.wav", "theme-disc.wav", "screen.png"):
        (run.dir / stale).unlink(missing_ok=True)
    shutil.rmtree(run.dir / "monkey-states", ignore_errors=True)
    shutil.rmtree(video(run), ignore_errors=True)
    return {**window_args(run), "conf": conf, "cwd": run.dir, "session_seconds": 1800,
            "program": "D:\\MONKEY.COM",
            "logfile": run.dir / "monkey-e9.log", "state_dir": run.dir / "monkey-states",
            "capture_video": True, "captures_dir": video(run)}


def found(name: str) -> Any:
    """`screen_map_find` names screen `name`."""
    def check(reply: Reply, run: Run) -> str:
        expect(reply["matched"] is True and reply.get("screen") == name,
               f"screen_map_find answered {reply.get('screen', 'no screen')}, not {name}")
        return f"the map says: {name}"
    return check


def find(step: str, screen: str) -> Step:
    return Step(step, "screen_map_find", {}, found(screen))


def performed(what: str) -> Any:
    def check(reply: Reply, run: Run) -> str:
        expect(reply["failed_at"].get("available") is False,
               f"{reply['steps_completed']} steps, failed at {reply['failed_at']}")
        return what
    return check


def act(step: str, ops: list[dict[str, Any]], what: str) -> Step:
    return Step(step, "perform", {"steps": ops, "summaries": True}, performed(what),
                volatile=STOP_IN_LOOP, events=pointer_events)


def psp(run: Run) -> int:
    """`MONKEY.EXE`'s PSP: the launcher is a MONKEY too, with far less memory."""
    owners = [(m["size_bytes"], m["psp_seg"]) for m in run.replies["placed"]["mcbs"]
              if m.get("filename") == "MONKEY" and m.get("notes") != "free"]
    expect(bool(owners), "no memory block of MONKEY.EXE in the machine's map")
    return int(max(owners)[1], 16)


def tick(run: Run) -> str:
    """SCUMM's tick, at the code segment DOS loaded `MONKEY.EXE` at."""
    return f"{psp(run) + 0x10:04X}:{TICK_OFFSET:04X}"


def room(run: Run) -> str:
    """SCUMM's room variable."""
    return f"{psp(run) + 0x10 + DATA_PARAGRAPHS:04X}:{ROOM:04X}"


def intro(run: Run) -> dict[str, Any]:
    """A change watch on the room to the intro's first scene, then SCUMM's tick with an Escape
    after the first and every `SKIP_EVERY`th past it, and the room read at the end."""
    read = {"op": "read_memory", "ref": room(run), "length": 2}
    ticks: list[dict[str, Any]] = []
    for t in range(SKIP_TICKS):
        ticks.append({"op": "resume", "seconds": ARRIVE_S})
        if t % SKIP_EVERY == 0:
            ticks.append({"op": "send_keys", "keys": ["escape"]})
    return {"steps": [{"op": "watch_add", "ref": room(run), "mode": "change", "fmt": "u16"},
                      *[{"op": "resume", "seconds": INTRO_S}, read] * len(INTRO_ROOMS),
                      {"op": "declaration_clear", "kind": "watch", "all": True},
                      {"op": "breakpoint_at", "ref": tick(run)}, *ticks, read,
                      {"op": "declaration_clear", "kind": "breakpoint", "all": True}],
            "settle_seconds": INTRO_S, "summaries": True}


def roomed(reply: Reply, run: Run) -> str:
    rows = [r for r in replies(reply) if "hex" in r]
    got = tuple(int.from_bytes(bytes.fromhex(r["hex"]), "little") for r in rows)
    want = (*INTRO_ROOMS, TITLE_ROOM)
    expect(got == want, f"the room variable read {got}, not {want}")
    return (f"the room variable read {', '.join(map(str, got[:-1]))} up to the first scene; "
            f"Escapes at SCUMM's ticks skipped it to the title card, room {got[-1]}")


def at_tick(screen: str, seconds: float, run: Run) -> list[dict[str, Any]]:
    """Wait for `screen`, judged only at the frame after a SCUMM tick, the stop declared for the
    wait alone."""
    return [{"op": "breakpoint_at", "ref": tick(run)},
            {"op": "screen_wait", "screen": screen, "on_breakpoint": tick(run),
             "seconds": seconds},
            {"op": "declaration_clear", "kind": "breakpoint", "all": True}]


def placed(reply: Reply, run: Run) -> str:
    return f"SCUMM's tick at {tick(run)}"


def line(step: str, screen: str) -> Step:
    """A line of the lookout's, which the CD's audio paces: the game waits for the track while the
    line is up, and the track plays only while the machine runs, so a judgement at every SCUMM
    tick (a stop each) costs hundreds of stops a line; the screen is sampled instead."""
    def check(reply: Reply, run: Run) -> str:
        performed("")(reply, run)
        said: str = found(screen)(Reply(reply["ran"][-1]["reply"]), run)
        return said
    return Step(step, "perform",
                {"steps": [{"op": "screen_wait", "screen": screen, "every": JUDGED_EVERY,
                            "seconds": ARRIVE_S}, SETTLE, {"op": "screen_map_find"}],
                 "summaries": True}, check, volatile=STOP_IN_LOOP)


def go(step: str, ops: list[dict[str, Any]], screen: str) -> Step:
    """A gesture and the screen it brings, in one call: the machine runs until the map names
    `screen` at a SCUMM tick, however long this host takes to get there, and the last reply,
    `screen_map_find`'s, must name it."""
    def check(reply: Reply, run: Run) -> str:
        performed("")(reply, run)
        said: str = found(screen)(Reply(reply["ran"][-1]["reply"]), run)
        return said
    return Step(step, "perform",
                lambda run: {"steps": [*ops, *at_tick(screen, ARRIVE_S, run), SETTLE,
                                       {"op": "screen_map_find"}], "summaries": True},
                check, volatile=STOP_IN_LOOP, events=pointer_events)


def replies(reply: Reply) -> list[dict[str, Any]]:
    """Every step's whole reply, which a `perform` with `summaries` keeps in a file beside it."""
    performed("")(reply, Run(dir=Path()))
    if not isinstance(reply["replies_path"], str):
        raise Invalid(f"the call kept no replies to check: {reply['replies_path']}")
    rows = [json.loads(line)["reply"] for line in
            Path(reply["replies_path"]).read_text(encoding="utf-8").splitlines()]
    expect(len(rows) == reply["steps_completed"],
           f"{len(rows)} replies kept for {reply['steps_completed']} steps")
    return rows


def hover(target: str) -> list[dict[str, Any]]:
    """The pointer over a control."""
    return [{"op": "send_mouse", "target": target}]


def controls() -> dict[str, tuple[int, int]]:
    """Each control's centre on the screen, from the map this demo carries."""
    document = json.loads((HERE / "monkey-screen-map.json").read_text(encoding="utf-8"))
    found: dict[str, tuple[int, int]] = {}
    for screen in document["screens"]:
        for control in screen.get("controls", []):
            x, y, width, height = control["rect"]
            found.setdefault(control["name"], (x + width // 2, y + height // 2))
    return found


def _screen(reply: Mapping[str, Any]) -> tuple[int, int] | None:
    """Where a `send_mouse` reply found the pointer, in screen pixels, or None."""
    pointer = reply.get("pointer")
    screen = pointer.get("screen") if isinstance(pointer, Mapping) else None
    if not isinstance(screen, Mapping) or type(screen.get("x")) is not int:
        return None
    return int(screen["x"]), int(screen["y"])


def _moves(step: Mapping[str, Any], reply: Mapping[str, Any],
           row: Mapping[str, Any] | None = None) -> list[timeline.Event]:
    """Where one `send_mouse` started and left the pointer, at the frames it ran for.

    The frames are the row's on a `perform`, whose rows keep only a summary of the reply; a
    named `target` is placed by the map the call aimed with.
    """
    row = row or {}
    before = row.get("frame_before", reply.get("frame_before"))
    after = row.get("frame_after", reply.get("frame_after"))
    if type(after) is not int:
        after = reply.get("frame")  # a lone `send_mouse` counts one frame, named `frame`
    target = step.get("target")
    aimed = controls().get(target) if isinstance(target, str) else None
    start = (int(step["x"]), int(step["y"])) if type(step.get("x")) is int else None
    end = _screen(reply) or aimed or start
    if step.get("action") == "drag":
        moves = [timeline.pointer(*start, before)] if start and type(before) is int else []
        if type(step.get("to_x")) is int:
            end = _screen(reply) or (int(step["to_x"]), int(step["to_y"]))
        if end is not None and type(after) is int:
            moves.append(timeline.pointer(*end, after))
        return moves
    return [timeline.pointer(*end, after)] if end is not None and type(after) is int else []


def pointer_events(args: Mapping[str, Any], reply: Reply) -> list[timeline.Event]:
    """Where the call's mouse sent the pointer: each `send_mouse` of a `perform` at its own
    frames, or the call's own, with a drag's two ends."""
    rows = reply.get("ran")
    if not isinstance(rows, list):
        return _moves(args, reply)
    steps = args.get("steps") if isinstance(args.get("steps"), list) else []
    moves: list[timeline.Event] = []
    for n, row in enumerate(rows):
        if not isinstance(row, Mapping) or row.get("op") != "send_mouse":
            continue
        step = steps[n % len(steps)] if steps else {}
        inner = row.get("reply")
        moves += _moves(step if isinstance(step, Mapping) else {},
                        inner if isinstance(inner, Mapping) else {}, row)
    return moves


def cut_places(demo: Demo, run: Run) -> list[tuple[motion.Cut, int]]:
    """The loop's cuts with the emulator frame each shows at its frame 0.

    The session's video is counted back from the last frame a reply counted, the way the
    framework cuts its moments; a cut is refused when it comes from another recording.
    """
    files = sorted(video(run).glob("*.avi"))
    held = [motion.facts(file)[0] for file in files]
    latest = None
    for reply in run.replies.values():
        after = core.counted(reply)[1]
        latest = after if after is not None else latest
    if not files or latest is None:
        raise Invalid("the run wrote no video or counted no frame: the loop has no place to "
                      "draw the pointer at")
    begins, at = {}, 0
    for file, frames in zip(files, held, strict=True):
        begins[file] = at
        at += frames
    shift = latest - at + 1
    found = []
    for n, cut in enumerate(core.cuts(demo, run)):
        if cut.source not in begins:
            raise Invalid(f"moment {n + 1}, {demo.moments[n].until!r}, is cut from "
                          f"{cut.source}, which the session did not record")
        found.append((cut, begins[cut.source] + shift))
    return found


def cut_starts(demo: Demo, run: Run) -> list[int]:
    """The emulator frame each of the loop's cuts shows at its frame 0."""
    return [start for _, start in cut_places(demo, run)]


def decorator(demo: Demo, run: Run, document: Mapping[str, Any]) -> motion.Decorator:
    """Draw the pointer where the run's own mouse moves left it, travelling between them."""
    from scry_core import decorate

    cuts = cut_places(demo, run)
    starts = [start for _, start in cuts]
    pointer_frames = sorted(event["frame"] for call in document["calls"]
                            for event in call["events"]
                            if event["kind"] == "pointer" and event["frame"] is not None)
    for n, (cut, start) in enumerate(cuts):
        if not pointer_frames or pointer_frames[0] > start + cut.first:
            raise Invalid(f"moment {n + 1}, {demo.moments[n].until!r}, has no pointer move "
                          "at or before its first frame, and the loop draws none that the "
                          "run did not make")
    return decorate.for_loop(document, starts, decorate.Style(layers=("pointer",)))


def eased_path(start: tuple[int, int], end: tuple[int, int],
               moves: int = CROSS_MOVES) -> list[tuple[int, int]]:
    """The points a hand's travel passes, from `start` to `end`: smoothstep spacing, so the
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


def travel(run: Run) -> dict[str, Any]:
    """A `perform` that walks the game's own pointer from where the film parks it to just short
    of the comeback: one move at a time, so the arrow is seen travelling, not teleported."""
    centre = controls()["whats_wrong_with_my_name"]
    return {"steps": [{"op": "send_mouse", "x": x, "y": y}
                      for x, y in eased_path(PARK, (centre[0], centre[1] - APPROACH_PX))],
            "settle_seconds": 30}


def travelled(reply: Reply, run: Run) -> str:
    """Every move of the travel ran and the game took it."""
    ran = list(reply.get("ran") or [])
    total = reply.get("steps_completed")
    expect(isinstance(total, int) and total == len(ran),
           f"{total} of {len(ran)} moves have a reply: the list stopped at "
           f"{reply.get('failed_at')}")
    expect(bool(ran) and all((row.get("reply") or {}).get("status") == "ok" for row in ran),
           f"a move was refused: {ran[-1].get('reply') if ran else 'no move ran'}")
    return f"the pointer travelled to the comeback in {len(ran)} moves"


def clicked(run: Run) -> dict[str, Any]:
    """The click on the comeback's centre, by the coordinates the map gives it: the film opens
    on the menu the state restored, so no map lookup has to match it first."""
    x, y = controls()["whats_wrong_with_my_name"]
    return {"x": x, "y": y, "button": "left"}


def clicked_at(what: str) -> Any:
    """A click at a control's own coordinates: the game's pointer is on it."""
    def check(reply: Reply, run: Run) -> str:
        expect(reply.get("arrived") is True, f"the pointer ended at {reply.get('pointer')}")
        return what
    return check


def click(target: str, action: str = "click") -> dict[str, Any]:
    return {"op": "send_mouse", "target": target, "button": "left", "action": action}


def arrived(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "TARGET", f"verdict {reply['verdict']}")
    return f"the machine run until the map names {reply['screen']}"


# ---------------------------------------------------------------- the lookout's script

def needle_at(run: Run) -> int:
    """H, the linear address of the sentence `find` located."""
    seg, off = (int(v, 16) for v in run.replies["needle"]["hits"][0].split(":"))
    return seg * 16 + off


def ref(linear: int) -> str:
    return f"{linear >> 4:04X}:{linear & 15:04X}"


def spans(start: int, end: int) -> list[tuple[int, int]]:
    """[start, end) in reads or writes of at most 128 bytes, the tools' own limit."""
    return [(a, min(a + 128, end)) for a in range(start, end, 128)]


def needle_found(reply: Reply, run: Run) -> str:
    expect(reply["hits_total"] == 1, f"{reply['hits_total']} copies of the line, not one")
    return f"the lookout's line, once, at {reply['hits'][0]}"


def originals(run: Run) -> dict[str, Any]:
    h = needle_at(run)
    holes = [*lookout.HOLES, lookout.TAIL]
    return {"steps": [{"op": "read_memory", "ref": ref(h + a), "length": b - a}
                      for start, end, _ in holes for a, b in spans(start, end)],
            "summaries": True}


def originals_held(reply: Reply, run: Run) -> str:
    data = b"".join(bytes.fromhex(r["hex"]) for r in replies(reply))
    at = 0
    for start, end, want in [*lookout.HOLES, lookout.TAIL]:
        got = hashlib.sha256(data[at:at + end - start]).hexdigest()
        expect(got == want, f"the game's bytes at H{start:+#x} hash {got}, not the disc's")
        at += end - start
    return f"{at} bytes around the line are the disc's own script, hole by hole"


def writes(run: Run) -> list[dict[str, Any]]:
    """The new conversation as `write`s: the first holds the lookout's new line."""
    h = needle_at(run)
    ops = []
    for start, data in lookout.layout():
        for a, b in spans(0, len(data)):
            ops.append({"ref": ref(h + start + a), "data_hex": data[a:b].hex()})
    return ops


def new_line(reply: Reply, run: Run) -> str:
    expect(reply["verified"] is True, f"read back {reply['readback']}")
    return "the lookout's new line written over his script, read back"


def rewrite(run: Run) -> dict[str, Any]:
    return {"steps": [{"op": "write", **op} for op in writes(run)[1:]], "summaries": True}


def rewritten(reply: Reply, run: Run) -> str:
    expect(all(r["verified"] for r in replies(reply)), "a write did not read back")
    total = sum(len(data) for _, data in lookout.layout())
    return (f"with the new line, {len(lookout.TALK)} speeches, {total} bytes of bytecode over "
            f"{len(lookout.layout())} holes, each read back")


# ---------------------------------------------------------------- the drive's requests

def request_ref(stop: str) -> Any:
    """The MSCDEX device request ES:BX points at, at the stop of step `stop`."""
    def args(run: Run) -> dict[str, Any]:
        regs = run.replies[stop]["regs"]
        return {"ref": f"{int(regs['ES'], 16):04X}:{int(regs['EBX'], 16) & 0xFFFF:04X}",
                "length": 22}
    return args


def at_mscdex(reply: Reply, run: Run) -> str:
    expect(reply["instruction"]["text"] == "int 0x2f" and reply["regs"]["EAX"].endswith("1510"),
           f"stopped at {reply['instruction']['text']} with AX {reply['regs']['EAX']}")
    return "stopped on INT 2Fh AX=1510h, a request to the CD driver"


def track_start(run: Run) -> int:
    """The theme's first sector on the disc: every BIN before it, plus the lead-in."""
    names = sorted(p.name for p in disc(run).glob("monkey*.bin"))
    before = names[:names.index(THEME)]
    return LEAD_IN + sum((disc(run) / n).stat().st_size // RAW_SECTOR for n in before)


def red_book(sector: int) -> bytes:
    """A sector as Red Book addresses it in a request: frame, second, minute, 0."""
    return bytes([sector % 75, sector // 75 % 60, sector // 4500, 0])


def stop_request(reply: Reply, run: Run) -> str:
    command = bytes.fromhex(reply["hex"])[2]
    expect(command == 0x85, f"the request's command is {command:#04x}, not STOP AUDIO")
    return "STOP AUDIO (85h), let through"


def play_request(reply: Reply, run: Run) -> str:
    raw = bytes.fromhex(reply["hex"])
    expect(raw[2] == 0x84 and raw[13] == 1, f"command {raw[2]:#04x} in addressing mode "
           f"{raw[13]}, not PLAY AUDIO (84h) by Red Book address (mode 1)")
    start = track_start(run)
    expect(raw[14:18] == red_book(start), f"it starts at {raw[14:18].hex()}, not the theme's "
           f"first sector {red_book(start).hex()}")
    count = int.from_bytes(raw[18:22], "little")
    return (f"PLAY AUDIO (84h) from {start // 4500:02}:{start // 75 % 60:02}:{start % 75:02}, "
            f"the theme's first sector, for {count} sectors")


def logo_write(run: Run, stopped: str = "third", read: str = "request 3") -> dict[str, Any]:
    """The request the stop `stopped` waits at, read at step `read`, moved to the logo's bar
    with its count shortened by as much."""
    raw = bytes.fromhex(run.replies[read]["hex"])
    count = int.from_bytes(raw[18:22], "little") - LOGO
    req = request_ref(stopped)(run)["ref"]
    seg, off = (int(v, 16) for v in req.split(":"))
    return {"ref": f"{seg:04X}:{off + 14:04X}",
            "data_hex": (red_book(track_start(run) + LOGO) + count.to_bytes(4, "little")).hex()}


def to_the_logo(run: Run) -> dict[str, Any]:
    return logo_write(run)


def film_to_the_logo(run: Run) -> dict[str, Any]:
    """The same move, made at the request the film's own click brings."""
    return logo_write(run, "film third", "film request 3")


def moved(reply: Reply, run: Run) -> str:
    expect(reply["verified"] is True, f"read back {reply['readback']}")
    s = track_start(run) + LOGO
    return f"the drive will start at {s // 4500:02}:{s // 75 % 60:02}:{s % 75:02}, the logo's bar"


def reference(run: Run) -> dict[str, Any]:
    """The same span of the reader's own track 18, as a WAV, beside the recording."""
    samples = run.replies["theme"]["samples"]
    dest = run.dir / "theme-disc.wav"
    with (disc(run) / THEME).open("rb") as f:
        f.seek(LOGO * RAW_SECTOR)
        pcm = bytes(4 * MIXER_LAG) + f.read((samples - MIXER_LAG) * 4)
    with wave.open(str(dest), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(pcm)
    return {"method": "diff", "a": run.replies["theme"]["path"], "b": dest, "align": False}


def recorded(reply: Reply, run: Run) -> str:
    expect(reply["sample_rate_hz"] == 44100 and reply["sample_max"] > 0,
           f"{reply['sample_rate_hz']} Hz, peak {reply['sample_max']}")
    return f"{reply['emulated_s']:.1f} s of the mixer at {reply['sample_rate_hz']} Hz"


def same_track(reply: Reply, run: Run) -> str:
    """The recording is the disc's own samples through DOSBox-X's mixer, which touches them on
    the way: past MIN_SNR_DB, sample for sample. Another bar of the track, or the drive's volume
    applied twice, lands far below it."""
    if reply["exact"] is True:
        return "the reader's own track 18 from the logo's bar, identical sample for sample"
    expect(reply["snr_db"] >= MIN_SNR_DB,
           f"the recording is not the disc's track from the logo's bar (SNR {reply['snr_db']} "
           f"dB, envelope {reply['envelope_correlation']}); if your DOSBox-X scales the drive's "
           "volume by its 0-255 value, it plays the track four times as loud, clipped")
    return (f"the reader's own track 18 from the logo's bar, compared sample against sample with "
            f"no realigning, SNR {reply['snr_db']} dB")


#: What a mouse call reports that follows where the game's pointer was and how many retraces
#: the game took to read the move.
MOUSE_TIMING = {**STOP_IN_LOOP, **{key: "it follows where the game's pointer was and how many "
                                        "retraces the game took to read the move"
                                   for key in ("polls", "pointer", "asked", "screen", "mouse",
                                               "corrections", "range_widened", "driver_arrived")}}
#: The debugger's own line when the mixer capture closes: it names the file it wrote.
CAPTURED = r"CAPTURE WAV off path=(?P<path>\S+)"


def film_sound(run: Run) -> Path:
    """The WAV the mixer wrote across the film, read off the debugger's own answer."""
    found = re.search(CAPTURED, str(run.replies["sound off"].get("output", "")))
    return Path(found["path"]) if found is not None else Path()


def sound_frames(run: Run) -> int:
    """The frames the film's sound spans: from the mark before the pointer moves to the last
    line, where the mixer is told to close its file."""
    return int(run.replies["film last"]["frame"]) - int(run.replies["film mark"]["frame"])


#: The retraces from the CD's PLAY request to the still: the written line typed in full and the
#: scene settled.
STILL_FRAMES = 120
#: The retraces each of the film's dialogue cuts shows: the line, the answer, and the music.
MOMENT_FRAMES = 240
#: The retraces between the click and the game's first request to the CD driver: the click's
#: scene turning into the lookout's, cut in two so no moment runs past the loop's limit.
TURN_FRAMES = 130
#: The retraces the walk out of the room is run for: the game reaches the island's map well
#: inside it, and its fade is too short to be judged at a tick.
WALK_FRAMES = 600
#: What a run of those retraces reports that follows where its stop landed.
STILL_TIMING = {"summary": "it names where the retrace stop landed, which drifts with the "
                           "host's cycles", **STOP_PLACE}


def at_still(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED", f"the run ended {reply['verdict']!r}")
    expect(reply["polls"] == STILL_FRAMES, f"the run took {reply['polls']} retraces, not "
           f"{STILL_FRAMES}")
    return f"{STILL_FRAMES} retraces from the request, the written line up"


def captured(reply: Reply, run: Run) -> str:
    """The WAV the debugger closed: finished, audible, and the film's own length."""
    found = re.search(CAPTURED, str(reply.get("output", "")))
    if found is None:
        raise Invalid(f"the debugger named no WAV: {reply.get('output')!r}")
    path = Path(found["path"])
    expect(path.is_file(), f"the WAV is not there: {path}")
    head = wav.header(path)
    if head is None:
        raise Invalid(f"{path} is not a finished WAV")
    expect(head.samples > 0, f"{path} holds no sample")
    lo, hi = wav.levels(path)
    expect(hi > 0 or lo < 0, f"the film's sound is silent: levels {lo}..{hi}")
    span = head.samples / head.sample_rate
    want = sound_frames(run) / HZ
    expect(abs(span - want) <= 0.5,
           f"the WAV spans {span:.3f} s where the film's frames are {want:.3f} s")
    return (f"the film's sound: {head.samples} samples, {span:.2f} s at {head.sample_rate} Hz, "
            f"peaks {lo}..{hi}")


def playing_saved(reply: Reply, run: Run) -> str:
    expect(Path(reply["path"]).is_file(), f"no state file at {reply['path']}")
    return "the machine saved where the CD's request waits, SCRY's sector written in"


def menu_saved(reply: Reply, run: Run) -> str:
    expect(Path(reply["path"]).is_file(), f"no state file at {reply['path']}")
    return "the response menu saved, the new script in memory"


def menu_loaded(reply: Reply, run: Run) -> str:
    expect(Path(reply["path"]).is_file(), f"no state file at {reply['path']}")
    expect(reply.get("name") == "menu", f"the state loaded is {reply.get('name')!r}")
    return "the machine back at the response menu, the new script in memory"


def playing_loaded(reply: Reply, run: Run) -> str:
    expect(Path(reply["path"]).is_file(), f"no state file at {reply['path']}")
    expect(reply.get("name") == "playing", f"the state loaded is {reply.get('name')!r}")
    return "the machine back at the PLAY AUDIO request it was saved at"


def theme_ran(reply: Reply, run: Run) -> str:
    expect(reply["verdict"] == "ELAPSED", f"the run ended {reply['verdict']!r}")
    expect(reply["polls"] == THEME_FRAMES, f"the run took {reply['polls']} retraces, not "
           f"{THEME_FRAMES}")
    return f"{THEME_FRAMES} retraces from the request, the conversation under way"


STEPS = [
    Step("start", "start", boot, started, options=frozenset({"binary", "display"}),
         volatile={"summary": "it carries how long the debugger took to answer",
                   "kept": "it names the run's directory when the run lies in no project with a "
                           "`.scry/`"}),
    Step("map", "screen_map_write", {"method": "load", "path": HERE / "monkey-screen-map.json"},
         lambda reply, run: f"{reply['screens']} screens, {reply['controls']} controls"),
    Step("menu", "screen_wait", {"screen": "language", "every": JUDGED_EVERY,
                                 "seconds": ARRIVE_S}, arrived,
         volatile={key: "a sampled stop lands where the launcher's loop is, which drifts with the "
                        "host's cycles" for key in ("pc", "regs", "instruction", "cause")}),
    find("languages", "language"),
    Step("placed", "machine_map", {}, placed,
         volatile={"eflags": "the flags at the sampled stop before it, which drift with the "
                             "host's cycles"}),
    act("english", [click("english", "double")], "a double click on English"),
    Step("intro", "perform", intro, roomed, volatile=STOP_IN_LOOP,
         title="Follow the intro by the game's own variable",
         ask="Skip the intro, stopping at each room the game enters, until its title card.",
         shown=("steps_completed", "steps_total", "failed_at"),
         reads=("A change watch on the game's room number stops it at each room the intro "
                "enters. The Escapes that skip it go in at the game's own ticks, so the run "
                "arrives at any speed.")),
    Step("title", "perform", lambda run: {"steps": at_tick("part one", ARRIVE_S, run),
                                          "summaries": True},
         performed("the title card, judged at SCUMM's tick"), volatile=STOP_IN_LOOP),
    Step("pointer", "screen_map_write", {"method": "pointer", "pointer": GAME_POINTER},
         lambda reply, run: "the game's own pointer declared: each move is steered onto it"),
    go("dock", [], "dock"),
    go("hover poster", hover("poster"), "dock: walk to poster"),
    go("to the poster", [click("poster")], "by the poster"),
    go("look at", [click("look_at"), *hover("poster")], "by the poster: look at poster"),
    go("read", [click("poster")], "poster: re-elect governor marley"),
    go("read on", [], "poster: only one candidate"),
    go("done reading", [], "by the poster: walk to poster"),
    go("way back", [click("way_back")], "dock: walk to cliffside"),
    go("climb", [click("cliffside"), SKY], "cliff"),
    go("talk to", [click("talk_to"), *hover("lookout")], "cliff: talk to lookout"),
    go("greet", [click("lookout")], "greeting choices"),
    go("hover novel", hover("characters_in_a_novel"), "greeting: characters in a novel"),
    go("ask", [click("characters_in_a_novel"), AWAY], "name choices"),
    go("hover name", hover("im_guybrush_threepwood"), "name: im guybrush threepwood"),
    go("tell", [click("im_guybrush_threepwood"), AWAY], "name choices again"),
    go("hover heck", hover("whats_wrong_with_my_name"), "name: whats wrong with my name"),
    Step("save", "state_write", {"method": "save", "name": "comeback"},
         lambda reply, run: "the machine saved with the comeback under the pointer",
         volatile={"summary": "it carries the state's size and time",
                   "bytes": "the state is compressed, and its size follows what the guest holds"}),
    go("before", [click("whats_wrong_with_my_name")], "lookout: sell shoes"),
    go("said", [], "name choices left"),
    Step("restore", "state_write", {"method": "load", "name": "comeback"},
         lambda reply, run: "the machine back to before the click"),
    Step("heck again?", "screen_map_find", {}, found("name: whats wrong with my name"),
         volatile=STOP_PLACE),
    Step("needle", "find", {"data_hex": lookout.NEEDLE.hex(), "ref": "0000:0000",
                            "length": 0xA0000}, needle_found),
    Step("script", "perform", originals, originals_held,
         volatile={"ran": "the game's own bytes, which this repository does not carry: the "
                          "step's line gives their sha256 verdict"}),
    Step("line written", "write", lambda run: writes(run)[0], new_line),
    Step("rewrite", "perform", rewrite, rewritten,
         title="Write a new conversation into the game",
         ask="Write the new lines over the lookout's script, and read each write back.",
         shown=("summary", "steps_completed"),
         reads=("The game's script is data in memory. This call writes new bytecode over three "
                "stretches the game no longer needs, and reads each `write` back.")),
    Step("choices", "state_write", {"method": "save", "name": "menu"}, menu_saved,
         volatile={"summary": "it carries the state's size and time",
                   "bytes": "the state is compressed, and its size follows what the guest holds"}),
    Step("arm", "breakpoint_interrupt", {"number": "0x2F", "ah": "0x15"},
         lambda reply, run: "a stop on every request to the CD driver"),
    act("pick", [click("whats_wrong_with_my_name")], "the same comeback, picked again"),
    Step("first", "resume", {"seconds": 30}, at_mscdex),
    Step("request 1", "read_memory", request_ref("first"), stop_request),
    act("pass 1", [{"op": "step", "mode": "over"}], "the request answered"),
    Step("second", "resume", {"seconds": 30}, at_mscdex),
    Step("request 2", "read_memory", request_ref("second"), stop_request),
    act("pass 2", [{"op": "step", "mode": "over"}], "the request answered"),
    Step("third", "resume", {"seconds": 30}, at_mscdex),
    Step("request 3", "read_memory", request_ref("third"), play_request,
         title="Read what the game asks the CD drive",
         ask="The game stopped on a request to the CD driver. Read the request block.",
         shown=("summary", "length"),
         reads=("`breakpoint_interrupt` stops the game on every call to the CD driver. This "
                "block is its PLAY AUDIO request, with the sector the theme starts at.")),
    Step("to the logo", "write", to_the_logo, moved),
    Step("disarm", "declaration_clear", {"kind": "breakpoint", "all": True},
         lambda reply, run: "the stop on the CD driver cleared"),
    Step("playing", "state_write", {"method": "save", "name": "playing"}, playing_saved,
         volatile={"summary": "it carries the state's size and time",
                   "bytes": "the state is compressed, and its size follows what the guest holds"}),
    Step("theme", "audio_record", lambda run: {"frames": THEME_FRAMES,
                                               "dest": run.dir / "theme.wav"}, recorded,
         volatile=STOP_PLACE),
    Step("the disc", "audio_compare", reference, same_track,
         title="Check the music against the disc",
         ask="Compare the theme you recorded with the same track read from the disc image.",
         shown=("summary", "exact"),
         reads=("The reply says whether the two recordings are equal (`exact`) and, if not, how "
                "far apart (`class`). What the demo says about the music is a measurement.")),
    # The film: one continuous stretch of the machine's own frames, from the pointer travelling
    # down the lookout's choices to the written line and Guybrush's answer, its sound the
    # mixer's own over the same frames.
    Step("film menu", "state_write", {"method": "load", "name": "menu"}, menu_loaded,
         volatile={"summary": "it carries the state's size and time",
                   "bytes": "the state is compressed, and its size follows what the guest holds"}),
    Step("film arm", "breakpoint_interrupt", {"number": "0x2F", "ah": "0x15"},
         lambda reply, run: "a stop on every request to the CD driver, once more"),
    Step("film park", "send_mouse", {"x": PARK[0], "y": PARK[1]},
         lambda reply, run: "the pointer above the lookout's choices", volatile=MOUSE_TIMING,
         events=pointer_events),
    Step("sound on", "debug", {"command": "CAPTURE WAV ON"},
         lambda reply, run: "the mixer writes the film's sound from here",
         volatile={"output": "the debugger's own line, which names no file until it closes"}),
    Step("film mark", "run_for", {"frames": 1, "seconds": 30},
         lambda reply, run: "the film's first frame", volatile=STILL_TIMING),
    Step("film travel", "perform", travel, travelled, volatile=MOUSE_TIMING,
         events=pointer_events),
    Step("film click", "send_mouse", clicked, clicked_at("the comeback"),
         volatile=MOUSE_TIMING, events=pointer_events),
    Step("film into", "run_for", {"frames": TURN_FRAMES, "seconds": 30},
         lambda reply, run: "the click turning into the scene", volatile=STILL_TIMING),
    Step("film first", "resume", {"seconds": 30}, at_mscdex),
    Step("film request 1", "read_memory", request_ref("film first"), stop_request),
    act("film pass 1", [{"op": "step", "mode": "over"}], "the request answered"),
    Step("film second", "resume", {"seconds": 30}, at_mscdex),
    Step("film request 2", "read_memory", request_ref("film second"), stop_request),
    act("film pass 2", [{"op": "step", "mode": "over"}], "the request answered"),
    Step("film third", "resume", {"seconds": 30}, at_mscdex),
    Step("film request 3", "read_memory", request_ref("film third"), play_request),
    Step("film to the logo", "write", film_to_the_logo, moved),
    act("film pass 3", [{"op": "step", "mode": "over"}], "the request answered"),
    Step("film disarm", "declaration_clear", {"kind": "breakpoint", "all": True},
         lambda reply, run: "the stop on the CD driver cleared"),
    Step("film still", "run_for", {"frames": STILL_FRAMES, "seconds": 60}, at_still,
         volatile=STILL_TIMING),
    Step("screen", "screen_view", lambda run: {"dest": run.dir / "screen.png", "scale": 2},
         host.pictured),
    Step("film say", "run_for", {"frames": MOMENT_FRAMES, "seconds": 60},
         lambda reply, run: "the lookout's written line, said in full", volatile=STILL_TIMING),
    Step("film reply", "run_for", {"frames": MOMENT_FRAMES, "seconds": 60},
         lambda reply, run: "Guybrush's answer", volatile=STILL_TIMING),
    Step("film last", "run_for", {"frames": MOMENT_FRAMES, "seconds": 60},
         lambda reply, run: "the lookout's answer over the theme", volatile=STILL_TIMING),
    Step("sound off", "debug", {"command": "CAPTURE WAV OFF"}, captured,
         volatile={"output": "the debugger's own line, which names the file it closed"}),
    Step("film end", "run_for", {"frames": 1, "seconds": 30},
         lambda reply, run: "the film's last frame", volatile=STILL_TIMING),
    # The written conversation's lines, checked from the PLAY request the film was cut off at:
    # the same 560 retraces the theme was recorded over bring the game to its first answers.
    Step("checks load", "state_write", {"method": "load", "name": "playing"}, playing_loaded,
         volatile={"summary": "it carries the state's size and time",
                   "bytes": "the state is compressed, and its size follows what the guest holds"}),
    Step("checks run", "run_for", {"frames": THEME_FRAMES, "seconds": 60}, theme_ran,
         volatile=STILL_TIMING),
    find("music?", "guybrush: a debugger that plays music"),
    line("talk 1", "lookout: the orange tycoon"),
    line("talk 2", "lookout: those files"),
    line("talk 3", "lookout: still not a wave"),
    line("talk 4", "lookout: humor first"),
    go("goodbye", [SKY], "cliff"),
    # The conversation's last line fades out after the screen reads as the cliff, and a click
    # that lands while it does dismisses the line instead of walking: let it settle first. The
    # way out takes the game to the island's map, whose fade is too short to judge at a tick,
    # so the walk is run out rather than matched.
    Step("walk off", "perform",
         {"steps": [{"op": "run_for", "frames": 200, "seconds": 60},
                    click("way_out"),
                    {"op": "run_for", "frames": WALK_FRAMES, "seconds": 120}],
          "summaries": True},
         performed("the way out taken, the island's map shown"), volatile=STOP_IN_LOOP,
         events=pointer_events),
    Step("close", "close", {}, lambda reply, run: f"closed: {reply['ended_by']}"),
]

DEMO = Demo(
    name="monkey", root=ROOT, server=[sys.executable, "-m", "scry_dosbox_x.server"],
    readme=HERE / "README.md", steps=STEPS, capture=lambda run: run.dir / "screen.png",
    moments=(Moment("film mark", "film click",
                    "SCRY walks the pointer down the lookout's choices and picks the comeback."),
             Moment("film click", "film into",
                    "The click picks the comeback, and the game starts the scene."),
             Moment("film into", "film still",
                    "The CD theme comes in, and the lookout begins the line SCRY wrote."),
             Moment("film still", "film say",
                    "The lookout says the line SCRY wrote, then what the debugger does."),
             Moment("film say", "film reply",
                    "He says it reads minds, plays the tunes, and even his own mind.")),
    alt="Monkey Island's lookout saying the line SCRY wrote, over the game's own CD theme",
    video=video,
    decorator=decorator,
    sound_path=film_sound,
    lead=Lead(front=ROOT / "README.md", step="line written",
              ask='Make the lookout say "Nothing, if you\'re a Scry debugger."',
              caption="The Secret of Monkey Island: SCRY writes a line into the lookout's "
                      "script, and the game says it over the CD theme.",
              answer=("bytes_written", "verified")),
    offers=frozenset({"cwd", "display"}), reads=frozenset({"cwd"}), precheck=precheck,
    host_args={"display": DISPLAY,
               "binary": "the host's own DOSBox-X"},
    volatile={**VOLATILE, "saved_at": "the wall-clock time a state was saved at",
              **{key: WAIT_LOOP for key in ("stop_seq", "stops", "polls",
                                            "output_bytes_dropped")},
              **{key: "the emulator's own count, a few cycles apart from run to run: the "
                      "host's events reach the guest when the host delivers them"
                 for key in ("cycles", "emulated_s", "emulated_before_s", "emulated_after_s")},
              **{key: "the retrace a wait saw its screen at, which follows the host"
                 for key in ("frame", "frame_before", "frame_after", "identified_at_stop",
                             "retrace_pending")},
              "conf_digest": "the conf names the reader's own directories",
              "window": "the host's display and the window it fits",
              "session": "it counts the debugger's output dropped while the game ran, when any "
                         "was, which follows the host's clock"})


if __name__ == "__main__":
    isolated_store("monkey")
    sys.exit(core.main(DEMO))
