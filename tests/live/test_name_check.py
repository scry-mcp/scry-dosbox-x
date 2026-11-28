"""The name check bites in both directions: a name the base holds passes, one it does not fails.

The cases run on the server's own base, so they need no emulator.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path

import name_check

from scry_dosbox_x import knowledge

#: A call the base holds: INT 21h AH=62h, `get psp address`.
CALL = "ibm-pc:call:0x21/0x62"


def transcript(directory: Path, reply: Mapping[str, object]) -> Path:
    """A directory holding one reply as a demo leaves it: a `json` block of `transcript.md`."""
    (directory / "transcript.md").write_text(
        "```json\n" + json.dumps(reply) + "\n```\n", encoding="utf-8")
    return directory


def named(name: str, ident: str | None = CALL) -> dict[str, object]:
    item: dict[str, object] = {"field": "given.number", "number": "0x21/0x62", "kind": "call",
                               "name": name}
    if ident is not None:
        item["id"] = ident
    return {"status": "ok", "names": [item]}


def test_a_name_the_base_holds_passes(tmp_path: Path) -> None:
    found = name_check.check(knowledge.base(), transcript(tmp_path, named("get psp address")))
    assert found.findings == []
    assert (found.replies, found.names) == (1, 1)


def test_a_name_the_base_states_otherwise_fails(tmp_path: Path) -> None:
    found = name_check.check(knowledge.base(), transcript(tmp_path, named("get psp")))
    assert [str(finding) for finding in found.findings] == [
        f"transcript.md block 1: `get psp` ({CALL}): the base calls it `get psp address`"]


def test_a_name_the_base_does_not_hold_fails(tmp_path: Path) -> None:
    reply = named("psp", "ibm-pc:call:0x21/0xF0")
    found = name_check.check(knowledge.base(), transcript(tmp_path, reply))
    assert [finding.why for finding in found.findings] == [
        "the base holds no entry with that id"]


def test_a_name_with_no_id_fails(tmp_path: Path) -> None:
    found = name_check.check(knowledge.base(), transcript(tmp_path, named("get psp address", None)))
    assert [finding.why for finding in found.findings] == [
        "the reply names a base entry with no id"]


def test_a_line_note_that_matches_its_entry_passes(tmp_path: Path) -> None:
    reply = {"status": "ok", "instruction": {"note": "get psp address (0x62)"}}
    found = name_check.check(knowledge.base(), transcript(tmp_path, reply))
    assert found.findings == []
    assert found.names == 1


def test_a_line_note_of_another_name_fails(tmp_path: Path) -> None:
    reply = {"status": "ok", "instruction": {"note": "get psp (0x62)"}}
    found = name_check.check(knowledge.base(), transcript(tmp_path, reply))
    assert [finding.why for finding in found.findings] == [
        "the base's `get psp` is not 0x62"]


def test_a_directory_with_no_reply_is_invalid(tmp_path: Path) -> None:
    assert name_check.main([str(tmp_path)]) == 3


def test_a_run_with_no_name_to_check_is_invalid(tmp_path: Path) -> None:
    transcript(tmp_path, {"status": "ok", "verdict": "TARGET"})
    assert name_check.main([str(tmp_path)]) == 3


def test_a_run_with_a_name_the_base_holds_passes_main(tmp_path: Path) -> None:
    assert name_check.main([str(transcript(tmp_path, named("get psp address")))]) == 0
