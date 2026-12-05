"""The Minesweeper demo's plan and its film, without an emulator: what it clicks, how the
pointer travels between the cells it clicks, and how the clear is cut into the loop's moments."""

from __future__ import annotations

from pathlib import Path

from scry_core.demo import Reply, Run

from demos.mines import demo

MINES = [(0, 0), (0, 4), (3, 3), (5, 8), (8, 1), (8, 8)]
#: The board the demo's run opens: a beginner's board is seeded by the level and the games
#: started, so the second one is the same on every run.
BOARD = ("00000001000000000000000100010000000001000000000000000000000000000000000000000000"
         "0000000000000000000100000000000000000001000001000001000000000000010000010000000000")


def test_the_plan_never_clicks_a_mine_and_opens_every_safe_cell() -> None:
    clicks = demo.plan(MINES)
    assert not set(clicks) & set(MINES), clicks
    reached: set[tuple[int, int]] = set()
    for cell in clicks:
        todo = [cell]
        while todo:
            r, c = todo.pop()
            on_board = 0 <= r < demo.ROWS and 0 <= c < demo.COLS
            if not on_board or (r, c) in reached or (r, c) in MINES:
                continue
            reached.add((r, c))
            near = [(r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc]
            if not any(n in MINES for n in near):
                todo.extend(near)
    assert len(reached) == demo.ROWS * demo.COLS - len(MINES), len(reached)


def test_the_pointer_gathers_speed_and_stops_on_the_cell() -> None:
    start, end = (100, 100), (400, 100)
    points = demo.eased_path(start, end, 4)
    assert points[-1] == end
    xs = [x for x, _ in points]
    assert xs == sorted(xs) and len(set(points)) == len(points)
    gaps = [xs[0] - start[0], *(b - a for a, b in zip(xs, xs[1:], strict=False))]
    assert gaps[0] < max(gaps) and gaps[-1] < max(gaps), gaps


def test_a_click_lands_its_own_cell_and_a_walk_between_cells_moves() -> None:
    assert demo.travel((100, 100), (100 + demo.CELL, 100)) == []
    moves = demo.travel((100, 100), (100 + 4 * demo.CELL, 100))
    assert moves and moves[-1] == {"op": "send_mouse", "x": 100 + 4 * demo.CELL, "y": 100}
    assert all(step["op"] == "send_mouse" and "button" not in step for step in moves)


def test_the_clear_is_cut_into_performs_one_moment_can_show() -> None:
    run = Run(dir=Path("."))
    run.replies["mines"] = Reply({"hex": BOARD})
    run.replies["origin"] = Reply({"hex": "2401c000"})   # 292, 192, little endian
    cut = demo.groups(run)
    assert len(cut) == demo.CLEAR_GROUPS
    assert sum(len(part) for part in cut) == len(demo.plan(demo.mines_of(run.replies["mines"]))) - 1
    for part in cut:
        frames = sum(demo.leg_frames(leg) for leg in part)
        assert 1.5 * demo.HZ <= frames <= demo.CLEAR_MOMENT_FRAMES, frames
        clicks = [leg[-1] for leg in part]
        assert all(step.get("button") == "left" and "expect" in step for step in clicks)
        assert all(step["op"] == "send_mouse" and "button" not in step
                   for leg in part for step in leg[:-1])
