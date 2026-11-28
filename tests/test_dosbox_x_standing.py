"""Each tool's declaration of what it stands on, and the two pages it is generated into: the
one sentence at the end of its reference entry, and REFERENCE.md's table of the debugger
commands a build may lack."""

from __future__ import annotations

from pathlib import Path

import pytest
from scry_core import reference

from scry_dosbox_x import server, standing
from scry_dosbox_x.mcp import ROSTER, registered_tools

ROOT = Path(__file__).resolve().parents[1]


def _order() -> list[str]:
    return [n for _, names in ROSTER.families for n in names]


def test_every_registered_tool_declares_what_it_stands_on() -> None:
    assert set(standing.STANDS_ON) == set(registered_tools())
    assert all(standing.STANDS_ON[n] for n in registered_tools()), "an empty declaration"


def test_a_tool_with_no_declaration_is_drift_and_the_finding_names_it(
        monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delitem(standing.STANDS_ON, "screen_view")
    found = reference.drift(server.REFERENCE)
    assert "`screen_view` declares nothing it stands on" in found, found


def test_the_debugger_command_table_is_the_inverse_of_the_declarations() -> None:
    assert standing.drift(ROOT, _order()) == []


@pytest.mark.parametrize(("command", "tools"), [
    ("RUNSTATE", {"run_to", "run_for", "trace", "screen_wait", "record", "audio_record"}),
    ("VGAMEMDUMP", {"screen_view", "screen_signature"}),
    ("SAVESTATE", {"state_write"}),
])
def test_the_table_names_the_tools_a_missing_command_takes_away(
        command: str, tools: set[str]) -> None:
    assert tools <= set(standing.needed_by()[command]), standing.needed_by()[command]


def test_every_family_page_ends_each_entry_with_its_one_line() -> None:
    for family, names in ROSTER.families:
        page = (ROOT / reference._page(family)).read_text(encoding="utf-8")
        for name in names:
            begin = reference.begin_marker(name)
            end = reference.end_marker(name)
            assert begin in page and end in page, f"{page}: no entry for {name}"
            block = page[page.index(begin) + len(begin):page.index(end)].strip("\n")
            assert block.splitlines()[-1] == reference.standing_sentence(
                standing.STANDS_ON[name], "DOSBox-X"), block[-300:]
