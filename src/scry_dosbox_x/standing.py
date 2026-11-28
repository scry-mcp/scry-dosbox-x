"""What each tool stands on in DOSBox-X: the debugger facility it reaches through, and whether
DOSBox-X ships it or this project's build adds it.

`scry_core.reference` writes the one sentence each reference entry ends with from here, and
REFERENCE.md's table of the debugger commands a build may lack is the inverse view of the same
declarations (`table`). Every registered tool is declared: `tests/test_dosbox_x_standing.py`
fails naming one that is not.

    uv run python -m scry_dosbox_x.standing [--write]

Run from the repository. Exit codes: 0 the table agrees with the declarations; 1 it differs,
each finding a line ('--write' rewrites it); 2 a usage error.
"""
from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from scry_core import reference
from scry_core.verdict import EXIT_FAIL, EXIT_PASS

from scry_dosbox_x import binary

BEGIN = "<!-- scry-standing:begin -->"
END = "<!-- scry-standing:end -->"
PAGE = "REFERENCE.md"

class StandingError(Exception):
    """REFERENCE.md holds no table for the declarations to be compared with."""


#: The debugger's own commands, which every tool that asks the machine stands on.
DEBUGGER = reference.Facility("debugger commands")


def commands(*names: str) -> reference.Facility:
    """One facility naming the debugger commands `names`: all DOSBox-X's, or all this build's."""
    unknown = [n for n in names if n not in binary.COMMANDS]
    if unknown:
        raise ValueError(f"{unknown} name no debugger command a build may lack")
    ours = [n for n in names if n in binary.OURS]
    if ours and len(ours) != len(names):
        raise ValueError(f"{names} mix commands DOSBox-X has with commands this build adds")
    label = "debugger command" if len(names) == 1 else "debugger commands"
    said = "the `" + "` and `".join(names) + f"` {label}"
    return reference.Facility(said, reference.BUILD if ours else reference.EMULATOR)


def host(what: str) -> reference.Facility:
    """A tool whose answer never reaches the emulator."""
    return reference.Facility(f"nothing in the emulator: {what}", reference.HOST)


STANDS_ON: dict[str, tuple[reference.Facility, ...]] = {
    "build_check": (host("it reads the build's own bytes"),),
    "start": (DEBUGGER, commands("PRESENCE", "DOSTRACE")),
    "status": (host("it reads the session's own process"),),
    "window": (host("it reads the window DOSBox-X opened"),),
    "close": (host("it ends the process DOSBox-X runs in"),),
    "machine_map": (DEBUGGER,),
    "interrupt_vectors": (DEBUGGER,),
    "log": (reference.Facility("the logfile DOSBox-X writes"), commands("DOSTRACE")),
    "log_wait": (reference.Facility("the logfile DOSBox-X writes"), commands("DOSTRACE")),
    "symbols_load": (host("it reads the symbol file the toolchain wrote"),),
    "symbols_find": (host("it reads the table `symbols_load` kept"),),
    "knowledge_find": (host("it reads the knowledge base"),),
    "run_to": (commands("RUNSTATE"),),
    "run_for": (commands("RUNSTATE"),),
    "trace": (reference.Facility("the CPU log"), commands("RUNSTATE")),
    "screen_wait": (commands("RUNSTATE"),),
    "step": (commands("STEPIN"), commands("RUNSTATE")),
    "resume": (commands("RUNSTATE"),),
    "wait": (commands("RUNSTATE"),),
    "stop": (commands("RUNSTATE"),),
    "breakpoint_at": (DEBUGGER,),
    "breakpoint_interrupt": (reference.Facility("the `BPINT` debugger command"),),
    "regpoint_add": (commands("BPIF"),),
    "watch_add": (reference.Facility("the `BP` debugger commands"), commands("TAP")),
    "declaration_list": (DEBUGGER,),
    "declaration_clear": (DEBUGGER,),
    "registers": (DEBUGGER,),
    "read_memory": (DEBUGGER,),
    "disassemble": (DEBUGGER,),
    "call_stack": (DEBUGGER,),
    "memdump": (DEBUGGER, commands("MEMDUMPLIN")),
    "find": (DEBUGGER,),
    "screen_map_find": (DEBUGGER,),
    "screen_map_write": (host("it writes the screen map file"),),
    "palette": (DEBUGGER,),
    "screen_view": (DEBUGGER, commands("VGAMEMDUMP")),
    "screen_signature": (DEBUGGER, commands("VGAMEMDUMP")),
    "set_register": (DEBUGGER,),
    "write": (DEBUGGER,),
    "debug": (DEBUGGER,),
    "scan": (reference.Facility("the `MEMFIND` debugger command"),),
    "promote": (host("it writes the files the session keeps"),),
    "comment_list": (host("it reads the conf's comment file"),),
    "comment_write": (host("it writes the conf's comment file"),),
    "state_list": (host("it reads the state files"),),
    "state_write": (commands("SAVESTATE", "LOADSTATE"),),
    "captures": (host("it reads the files the session wrote"),),
    "capture_frame": (host("it reads the capture the session wrote"),),
    "series_capture": (DEBUGGER, commands("VGAMEMDUMP")),
    "snapshot": (DEBUGGER, commands("VGAMEMDUMP")),
    "record": (commands("CAPTURE"), commands("RUNSTATE")),
    "audio_record": (commands("CAPTURE"), commands("RUNSTATE")),
    "image_compare": (host("it compares the files the session wrote"),),
    "audio_compare": (host("it compares the files the session wrote"),),
    "guest_file": (host("it reads the files the guest left"),),
    "perform": (host("nothing of its own: it runs the tools it lists"),),
    "perform_export": (host("it writes the call list to a file"),),
    "drive": (host("nothing of its own: it runs the steps it lists"),),
    "port": (commands("PORTINFO"),),
    "pic": (reference.Facility("the `PIC` debugger command"),),
    "a20": (reference.Facility("the `A20` debugger command"),),
    "send_keys": (commands("RUNSTATE"),),
    "send_mouse": (commands("RUNSTATE", "MEMDUMPLIN"),),
}

