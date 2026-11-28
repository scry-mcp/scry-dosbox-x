"""A scripted MCP session over the hardware the eight demos never touch.

Each topic asks the knowledge base every entry of its dictionary through `knowledge_find` and
reads the machine through the server's own tools, writing every reply under the run's directory
for `name_check.py` to judge afterwards.

    uv run python tests/live/hardware_scenarios.py [--dest DIR] [--binary PATH]

Exit 0 clean, 1 a finding, 3 INVALID: no session, a topic that answered nothing, or no name
examined.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import shutil
import sys
from collections.abc import Sequence
from dataclasses import dataclass, field
from importlib import resources
from pathlib import Path
from typing import Any, TextIO, cast

import name_check
from mcp import Client

from scry_dosbox_x import (
    knowledge,
    server,  # noqa: F401  (registers the tools on `mcp`)
)
from scry_dosbox_x import state as dstate
from scry_dosbox_x.mcp import mcp

ROOT = Path(__file__).resolve().parents[2]
GUEST = ROOT / "tests" / "guest"
ROWS = resources.files("scry_dosbox_x") / "knowledge_rows"
#: The chunk a block is written and disassembled in: a write carries what one read takes back,
#: and `disassemble` reads at most 1024 bytes.
CHUNK = 128
SESSION_SECONDS = 600
#: Where the two crafted blocks go: the paragraphs below the BDA, above anything DOS loads.
INTS_AT, PORTS_AT = 0x8000, 0x9000


def _dictionary(name: str) -> tuple[str, tuple[str, ...]]:
    """A dictionary's kind and its keys once each, from the rows this package ships."""
    path = ROWS / f"{name}.json"
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise SystemExit(f"{path} is not a dictionary")
    kind = raw.get("kind")
    if not isinstance(kind, str):
        raise SystemExit(f"{path} declares no kind")
    entries = raw.get("entries") or raw.get("defines") or raw.get("documents") or []
    if not isinstance(entries, list):
        raise SystemExit(f"{path} holds no list of entries")
    keys: list[str] = []
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("key"), str):
            raise SystemExit(f"{path} holds an entry with no key")
        keys.append(cast(str, entry["key"]))
    return kind, tuple(dict.fromkeys(keys))


def _blocks() -> tuple[bytes, bytes]:
    """`int n` for every vector, and `in al, imm8` for every port an 8-bit immediate reaches."""
    ints = bytes(byte for n in range(256) for byte in (0xCD, n))
    ports = bytes(byte for p in range(256) for byte in (0xE4, p))
    return ints, ports


INTS, PORT_INSTRUCTIONS = _blocks()
#: The ports of the generic dictionary, at the start of each span it documents.
PORT_SWEEP = tuple(dict.fromkeys(int(key.split("..")[0], 16)
                                 for key in _dictionary("ports")[1]))
#: The call variants the interrupt vectors carry, one arming each: the function in AH, as
#: `breakpoint_interrupt` names it.
CALLS = (
    *((0x10, ah) for ah in (0x00, 0x01, 0x06, 0x0E, 0x10, 0x12, 0x13)),
    *((0x13, ah) for ah in (0x00, 0x02, 0x03, 0x08, 0x15)),
    *((0x15, ah) for ah in (0x86, 0x88, 0xE8)),
    *((0x16, ah) for ah in (0x00, 0x01, 0x02, 0x10, 0x11)),
    *((0x1A, ah) for ah in (0x00, 0x02, 0x04)),
    *((0x21, ah) for ah in (0x09, 0x0B, 0x25, 0x2A, 0x30, 0x3D, 0x3E, 0x3F, 0x40, 0x4C)),
    *((0x2F, ah) for ah in (0x00, 0x10, 0x43)),
    *((0x33, ah) for ah in (0x00, 0x01, 0x03, 0x04)),
)


@dataclass(frozen=True)
class Topic:
    """One area of hardware: the dictionaries it is held in, and how its cards are reached."""

    name: str
    dictionaries: tuple[str, ...] = ()
    ports: tuple[int, ...] = ()
    vector_table: bool = False
    every_vector: bool = False
    calls: tuple[tuple[int, int], ...] = ()
    pic: bool = False
    memory: tuple[tuple[str, int], ...] = ()
    machine_map: bool = False
    code: tuple[int, bytes] = (0, b"")


