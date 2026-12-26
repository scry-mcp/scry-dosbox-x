"""The note a disassembled line carries from the base, apart from a person's comments. What an
instruction states is named on any line; what a register holds (`in al, dx`, the AH of an
`int 21h`) and where a memory operand points only for the instruction at the stop."""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping, Sequence
from typing import Any

from scry_core import notes

from scry_dosbox_x import disasm, knowledge, naming
from scry_dosbox_x.state import STATE

#: The registers a call's function and a port are read from, by the debugger's names for them.
WORDS = ("AX", "BX", "CX", "DX", "SI", "DI")
#: A stop's segment and an offset as a linear address, or None.
SegmentBase = Callable[[str, int], int | None]


def _hex(text: str | None) -> int | None:
    """A register as the debugger prints it, bare hex digits."""
    try:
        return None if text is None else int(text, 16)
    except ValueError:
        return None


def live_registers(regs: Mapping[str, str]) -> dict[str, int]:
    """The stop's word registers by upper-case name, from its `E` registers."""
    out: dict[str, int] = {}
    for word in WORDS:
        value = _hex(regs.get(f"E{word}"))
        if value is not None:
            out[word] = value & 0xFFFF
    return out


def _stated(mnemonic: str, parts: Sequence[str], number: Callable[[str], int | None],
            registers: Mapping[str, int] | None) -> list[notes.Operand]:
    """The operands an instruction states as a number."""
    if mnemonic == "int" and len(parts) == 1 and (n := number(parts[0])) is not None:
        if registers is None or n == naming.XMS_KEY:
            return [notes.Operand("interrupt", n)]
        return [notes.Operand("interrupt", n, live=True, registers=registers)]
    if mnemonic in ("in", "out") and len(parts) == 2:
        access: notes.Access = "read" if mnemonic == "in" else "write"
        text = parts[1] if mnemonic == "in" else parts[0]
        if (port := number(text)) is not None:
            return [notes.Operand("port", port, access)]
        if text == "dx" and registers is not None and "DX" in registers:
            return [notes.Operand("port", registers["DX"], access, live=True)]
    return []


def operands(insn: disasm.Insn, registers: Mapping[str, int] | None,
             segment_base: SegmentBase | None = None) -> list[notes.Operand]:
    """What `insn` refers to; `registers` and `segment_base` are the stop's, given only for the
    instruction there, where each direct memory operand is named by its linear address."""
    parts = [p.strip() for p in insn.operands.split(",")]
    out = _stated(insn.mnemonic, parts, naming.number_of, registers)
    if registers is None or segment_base is None:
        return out
    for memory in insn.memory:
        at = segment_base(memory.segment_register, memory.offset)
        if at is not None:
            out.append(notes.Operand("address", at, live=True))
    return out


def _named(stated: Sequence[notes.Operand]) -> notes.Note | None:
    """The base's note for `stated`, one port at most."""
    port = next((o.value for o in stated if o.kind == "port"), None)
    return notes.note(knowledge.base(), STATE.scopes, stated, names_on=STATE.names,
                      installed=None if port is None else STATE.installed_at(port))


def of_insn(insn: disasm.Insn, registers: Mapping[str, int] | None = None,
            segment_base: SegmentBase | None = None) -> notes.Note | None:
    """The base's note for `insn`, or None when it names nothing or the `names` switch is off."""
    return _named(operands(insn, registers, segment_base))


def on_instruction(row: dict[str, Any], insn: disasm.Insn, regs: Mapping[str, str],
                   segment_base: SegmentBase | None = None) -> None:
    """The stop's `instruction` row gains its `note`, and `note_live` when registers named it."""
    if (found := of_insn(insn, live_registers(regs), segment_base)) is not None:
        row["note"] = found.text
        if found.live:
            row["note_live"] = True


def of_listing(insns: Sequence[disasm.Insn], seg: int, regs: Mapping[str, str],
               segment_base: SegmentBase | None = None) -> list[dict[str, Any]]:
    """`{line, note}` for each line of a listing the base names; `live` where registers did."""
    at = (_hex(regs.get("CS")), _hex(regs.get("EIP")))
    held = live_registers(regs)
    out: list[dict[str, Any]] = []
    for i, insn in enumerate(insns):
        stop = (seg, insn.offset) == at
        found = of_insn(insn, held if stop else None, segment_base if stop else None)
        if found is not None:
            out.append({"line": i, "note": found.text, **({"live": True} if found.live else {})})
    return out


#: The debugger's CPU log prints its numbers as bare hex, unlike the disassembler's `0x`.
_BARE_HEX = re.compile(r"[0-9A-F]+")


def of_text(text: str) -> notes.Note | None:
    """The base's note for one line of the debugger's CPU log, which states no registers: never
    `live`."""
    mnemonic, _, rest = text.partition(" ")
    parts = [p.strip() for p in rest.split(",")] if rest.strip() else []
    stated = _stated(mnemonic.lower(), parts,
                     lambda word: int(word, 16) if _BARE_HEX.fullmatch(word) else None, None)
    return _named(stated)
