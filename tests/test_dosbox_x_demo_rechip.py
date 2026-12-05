"""The ReChip! demo's DOSBox-X binding, without an emulator: the checkout it needs, the mouse's
walk through the program's file dialog, the call it makes, and what its log and pointer checks
accept."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from scry_core.demo import Reply, Run, StepFailed

from demos.host import NORMAL_CORE
from demos.rechip import demo


def _checkout(folder: Path, *, built: bool = True, english: bool = True) -> Path:
    for p in (demo.PROFILE, *(demo.BUILT if built else ()), demo.SETTINGS):
        (folder / p).parent.mkdir(parents=True, exist_ok=True)
        (folder / p).write_text("{}")
    if english:
        (folder / demo.SETTINGS).write_bytes(b"sf2=DATA\\GENERAL.SF2\r\nlang=en\r\n")
    return folder


@pytest.fixture(autouse=True)
def placed(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(demo, "precheck", lambda run: "")


def test_the_demo_needs_a_built_checkout(tmp_path: Path) -> None:
    assert demo.checked(Run(dir=tmp_path)).startswith("pass --cwd")
    unbuilt = _checkout(tmp_path / "unbuilt", built=False)
    assert demo.checked(Run(dir=tmp_path, options={"cwd": str(unbuilt)})).startswith(
        "no build/RECHIPD.EXE or build/mcp.conf or build/RECHIPD.SYM")
    built = _checkout(tmp_path / "built")
    assert demo.checked(Run(dir=tmp_path, options={"cwd": str(built)})) == ""


def test_the_interface_must_be_english(tmp_path: Path) -> None:
    folder = _checkout(tmp_path / "copy", english=False)
    assert "does not say `lang=en`" in demo.checked(
        Run(dir=tmp_path, options={"cwd": str(folder)}))
    (folder / demo.SETTINGS).unlink()
    assert "no build/RECHIP.CFG" in demo.checked(Run(dir=tmp_path, options={"cwd": str(folder)}))


def test_the_call_adds_only_the_run_s_own_to_the_recipe(tmp_path: Path) -> None:
    built = _checkout(tmp_path / "built")
    assert demo.boot(Run(dir=tmp_path, options={"cwd": str(built)})) == {
        "profile": str(built / demo.PROFILE), "program": demo.PROGRAM,
        "shared": True, "background": True, "display": 0,
        "symbols": str(built / demo.SYMBOLS), "flags": NORMAL_CORE,
        "capture_video": True, "captures_dir": tmp_path / "video"}


def test_the_program_starts_with_no_song_so_only_the_dialog_opens_one() -> None:
    assert demo.PROGRAM == "RECHIPD.EXE -a"
    assert demo.SONG not in demo.PROGRAM and demo.WARMUP not in demo.PROGRAM


def test_the_dialog_s_rows_are_ordered_as_the_program_orders_them(tmp_path: Path) -> None:
    library = tmp_path / "build" / "MIDI"
    library.mkdir(parents=True)
    (library / "MIDI").mkdir()
    (tmp_path / "build" / "PT3").mkdir()
    for name in ("AXELF.MID", "POPCORN.MID", "notes.txt"):
        (library / name).write_text("")
    assert demo.rows(library) == ["..", "MIDI", "AXELF.MID", "POPCORN.MID"]
    assert demo.row_of(library, "POPCORN.MID") == 3


def test_the_walk_climbs_out_of_the_drive_and_back_into_c(tmp_path: Path) -> None:
    def ys(start: str) -> list[int]:
        return [int(step["y"]) for step in demo.route(start) if step["op"] == "send_mouse"]

    assert ys("C:\\MIDI\\") == [demo.row_y(0)]
    assert ys("C:\\") == []
    assert ys("") == [demo.row_y(0)]
    assert ys("F:\\midi\\MIDI\\") == [demo.row_y(0)] * 4
    assert ys("D:\\MIDI\\") == [demo.row_y(0)] * 3


def test_a_walk_with_nothing_to_climb_still_is_one_call() -> None:
    assert demo.route("C:\\") == [{"op": "run_for", "frames": 2, "seconds": 10}]


def test_a_resume_must_leave_the_guest_running(tmp_path: Path) -> None:
    assert demo.released("on")(Reply({"session": {"running": True}}), Run(dir=tmp_path)) == "on"
    with pytest.raises(StepFailed, match="did not run"):
        demo.released("on")(Reply({"session": {"running": False}}), Run(dir=tmp_path))


def test_the_host_s_own_refusal_comes_first(tmp_path: Path,
                                             monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(demo, "precheck", lambda run: "no dosbox-x here")
    assert demo.checked(Run(dir=tmp_path, options={"cwd": str(tmp_path)})) == "no dosbox-x here"


@pytest.mark.parametrize(("line", "pattern"), [
    ("[+  11.589] MIDI  . open file=C:\\MIDI\\POPCORN.MID nmel=2077 ndr=1235 total=7695",
     demo.OPENED),
    ("[+  11.589] MIDI  . open file=C:\\MIDI\\AXELF.MID nmel=590 ndr=2167 total=14399",
     demo.WARMED),
    ("[+   8.188] PERF  . audio play=1 rate=44100", demo.SOUNDING),
    ("[+  10.599] UI    . filedlg dir=F:\\midi\\ n=1 name= save=0 purpose=0", demo.DIALOG_DIR),
    ("[+  12.468] UI    . filedlg scan done dir=C:\\ entries=632 incomplete=0", demo.SCAN_ROOT),
    ("[+  14.446] UI    . filedlg scan done dir=C:\\MIDI\\ entries=21 incomplete=0",
     demo.SCAN_LIBRARY),
    ("[+  14.335] UI    . filedlg dir=C:\\MIDI\\ n=1 name= save=0 purpose=0", demo.ENTERED_LIBRARY),
    ("[+   9.227] ACT   . seek ms=0", demo.REWOUND),
    ("[+  12.100] ACT   . play=0", demo.PAUSED),
    ("[+  12.600] ACT   . play=1", demo.PLAYING),
    ("[+  20.542] ACT   . fader=0%", demo.MIX),
    ("[+  20.542] ACT   . fader=100%", demo.CHIP),
    ("[+  14.555] PERF  . audio play=1 fader=100% fmt=MIDI", demo.FADER),
])
def test_each_pattern_matches_the_line_the_program_writes(line: str, pattern: str) -> None:
    assert re.search(pattern, line), (pattern, line)


def test_a_wait_must_reach_its_target(tmp_path: Path) -> None:
    assert demo.targeted("up")(Reply({"verdict": "TARGET"}), Run(dir=tmp_path)) == "up"
    with pytest.raises(StepFailed, match="verdict TIMEOUT"):
        demo.targeted("up")(Reply({"verdict": "TIMEOUT", "note": "no line"}), Run(dir=tmp_path))


def test_a_mouse_check_wants_the_program_s_pointer_and_the_motion(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    landed = Reply({"arrived": True, "motion": True, "verify": {"seen": True}})
    assert demo.located("on")(landed, run) == "on"
    with pytest.raises(StepFailed, match="pointer ended"):
        demo.located("on")(Reply({"arrived": False, "motion": True,
                                  "verify": {"seen": True}}), run)
    with pytest.raises(StepFailed, match="motion"):
        demo.located("on")(Reply({"arrived": True, "motion": False,
                                  "verify": {"seen": True}}), run)
    with pytest.raises(StepFailed, match="verify"):
        demo.located("on")(Reply({"arrived": True, "motion": True,
                                  "verify": {"seen": False}}), run)


def test_a_row_click_is_judged_by_the_line_the_program_answers(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    assert demo.picked("in")(Reply({"verify": {"seen": True}}), run) == "in"
    with pytest.raises(StepFailed, match="verify"):
        demo.picked("in")(Reply({"verify": {"seen": False}}), run)


def test_the_walk_is_judged_by_the_replies_it_kept(tmp_path: Path) -> None:
    ran = [{"op": "send_mouse", "reply": {"status": "ok"}},
           {"op": "send_mouse", "reply": {"status": "ok"}}]
    assert demo.walked(Reply({"ran": ran, "steps_completed": 2}), Run(dir=tmp_path)) == \
        "the pointer walked the dialog in 2 clicks"
    with pytest.raises(StepFailed, match="stopped"):
        demo.walked(Reply({"ran": ran[:1], "steps_completed": 2}), Run(dir=tmp_path))
    with pytest.raises(StepFailed, match="refused"):
        demo.walked(Reply({"ran": [{"op": "send_mouse", "reply": {"status": "INVALID"}}],
                           "steps_completed": 1}), Run(dir=tmp_path))


def test_the_fader_check_reads_the_value_the_program_reports(tmp_path: Path) -> None:
    run = Run(dir=tmp_path)
    lines = ["Bochs port E9h: [+  14.555] PERF  . audio play=1 fader=100% fmt=PT3"]
    assert demo.fader_is(100)(Reply({"lines": lines}), run) == "the program reports fader=100%"
    with pytest.raises(StepFailed, match="fader=50%"):
        demo.fader_is(100)(Reply({"lines": [
            "PERF  . audio play=1 fader=50% fmt=PT3"]}), run)
    with pytest.raises(StepFailed, match="no report line"):
        demo.fader_is(100)(Reply({"lines": ["PERF  . audio play=1"]}), run)


def test_the_sound_spans_the_film_s_frames(tmp_path: Path) -> None:
    run = Run(dir=tmp_path, replies={"rewind": Reply({"frame": 500}),
                                     "film end": Reply({"frame": 1340})})
    assert demo.sound_frames(run) == 840


def test_a_moment_is_padded_to_its_frames(tmp_path: Path) -> None:
    run = Run(dir=tmp_path, replies={"mid pad": Reply({"frame": 100}),
                                     "ay": Reply({"frame": 140})})
    assert demo.padded("mid pad", "ay", 160)(run)["frames"] == 120
    long = Run(dir=tmp_path, replies={"mid pad": Reply({"frame": 100}),
                                      "ay": Reply({"frame": 400})})
    assert demo.padded("mid pad", "ay", 160)(long)["frames"] == 1


def test_the_sound_wait_starts_where_the_log_ends_now(tmp_path: Path) -> None:
    copy = tmp_path / "copy"
    log = copy / demo.LOG
    log.parent.mkdir(parents=True)
    log.write_bytes(b"lines the warm-up wrote")
    run = Run(dir=tmp_path, options={"cwd": str(copy)})
    assert demo.sounding_args(run) == {
        "pattern": demo.SOUNDING, "channel": "guest", "seconds": demo.WAIT_S,
        "since_mark": len(b"lines the warm-up wrote")}


def test_every_step_name_is_unique() -> None:
    names = [s.name for s in demo.DEMO.steps]
    assert len(names) == len(set(names)), "a step name is the key its reply is kept by"


def test_a_mouse_reply_s_position_is_the_program_s_own_pointer() -> None:
    reply = Reply({"pointer": {"screen": {"x": 974, "y": 40},
                               "program": {"x": 976, "y": 39}}})
    assert demo.pointer_spot({"x": 1, "y": 2}, reply) == (976, 39)
    assert demo.pointer_spot({"x": 1, "y": 2}, Reply({"pointer": {"screen": {"x": 7, "y": 8}}})) \
        == (7, 8)
    assert demo.pointer_spot({"x": 330, "y": 160}, Reply({})) == (330, 160)


def test_a_cross_stops_short_of_the_control_for_the_click_to_land() -> None:
    assert demo.controls()["ay"] == (976, 39)
    assert demo.controls()["mid"] == (808, 39)
    run = Run(dir=Path("/tmp"), replies={"rewind": Reply(
        {"pointer": {"program": {"x": 40, "y": 718}}})})
    path = [(step["x"], step["y"]) for step in demo.cross("ay")(run)["steps"]]
    assert path[-1] == (976 - demo.APPROACH_PX, 39)
    assert path[0] != (40, 718) and all(step["op"] == "send_mouse"
                                        for step in demo.cross("ay")(run)["steps"])
    assert len(path) == demo.CROSS_MOVES


def test_the_cross_gathers_speed_and_slows_down() -> None:
    straight = demo.eased_path((0, 0), (100, 0), moves=10)
    gaps = [b[0] - a[0] for a, b in zip([(0, 0), *straight], straight, strict=False)]
    assert straight[-1] == (100, 0)
    assert gaps[0] < max(gaps) and gaps[-1] < max(gaps), gaps
    assert all(gap >= 0 for gap in gaps)


def test_a_cross_is_judged_by_every_move_it_kept(tmp_path: Path) -> None:
    ran = [{"op": "send_mouse", "reply": {"status": "ok"}}] * 3
    assert demo.crossed("across")(Reply({"ran": ran, "steps_completed": 3}),
                                  Run(dir=tmp_path)) == "across"
    with pytest.raises(StepFailed, match="stopped"):
        demo.crossed("across")(Reply({"ran": ran[:2], "steps_completed": 3}), Run(dir=tmp_path))
    with pytest.raises(StepFailed, match="refused"):
        demo.crossed("across")(Reply({"ran": [{"op": "send_mouse",
                                               "reply": {"status": "INVALID"}}],
                                     "steps_completed": 1}), Run(dir=tmp_path))


def test_the_film_crosses_the_pointer_before_each_click() -> None:
    names = [step.name for step in demo.DEMO.steps]
    for cross_name, click in (("cross to ay", "ay"), ("cross to mid", "mid again"),
                              ("cross to ay again", "ay again")):
        assert names.index(cross_name) == names.index(click) - 1, (cross_name, click)


def test_the_movie_is_the_captured_wav_and_not_a_replay(tmp_path: Path) -> None:
    assert demo.DEMO.sound == "", "the sound is the run's own capture, not a step's recording"
    assert demo.DEMO.sound_path is demo.film_sound
    run = Run(dir=tmp_path, replies={"capture off": Reply(
        {"output": "DEBUG: CAPTURE WAV off path=/tmp/rechipd_000.wav"})})
    assert demo.film_sound(run) == Path("/tmp/rechipd_000.wav")
