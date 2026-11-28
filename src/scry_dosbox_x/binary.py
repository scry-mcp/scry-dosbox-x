from __future__ import annotations

import os
from pathlib import Path

from scry_core import binaries
from scry_core import overlay as ov
from scry_core.reply_contract import Invalid

#: `ps` shows this name when `start` gets no `binary`.
LADDER = binaries.Ladder(product="DOSBox-X", executable="dosbox-x", variable="DOSBOX_X_BINARY")
EXECUTABLE_NAME, VARIABLE = LADDER.executable, LADDER.variable
Resolved = binaries.Resolved
resolve = LADDER.resolve
facts = binaries.facts
VERSION_TIMEOUT_S = binaries.VERSION_TIMEOUT_S


def canary_for(binary: str = "") -> list[str] | None:
    """Argv of a headless DOSBox-X that exits by itself; None if unresolved."""
    try:
        found = resolve(binary).path
    except Invalid:
        return None
    return [found, "-defaultconf", "-fastlaunch", NO_FOLDER_PROMPT, "-set",
            "sdl videodriver=dummy", "-exit"]


#: On every launch: else a macOS build asks for its folder in a dialog SIGTERM cannot end.
NO_FOLDER_PROMPT = "-nopromptfolder"

# Compiled only under `C_HEAVY_DEBUG`. Read from bytes: an unknown command poisons input.
HEAVY_DEBUG_MARK = b"LOGS/LOGL/LOGC [num]"
# Compiled only with `C_DEBUG`; `-helpdebug` would list `-break-start` regardless.
DEBUGGER_MARK = b"Debugger command not recognized"
#: Commands a build may lack, found as the parser's NUL-bounded literals, not the help text's.
COMMANDS = ("RUNSTATE", "STEPIN", "SAVESTATE", "LOADSTATE", "PRESENCE", "VGAMEMDUMP", "BPIF",
            "CAPTURE", "TAP", "PORTINFO", "DOSTRACE", "PIC", "A20", "MEMDUMPLIN")
#: The commands this build adds to DOSBox-X's debugger.
OURS = frozenset({"RUNSTATE", "SAVESTATE", "LOADSTATE", "PRESENCE", "VGAMEMDUMP", "BPIF",
                  "CAPTURE", "TAP", "PORTINFO", "DOSTRACE", "MEMDUMPLIN"})
#: What each command gives, as REFERENCE.md's table says it.
GIVES = {
    "RUNSTATE": "Whether the program is stopped, and the frame count behind each stop's `frame` "
                "and `perform`'s `until_frame`",
    "STEPIN": "One instruction run",
    "SAVESTATE": "A saved state",
    "PRESENCE": "The orange edge, the pointer and the recording mark",
    "BPIF": "A stop on a register condition",
    "VGAMEMDUMP": "Video memory as the card holds it",
    "CAPTURE": "A sound or video capture between stops",
    "TAP": "Reads and writes logged without stopping",
    "PORTINFO": "Which accesses of a port reach a device",
    "DOSTRACE": "Every INT 21h, into a file",
    "PIC": "The interrupt controllers, the A20 line",
    "MEMDUMPLIN": "Memory by linear address",
}
#: Bare names a release also carries for something else: found by a literal only the command has.
USAGE_MARKS = {name: b"\0DEBUG: " + name.encode() + b" usage: " for name in ("CAPTURE", "TAP")}
USAGE_MARKS |= {"PIC": b"\0MASKIRQ\0", "A20": b"A20 gate is %s"}
#: The debugger with no screen, which needs no terminal or console.
HEADLESS_MARK = b"\0debugger headless\0"


def command_mark(name: str) -> bytes:
    return USAGE_MARKS.get(name, b"\0" + name.encode() + b"\0")


MARKS = (HEAVY_DEBUG_MARK, DEBUGGER_MARK, HEADLESS_MARK,
         *(command_mark(n) for n in COMMANDS))


_marks_seen: dict[tuple[str, int, int], frozenset[bytes]] = {}


def launched(path: str) -> str:
    """The program `path` runs: the file itself, or what a launcher script execs. A `.app` carries
    one, and the marks are in the program, never in the script that starts it."""
    real = os.path.realpath(path)
    if os.path.isdir(real):
        inside = Path(real, "Contents", "MacOS")
        entries = sorted(p for p in inside.iterdir() if p.is_file()) if inside.is_dir() else []
        return launched(str(entries[0])) if len(entries) == 1 else real
    try:
        data = Path(real).read_bytes()[:4096]
    except OSError:
        return real
    if not data.startswith(b"#!"):
        return real
    for line in data.decode("utf-8", "replace").splitlines():
        words = line.split()
        if len(words) >= 2 and words[0] == "exec":
            target = os.path.expanduser(words[1].strip("'\""))
            if os.path.isfile(target):
                return os.path.realpath(target)
    return real


def _carries(binary: str, mark: bytes, what: str) -> bool:
    """Whether the build holds `mark`; all marks are read in one pass, cached by path and stat."""
    real = launched(binary)
    try:
        st = os.stat(real)
        key = (real, st.st_size, st.st_mtime_ns)
        if key not in _marks_seen:
            data = Path(real).read_bytes()
            _marks_seen[key] = frozenset(m for m in MARKS if m in data)
    except OSError as exc:
        raise Invalid("host_failed", f"{real} could not be read to see whether it carries "
                      f"{what}: {exc!r}") from None
    return mark in _marks_seen[key]


def heavy_debug(binary: str) -> bool:
    return _carries(binary, HEAVY_DEBUG_MARK, "the CPU log")


def debugger(binary: str) -> bool:
    return _carries(binary, DEBUGGER_MARK, "the debugger")


def debugger_headless(binary: str) -> bool:
    return _carries(binary, HEADLESS_MARK, "`debugger headless`")


def debugger_commands(binary: str) -> list[str]:
    """Which of `COMMANDS` the build's debugger parses, in `COMMANDS`' order."""
    return [name for name in COMMANDS
            if _carries(binary, command_mark(name), f"the `{name}` command")]


def presence_layers(found: list[str]) -> list[ov.Layer]:
    """The layers of `overlay` a build with the `PRESENCE` command draws; none without it."""
    if "PRESENCE" not in found:
        return []
    return list(ov.LAYERS)


def debugger_commands_missing(found: list[str]) -> list[dict[str, object]]:
    """Each of `COMMANDS` not in `found`, with the tools it takes away."""
    # `standing` reads this module.
    from scry_dosbox_x import standing
    needed = standing.needed_by()
    return [{"command": name, "disables": list(needed[name])}
            for name in COMMANDS if name not in found]
