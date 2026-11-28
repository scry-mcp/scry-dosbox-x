"""Holds the names a live run's replies carry to the knowledge base the server serves.

Each `names` item's id and each disassembled line's note is looked up in the base; a name it does
not answer, or answers with another text, is a finding.

    uv run python tests/live/name_check.py [DIRECTORY...]

Exit 0 clean, 1 a finding, 3 INVALID: no directory, no reply, or no name examined.
"""

from __future__ import annotations

import json
import re
import sys
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from scry_core import abbreviation
from scry_core.knowledge.base import Base, Served

from scry_dosbox_x import knowledge

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "tmp" / "demos"

#: A note piece, as `scry_core.notes` writes it: a name cut at `abbreviation.NAME_WIDTH`, then
#: its number, with a register when a call's variant was picked.
NOTE = re.compile(r"^(?P<name>.+) \((?P<number>(?:[A-Z]{2}=)?0x[0-9A-F]+)\)$")
#: The `names` kinds that name the program's own symbols, never the base.
NOT_THE_BASE = frozenset({"symbol"})


@dataclass(frozen=True)
class Finding:
    """One name a reply states and the base does not hold as the reply states it."""

    where: str
    said: str
    why: str

    def __str__(self) -> str:
        return f"{self.where}: {self.said}: {self.why}"


@dataclass
class Examined:
    """What a run examined: the replies, the names, and what it found wrong."""

    replies: int = 0
    #: The names held to the base; `symbols` counts the program's own.
    names: int = 0
    symbols: int = 0
    findings: list[Finding] = field(default_factory=list)


def reply_files(root: Path) -> list[Path]:
    """The transcripts under `root`: each `transcript.md`, or every `.md` and `.jsonl` when there
    is none, so a normalised copy is never read as a second run."""
    whole = sorted(p for p in root.rglob("*") if p.name.casefold() == "transcript.md")
    if whole:
        return whole
    return sorted(p for p in root.rglob("*") if p.suffix in (".md", ".jsonl"))


def replies(root: Path) -> Iterator[tuple[str, dict[str, Any]]]:
    for path in reply_files(root):
        text = path.read_text(encoding="utf-8")
        name = str(path.relative_to(root)) if path.is_relative_to(root) else str(path)
        if path.suffix == ".jsonl":
            for n, line in enumerate(text.splitlines(), 1):
                if line.strip():
                    yield f"{name}:{n}", json.loads(line)
            continue
        for n, block in enumerate(_fenced_json(text), 1):
            yield f"{name} block {n}", block


def _fenced_json(text: str) -> Iterator[dict[str, Any]]:
    opening = "```json\n"
    start = text.find(opening)
    while start >= 0:
        body = start + len(opening)
        end = text.find("\n```", body)
        if end < 0:
            return
        try:
            found = json.loads(text[body:end])
        except json.JSONDecodeError:
            found = None
        if isinstance(found, dict):
            yield found
        start = text.find(opening, end + 4)


def _walk(value: Any) -> Iterator[dict[str, Any]]:
    if isinstance(value, dict):
        yield value
        for item in value.values():
            yield from _walk(item)
    elif isinstance(value, list):
        for item in value:
            yield from _walk(item)


def names(value: dict[str, Any]) -> Iterator[dict[str, Any]]:
    for obj in _walk(value):
        block = obj.get("names")
        if isinstance(block, list):
            for item in block:
                if isinstance(item, dict):
                    yield item


def notes(value: dict[str, Any]) -> Iterator[tuple[str, str]]:
    """Each note inside a reply, with the path that holds it."""
    for obj in _walk(value):
        instruction = obj.get("instruction")
        if isinstance(instruction, dict) and isinstance(instruction.get("note"), str):
            yield "instruction.note", instruction["note"]
        listed = obj.get("line_notes")
        if isinstance(listed, list):
            for row in listed:
                if isinstance(row, dict) and isinstance(row.get("note"), str):
                    yield f"line_notes[{row.get('line', '?')}].note", row["note"]


def _number(text: str) -> int | None:
    """A note's number: `0x15`, or `AH=0x15` for a call whose variant the stop picked."""
    try:
        return int(text.split("=")[-1], 16)
    except ValueError:
        return None