TOPICS: tuple[Topic, ...] = (
    Topic("pc-vectors", dictionaries=("vectors",), vector_table=True, every_vector=True,
          calls=CALLS, code=(INTS_AT, INTS)),
    Topic("pc-bios-data", dictionaries=("bda",),
          memory=(("0040:0000", 128), ("0040:0080", 128))),
    Topic("pc-irqs", dictionaries=("irqs",), pic=True),
    Topic("pc-keys", dictionaries=("keys",)),
    Topic("pc-memory", dictionaries=("memory",), memory=(("0000:0000", 64),)),
    Topic("pc-xms", dictionaries=("xms",)),
    Topic("sound-blaster", dictionaries=("sblaster", "sblaster-commands"),
          ports=(*range(0x220, 0x230), 0x388, 0x389)),
    Topic("sound-gus", dictionaries=("gus",),
          ports=(*range(0x240, 0x250), *range(0x340, 0x34C))),
    Topic("sound-mpu401", dictionaries=("mpu401", "mpu401-commands"), ports=(0x330, 0x331)),
    Topic("vga-s3", dictionaries=("vga_s3",),
          ports=(*range(0x3C0, 0x3D0), 0x3D4, 0x3D5, 0x3DA, 0x42, 0x43, 0x92, 0x9A, 0x9B,
                 *range(0x4AE8, 0x4AF0)),
          machine_map=True),
    Topic("vga-tseng", dictionaries=("vga_tseng",),
          ports=(0x3D0, 0x3D1, 0x3D2, 0x3D3, 0x3BF, 0x3CD, 0x217)),
    Topic("vga-ati", dictionaries=("vga_ati",), ports=(0x1CE, 0x1CF)),
    Topic("vga-paradise", dictionaries=("vga_paradise",), ports=(0x3DE, 0x3DF, 0x1CE)),
    Topic("vga-xga", dictionaries=("vga_xga",), ports=tuple(range(0x2100, 0x2110))),
    Topic("generic-ports", dictionaries=("ports",), ports=PORT_SWEEP,
          code=(PORTS_AT, PORT_INSTRUCTIONS)),
    Topic("generic-vcrtc", dictionaries=("vcrtc",), ports=(0x3D4, 0x3D5)),
    Topic("generic-vdac", dictionaries=("vdac",), ports=(0x3C6, 0x3C7, 0x3C8, 0x3C9)),
    Topic("generic-vseq", dictionaries=("vseq",), ports=(0x3C4, 0x3C5)),
    Topic("generic-vgfx", dictionaries=("vgfx",), ports=(0x3CE, 0x3CF)),
    Topic("generic-vmisc", dictionaries=("vmisc",), ports=(0x3C2, 0x3CA, 0x3CC, 0x3DA)),
    Topic("generic-vattr", dictionaries=("vattr",), ports=(0x3C0, 0x3C1)),
)


@dataclass
class Account:
    """What one topic's run did: the calls, what the base answered, and what the machine refused."""

    name: str
    where: Path
    calls: int = 0
    entries: int = 0
    unanswered: int = 0
    live: int = 0
    live_answered: int = 0
    ports: int = 0
    kinds: tuple[str, ...] = ()
    refused: list[str] = field(default_factory=list)
    examined: name_check.Examined | None = None

    @property
    def reached(self) -> str:
        """Whether the machine answered anything here: `yes`, `no` (a card it does not emulate),
        or `base`, a topic with no call to the machine."""
        if self.ports:
            return "no" if len(self.refused) >= self.ports else "yes"
        if not self.live:
            return "base"
        return "yes" if self.live_answered else "no"


async def _call(client: Client, out: TextIO, account: Account, tool: str,
                arguments: dict[str, Any]) -> dict[str, Any]:
    """One call, its reply recorded before it is read, so a later refusal cannot lose it."""
    result = await client.call_tool(tool, arguments)
    body = result.structured_content
    if not isinstance(body, dict):
        raise SystemExit(f"{tool} answered no reply: {result}")
    out.write(json.dumps({"tool": tool, "arguments": arguments, "reply": body}) + "\n")
    account.calls += 1
    if tool != "knowledge_find":
        account.live += 1
        if body.get("status") == "ok":
            account.live_answered += 1
    return cast(dict[str, Any], body)


async def _play(client: Client, topic: Topic, account: Account) -> None:
    """Every call one topic makes, in its own transcript."""
    account.where.mkdir(parents=True)
    with (account.where / "replies.jsonl").open("w", encoding="utf-8") as out:
        for name in topic.dictionaries:
            kind, keys = _dictionary(name)
            for key in keys:
                reply = await _call(client, out, account, "knowledge_find",
                                    {"kind": kind, "key": key})
                total = reply.get("entries_total")
                if reply.get("status") != "ok" or not isinstance(total, int) or total < 1:
                    account.unanswered += 1
                else:
                    account.entries += total
        if topic.vector_table:
            await _call(client, out, account, "interrupt_vectors", {})
        if topic.every_vector:
            for number in range(256):
                await _call(client, out, account, "interrupt_vectors", {"number": number})
        for number, ah in topic.calls:
            await _call(client, out, account, "breakpoint_interrupt",
                        {"number": number, "ah": ah})
        if topic.calls:
            await _call(client, out, account, "declaration_clear",
                        {"kind": "breakpoint", "all": True})
        if topic.pic:
            await _call(client, out, account, "pic", {"method": "read"})
        for ref, length in topic.memory:
            await _call(client, out, account, "read_memory", {"ref": ref, "length": length})
        if topic.machine_map:
            await _call(client, out, account, "machine_map", {})
        for port in topic.ports:
            reply = await _call(client, out, account, "port",
                                {"method": "read", "port": port})
            if reply.get("status") != "ok":
                account.refused.append(f"{port:#06x} ({reply.get('code')})")
        address, data = topic.code
        for start in range(0, len(data), CHUNK):
            # A write carries what one read takes back, so a block goes a chunk at a time.
            await _call(client, out, account, "write",
                        {"ref": f"0000:{address + start:04X}",
                         "data_hex": data[start:start + CHUNK].hex()})
        for start in range(0, len(data), CHUNK):
            await _call(client, out, account, "disassemble",
                        {"ref": f"0000:{address + start:04X}",
                         "length": min(CHUNK, len(data) - start)})