#: The table's rows: the commands one row covers, in the order the page shows them.
GROUPS = (("RUNSTATE",), ("STEPIN",), ("SAVESTATE", "LOADSTATE"), ("PRESENCE",), ("BPIF",),
          ("VGAMEMDUMP",), ("CAPTURE",), ("TAP",), ("PORTINFO",), ("DOSTRACE",),
          ("PIC", "A20"), ("MEMDUMPLIN",))


def _needs(group: Sequence[str], facilities: Sequence[reference.Facility]) -> bool:
    return any(f.whose != reference.HOST and any(f"`{c}`" in f.name for c in group)
               for f in facilities)


def needed_by() -> dict[str, tuple[str, ...]]:
    """The tools each command's absence takes away, in the declarations' order."""
    return {command: tuple(n for n, facilities in STANDS_ON.items()
                           if _needs((command,), facilities))
            for command in binary.COMMANDS}


def table(order: Sequence[str]) -> str:
    """REFERENCE.md's table: what each command gives, and the tools that need it."""
    rows = ["| Command | What it gives | Needed by |", "|---|---|---|"]
    for group in GROUPS:
        needed = [n for n in order if _needs(group, STANDS_ON.get(n, ()))]
        rows.append("| " + ", ".join(f"`{c}`" for c in group) + " | "
                    + binary.GIVES[group[0]] + " | "
                    + ", ".join(f"`{n}`" for n in needed) + " |")
    return "\n".join(rows)


def _page(root: Path) -> Path:
    return root / PAGE


def drift(root: Path, order: Sequence[str]) -> list[str]:
    """Every way REFERENCE.md's table departs from the declarations."""
    path = _page(root)
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    if BEGIN not in text or END not in text:
        return [f"{PAGE} holds no table between {BEGIN} and {END}"]
    held = text[text.index(BEGIN) + len(BEGIN):text.index(END)].strip("\n")
    want = table(order)
    if held == want:
        return []
    first = [i for i, (a, b) in enumerate(zip(held.split("\n"), want.split("\n"), strict=False))
             if a != b]
    line = first[0] + 1 if first else min(len(held.split("\n")), len(want.split("\n"))) + 1
    return [f"{PAGE}: line {line} of the table is not what the declarations give"]


def write(root: Path, order: Sequence[str]) -> list[str]:
    """REFERENCE.md's table rewritten from the declarations; the paths that changed."""
    path = _page(root)
    text = path.read_text(encoding="utf-8")
    if BEGIN not in text or END not in text:
        raise StandingError(f"{PAGE} holds no table between {BEGIN} and {END}")
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    final = f"{head}{BEGIN}\n{table(order)}\n{END}{tail}"
    if final == text:
        return []
    path.write_text(final, encoding="utf-8")
    return [PAGE]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m scry_dosbox_x.standing",
        description="Hold REFERENCE.md's debugger command table to the declarations.")
    parser.add_argument("--write", action="store_true",
                        help="rewrite the table instead of only comparing it")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[2]
    from scry_dosbox_x.mcp import ROSTER

    order = [n for _, names in ROSTER.families for n in names]
    try:
        if args.write:
            changed = write(root, order)
            print(f"rewrote: {', '.join(changed)}" if changed else "the table is as declared")
            return EXIT_PASS
        found = drift(root, order)
    except StandingError as e:
        print(str(e), file=sys.stderr)
        return EXIT_FAIL
    if found:
        print("\n".join([*found, "rewrite: python -m scry_dosbox_x.standing --write"]))
        return EXIT_FAIL
    print("the table agrees with the declarations")
    return EXIT_PASS


if __name__ == "__main__":
    sys.exit(main())