def _entries(base: Base, name: str) -> list[Served]:
    """The base's entries `name` answers, by name or alias, or by the prefix a cut name begins."""
    found = base.by_alias(name)
    if found or not name.endswith(abbreviation.CUT):
        return found
    prefix = name.removesuffix(abbreviation.CUT).casefold()
    return [entry for entry in base.entries() if entry.name.casefold().startswith(prefix)]


def _covers(entry: Served, number: int) -> bool:
    """Whether `number` is one `entry` is about: a part of a call's key, or in its span."""
    if entry.kind == "call":
        try:
            return number in {int(part, 16) for part in entry.key.split("/")}
        except ValueError:
            return False
    if entry.lo is None:
        return True
    return entry.lo <= number <= (entry.lo if entry.hi is None else entry.hi)


def _answers(entry: Served, name: str) -> bool:
    """Whether `entry` is the one a note's `name` states, cut or whole."""
    if entry.name == name:
        return True
    return name.endswith(abbreviation.CUT) and entry.name.casefold().startswith(
        name.removesuffix(abbreviation.CUT).casefold())


def _check_item(base: Base, where: str, item: dict[str, Any]) -> Finding | None:
    """One `names` item against the base: its id's entry and the name the reply gives it."""
    kind, said = item.get("kind"), item.get("name")
    if kind in NOT_THE_BASE or not isinstance(said, str):
        return None
    ident = item.get("id")
    if not isinstance(ident, str) or not ident:
        return Finding(where, f"`{said}` ({kind})", "the reply names a base entry with no id")
    found = base.by_id(ident)
    if found is None:
        return Finding(where, f"`{said}` ({ident})", "the base holds no entry with that id")
    if found.name != said:
        return Finding(where, f"`{said}` ({ident})", f"the base calls it `{found.name}`")
    return None


def _check_note(base: Base, where: str, note: str) -> Finding | None:
    """One note against its entries: the name the base answers, and that it covers the number."""
    for piece in note.split("; "):
        match = NOTE.match(piece)
        if match is None:
            return Finding(where, repr(piece), "a note without a name and a number")
        said, number = match["name"], _number(match["number"])
        if number is None:
            return Finding(where, repr(piece), "a note whose number is no number")
        entries = _entries(base, said)
        if not entries:
            return Finding(where, repr(piece), "the base does not answer that name")
        covering = [entry for entry in entries if _covers(entry, number)]
        if not covering:
            return Finding(where, repr(piece), f"the base's `{said}` is not 0x{number:02X}")
        if not any(_answers(entry, said) for entry in covering):
            held = "; ".join(sorted({entry.name for entry in covering}))
            return Finding(where, repr(piece), f"the base calls that number `{held}`")
    return None


def check(base: Base, root: Path) -> Examined:
    out = Examined()
    for where, reply in replies(root):
        out.replies += sum(1 for obj in _walk(reply) if "status" in obj)
        for item in names(reply):
            if item.get("kind") in NOT_THE_BASE:
                out.symbols += 1
                continue
            out.names += 1
            if (found := _check_item(base, where, item)) is not None:
                out.findings.append(found)
        for path, text in notes(reply):
            out.names += 1
            if (found := _check_note(base, f"{where} {path}", text)) is not None:
                out.findings.append(found)
    return out


def main(argv: Iterable[str]) -> int:
    given = [Path(arg) for arg in argv]
    absent = [str(path) for path in given if not path.is_dir()]
    roots = given or [DEFAULT]
    if not given and not DEFAULT.is_dir():
        print(f"INVALID: no replies at {DEFAULT}: give the directory a run recorded them in")
        return 3
    if absent:
        print(f"INVALID: no directory {', '.join(absent)}")
        return 3
    base = knowledge.base()
    total = Examined()
    for root in roots:
        found = check(base, root)
        print(f"NAME CHECK {root}: {found.replies} replies, {found.names} names, "
              f"{found.symbols} symbols of the program's own, {len(found.findings)} findings")
        for finding in found.findings:
            print(f"  {finding}")
        total.replies += found.replies
        total.names += found.names
        total.symbols += found.symbols
        total.findings.extend(found.findings)
    if not total.replies or not total.names:
        print(f"INVALID: examined {total.replies} replies, {total.names} names and "
              f"{total.symbols} symbols, so it answered nothing the base holds")
        return 3
    if total.findings:
        print(f"FAIL: {len(total.findings)} findings in {total.replies} replies, "
              f"{total.names} names")
        return 1
    print(f"OK: {total.replies} replies, {total.names} names, all answered by the base")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