async def _start(client: Client, out: TextIO, account: Account, binary: str) -> dict[str, Any]:
    arguments: dict[str, Any] = {
        "conf": str(GUEST / "probe.conf"), "cwd": str(GUEST), "shared": False,
        "presence": False, "session_seconds": SESSION_SECONDS}
    if binary:
        arguments["binary"] = binary
    return await _call(client, out, account, "start", arguments)


async def run(dest: Path, binary: str) -> int:
    """One emulator, every topic, and the account of what each one answered."""
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True)
    # The declaration store is the server's, keyed by conf, and would re-arm at the next start.
    os.environ["XDG_STATE_HOME"] = str(dest / "state")
    session = dest / "session"
    session.mkdir()
    accounts: list[Account] = []
    closed: dict[str, Any] = {}
    async with Client(mcp) as client:
        with (session / "replies.jsonl").open("w", encoding="utf-8") as out:
            began = Account("session", session)
            started = await _start(client, out, began, binary)
            if started.get("status") != "ok":
                print(f"INVALID: the session did not start: {started.get('summary')}")
                return 3
            try:
                for topic in TOPICS:
                    kinds = tuple(dict.fromkeys(_dictionary(name)[0]
                                                for name in topic.dictionaries))
                    account = Account(topic.name, dest / topic.name, ports=len(topic.ports),
                                      kinds=kinds)
                    await _play(client, topic, account)
                    accounts.append(account)
            finally:
                closed = await _call(client, out, began, "close", {})
    shutil.rmtree(dest / "state", ignore_errors=True)
    base = knowledge.base()
    for account in accounts:
        account.examined = name_check.check(base, account.where)
    return _report(dest, accounts, closed)


def _report(dest: Path, accounts: Sequence[Account], closed: dict[str, Any]) -> int:
    """Per-topic lines, then the run's own verdict."""
    replies = names = symbols = findings = 0
    invalid: list[str] = []
    unreached: list[str] = []
    for account in accounts:
        examined = account.examined or name_check.Examined()
        refused = len(account.refused)
        rc = 3 if account.unanswered else 0
        if account.unanswered:
            invalid.append(account.name)
        if account.reached == "no":
            unreached.append(account.name)
        found = len(examined.findings)
        print(f"TOPIC {account.name} rc={rc} calls={account.calls} names={examined.names} "
              f"entries={account.entries} refused={refused} reached={account.reached} "
              f"findings={found}")
        for finding in examined.findings:
            print(f"  {finding}")
        if not examined.names and account.entries:
            print(f"  no name: the base answered {account.entries} entries and no reply field "
                  f"names {' or '.join(f'`{kind}`' for kind in account.kinds)}")
        if refused:
            print(f"  refused: {', '.join(account.refused[:8])}"
                  + (" ..." if refused > 8 else ""))
        replies += examined.replies
        names += examined.names
        symbols += examined.symbols
        findings += found
    alive = dstate.STATE.session is not None
    ended = closed.get("ended_by")
    print(f"HARDWARE RUN {dest}: {len(accounts)} topics, {replies} replies, {names} names, "
          f"{symbols} symbols, {findings} findings, closed {ended}")
    if alive or ended != "quit":
        print(f"INVALID: the emulator did not end on its own: ended_by={ended}, alive={alive}")
        return 3
    if not replies or not names:
        print(f"INVALID: examined {replies} replies and {names} names, so it answered nothing "
              "the base holds")
        return 3
    if invalid:
        print(f"INVALID: {len(invalid)} topics answered nothing: {', '.join(invalid)}")
        return 3
    if findings:
        print(f"FAIL: {findings} findings in {replies} replies, {names} names")
        return 1
    print(f"OK: {replies} replies, {names} names, every topic answered, all names answered "
          "by the base" + (f"; {len(unreached)} topic(s) this machine does not reach: "
                            f"{', '.join(unreached)}" if unreached else ""))
    return 0


def main(argv: Sequence[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0] if __doc__ else "")
    parser.add_argument("--dest", type=Path, default=ROOT / "tmp" / "hardware",
                        help="where the run's transcripts go (removed and remade)")
    parser.add_argument("--binary", default=os.environ.get("DOSBOX_X_BINARY", ""),
                        help="the DOSBox-X to drive; empty, DOSBOX_X_BINARY")
    given = parser.parse_args(argv)
    return asyncio.run(run(given.dest.resolve(), str(given.binary)))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
