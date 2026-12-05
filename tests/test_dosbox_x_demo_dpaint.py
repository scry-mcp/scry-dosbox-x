"""The Deluxe Paint demo's checks, without an emulator."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import pytest
from scry_core import motion
from scry_core.demo import Reply, Run, StepFailed
from scry_core.verdict import Invalid

from demos.dpaint import demo


def test_the_word_passes_only_when_every_step_of_it_ran() -> None:
    run = Run(dir=Path("."))
    assert demo.WORD in demo.typed(Reply({"steps_completed": 4, "failed_at": None}), run)
    with pytest.raises(StepFailed):
        demo.typed(Reply({"steps_completed": 2, "failed_at": 2}), run)


def test_a_click_names_the_pointer_where_its_reply_puts_it() -> None:
    """A lone `send_mouse` reply counts its frame as `frame`, not `frame_after`."""
    reply = Reply({"frame": 20, "pointer": {"screen": {"x": 300, "y": 179}}})
    got = demo.pointer_events({"target": "blue", "button": "left"}, reply)
    assert [(event.kind, event.frame, event.x, event.y) for event in got] == [
        ("pointer", 20, 300, 179)]


def test_a_drag_names_the_place_it_pressed_and_the_place_it_left() -> None:
    rows = [{"op": "send_mouse", "frame_before": 10, "frame_after": 40, "reply": {}}]
    args = {"steps": [{"op": "send_mouse", "x": 2, "y": 14, "action": "drag",
                       "to_x": 294, "to_y": 112}]}
    got = demo.pointer_events(args, Reply({"ran": rows}))
    assert [(event.frame, event.x, event.y) for event in got] == [(10, 2, 14), (40, 294, 112)]


def test_a_perform_places_each_mouse_row_at_its_own_frame_from_the_map_it_aimed_with() -> None:
    """A perform's rows keep only a summary, so a named control is placed by the map."""
    rows = [{"op": "send_mouse", "frame_before": 0, "frame_after": 5, "reply": {}},
            {"op": "send_mouse", "frame_before": 5, "frame_after": 9,
             "reply": {"pointer": {"screen": {"x": 20, "y": 30}}}}]
    args = {"steps": [{"op": "send_mouse", "target": "rect_filled", "button": "left"},
                      {"op": "send_mouse", "x": 20, "y": 30}]}
    got = demo.pointer_events(args, Reply({"ran": rows}))
    assert [(event.frame, event.x, event.y) for event in got] == [(5, 306, 77), (9, 20, 30)]


def _pictures(width: int, height: int, frames: int) -> list[motion.Picture]:
    """Black frames, so the pointer's white arrow is the only bright thing in them."""
    return [motion.Picture(width, height, bytes(width * height * 3), 33)
            for _ in range(frames)]


def _tip(picture: motion.Picture) -> tuple[int, int]:
    """The pointer's tip: the top left of its white arrow."""
    rgb, width = picture.rgb, picture.width
    bright = [(y, x) for y in range(picture.height) for x in range(width)
              if rgb[(y * width + x) * 3] > 240 and rgb[(y * width + x) * 3 + 1] > 240
              and rgb[(y * width + x) * 3 + 2] > 240]
    assert bright, "no pointer was drawn"
    return min(bright)[::-1]


def _document(first: tuple[int, int], last: tuple[int, int]) -> dict[str, object]:
    return {"version": 3, "demo": "dpaint", "calls": [
        {"n": 1, "step": "sky", "tool": "send_mouse", "args": {}, "status": "ok",
         "before": 0, "after": 30,
         "events": [{"kind": "pointer", "x": first[0], "y": first[1], "frame": 0},
                    {"kind": "pointer", "x": last[0], "y": last[1], "frame": 30}]}]}


def _draw(monkeypatch: pytest.MonkeyPatch) -> list[motion.Picture]:
    cut = motion.Cut(Path("loop.avi"), 0, 31)
    monkeypatch.setattr(demo, "cut_places", lambda this, run: [(cut, 0)])
    draw = demo.decorator(demo.DEMO, Run(dir=Path(".")), _document((40, 100), (280, 100)))
    return draw(0, range(0, 31), _pictures(320, 200, 31), Fraction(70),
                motion.Box(0, 0, 320, 200, (320, 200)))


def test_the_pointer_is_drawn_at_the_runs_positions_and_eased_between_them(
        monkeypatch: pytest.MonkeyPatch) -> None:
    drawn = _draw(monkeypatch)
    first, middle, later, last = (_tip(drawn[n]) for n in (0, 10, 20, 30))
    assert abs(first[0] - 40) <= 1 and abs(first[1] - 100) <= 1, first
    assert abs(last[0] - 280) <= 1 and abs(last[1] - 100) <= 1, last
    assert 40 < middle[0] < 300 and middle[1] != 100, middle
    assert 40 < later[0] < 300 and later[1] != 100, later
    assert middle != later, "the travel stood still between two frames"


def test_a_moment_with_no_pointer_move_in_the_timeline_is_refused(
        monkeypatch: pytest.MonkeyPatch) -> None:
    cut = motion.Cut(Path("loop.avi"), 0, 31)
    monkeypatch.setattr(demo, "cut_places", lambda this, run: [(cut, 0)])
    empty = {"version": 3, "demo": "dpaint", "calls": [
        {"n": 1, "step": "sky", "tool": "send_mouse", "args": {}, "status": "ok",
         "before": 0, "after": 30, "events": []}]}
    with pytest.raises(Invalid, match="has no pointer move"):
        demo.decorator(demo.DEMO, Run(dir=Path(".")), empty)
