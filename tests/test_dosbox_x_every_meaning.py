"""What `start` learns of the machine, and every meaning a port then has on it."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest
from dosbox_x_server_support import FakeSession, clean_session  # noqa: F401

from scry_dosbox_x import disasm, lifecycle, line_notes, naming, server
from scry_dosbox_x import launch as dlaunch
from scry_dosbox_x import session as ds
from scry_dosbox_x import state as dstate

#: The devices that are never ruled out.
PLAIN = {"motherboard", "video", "gameport", "serial"}


class Machine(FakeSession):
    """A debugger whose `PORTINFO` answers for the ports in `there`, on a `machine` it names."""

    def __init__(self, there: set[int], machine: str = "VGA S3 Trio") -> None:
        super().__init__()
        self.there, self.machine = there, machine
        self.argv = ["dosbox-x"]

    def exec(self, command: str, seconds: float | None = None) -> tuple[bool, list[str]]:
        self.executed.append(command)
        if command == "EMU MACHINE":
            return True, ["Emulator machine:", f"Machine: {self.machine}"]
        port = int(command.split()[1], 16)
        hit = int(port in self.there)
        return True, [f"DEBUG: PORTINFO {port:04X} R1={hit} R2=0 R4=0 W1=0 W2=0 W4=0"]


def learnt(tmp_path: Path, there: set[int], conf: str = "", machine: str = "VGA S3 Trio",
           flags: list[str] | None = None
           ) -> tuple[tuple[str, ...], frozenset[str] | None, frozenset[int]]:
    path = None
    if conf:
        path = tmp_path / "m.conf"
        path.write_text(conf)
    launch = dlaunch.Launch(conf=path, cwd=tmp_path, seconds=60, flags=list(flags or []))
    return lifecycle.this_machine(Machine(there, machine), launch)  # type: ignore[arg-type]


def devices(tmp_path: Path, there: set[int], conf: str = "", **more: Any) -> set[str]:
    installed = learnt(tmp_path, there, conf, **more)[1]
    assert installed is not None
    return set(installed)


@pytest.mark.parametrize("there, expected", [
    (set(), set()),
    ({0x22C, 0x38A, 0x342, 0x330, 0x378, 0x1F0, 0xC1},
     {"sblaster", "adlib", "gus", "mpu401", "parallel", "disk", "tandysound"}),
    # LPT2 or LPT3 alone, then each disk controller alone
    ({0x278, 0x170}, {"parallel", "disk"}),
    ({0x3BC, 0x168}, {"parallel", "disk"}),
    ({0x1E8}, {"disk"}),
    ({0x3F2}, {"disk"}),
])
def test_a_device_is_installed_when_one_of_its_signature_ports_answers(
        tmp_path: Path, there: set[int], expected: set[str]) -> None:
    assert devices(tmp_path, there) == PLAIN | expected


@pytest.mark.parametrize("conf, there", [
    ("[sblaster]\nsbbase=240\n", {0x24C}),
    ("[sblaster]\nsbbase=d4\n", {0x24C}),       # DOSBox-X's PC-98 spelling of 240
])
def test_a_moved_sound_blaster_is_found_at_its_base_and_is_no_gus(
        tmp_path: Path, conf: str, there: set[int]) -> None:
    assert devices(tmp_path, there, conf) == PLAIN | {"sblaster"}
    assert devices(tmp_path, set(), conf) == PLAIN, "a silent base is an absent card"


def test_a_base_a_flag_sets_counts_as_the_confs_does(tmp_path: Path) -> None:
    got = devices(tmp_path, {0x26C}, flags=["-set", "sblaster sbbase=260"])
    assert got == PLAIN | {"sblaster"}


@pytest.mark.parametrize("sbtype, expected", [("", {"gus", "sblaster"}),
                                              ("sbtype=none\n", {"gus"})])
def test_a_gus_on_the_sound_blasters_window_is_not_evidence_of_one(
        tmp_path: Path, sbtype: str, expected: set[str]) -> None:
    """Its ports cover the DSP's, so only the conf saying `none` rules the card out."""
    conf = f"[sblaster]\n{sbtype}[gus]\ngus=true\ngusbase=220\n"
    assert devices(tmp_path, {0x22C, 0x322}, conf) == PLAIN | expected


def test_a_gus_elsewhere_leaves_the_sound_blasters_own_port_to_decide(tmp_path: Path) -> None:
    assert devices(tmp_path, {0x342}) == PLAIN | {"gus"}


@pytest.mark.parametrize("conf, device", [
    ("[sblaster]\nsbbase=230\n", "sblaster"),
    ("[sblaster2]\nsbtype=sb16\n", "sblaster"),
    ("[gus]\ngusbase=junk\n", "gus"),
    ("[gus]\ngusbase=270\n", "gus"),
    ("[parallel]\nparallel1=printer base:300\n", "parallel"),
    ("[ide, primary]\nio=1e0\n", "disk"),
    ("[fdc, primary]\nio=370\n", "disk"),
])
def test_what_the_ports_cannot_settle_counts_as_possibly_there(
        tmp_path: Path, conf: str, device: str) -> None:
    assert device in devices(tmp_path, set(), conf)


def test_a_moved_mpu401_is_found_at_the_base_the_conf_states(tmp_path: Path) -> None:
    assert "mpu401" in devices(tmp_path, {0x300}, "[midi]\nmpubase=300\n")
    assert "mpu401" in devices(tmp_path, {0x330}, "[midi]\nmpubase=0\n")


def test_a_tandy_takes_its_own_scope_first(tmp_path: Path) -> None:
    assert learnt(tmp_path, set(), machine="Tandy")[0] == ("tandy", "ibm-pc")
    assert learnt(tmp_path, set())[0] == ("ibm-pc",)


@pytest.mark.parametrize("machine", ["PC-98", "FM Towns"])
def test_a_machine_that_is_no_pc_knows_no_device(tmp_path: Path, machine: str) -> None:
    assert learnt(tmp_path, set(), machine=machine)[1] is None


def test_a_build_without_portinfo_or_an_unread_answer_knows_nothing(tmp_path: Path) -> None:
    launch = dlaunch.Launch(conf=None, cwd=tmp_path, seconds=60)
    without = Machine(set())
    without.commands = frozenset()
    assert lifecycle.this_machine(without, launch) == (("ibm-pc",), None, frozenset())  # type: ignore[arg-type]
    assert without.executed == ["EMU MACHINE"]
    class Mute(Machine):
        def exec(self, command: str, seconds: float | None = None) -> tuple[bool, list[str]]:
            answered = super().exec(command)
            return answered if command == "EMU MACHINE" else (True, ["DEBUG: what?"])

    assert lifecycle.this_machine(Mute(set()), launch) == (("ibm-pc",), None, frozenset())  # type: ignore[arg-type]


def test_an_unread_machine_type_knows_no_device(tmp_path: Path) -> None:
    """The signatures are a PC's: nothing says they are this machine's."""
    class Untyped(Machine):
        def exec(self, command: str, seconds: float | None = None) -> tuple[bool, list[str]]:
            return (True, ["?"]) if command == "EMU MACHINE" else super().exec(command)

    launch = dlaunch.Launch(conf=None, cwd=tmp_path, seconds=60)
    got = lifecycle.this_machine(Untyped({0x22C}), launch)  # type: ignore[arg-type]
    assert got == (("ibm-pc",), None, frozenset())


def note(text: str, operands: str) -> str:
    insn = disasm.Insn(0, b"\x90", text, operands, "sequential")
    made = line_notes.of_insn(insn)
    assert made is not None
    return made.text


def test_the_keyboard_controller_is_named_from_a_range_entry() -> None:
    said = note("in", "al, 0x60")
    assert said == "keyboard controller (0x60)", said


def test_the_installed_card_is_named_alone_and_without_it_the_note_says_ambiguous() -> None:
    dstate.STATE.installed = frozenset(PLAIN | {"sblaster"})
    dstate.STATE.answering = frozenset({0x22C})
    alone = note("out", "0x22c, al")
    assert "Sound Blaster" in alone and "ambiguous" not in alone, alone
    dstate.STATE.installed = frozenset(PLAIN)
    assert note("out", "0x22c, al").startswith("ambiguous: ")
    dstate.STATE.installed = None
    assert note("out", "0x22c, al").startswith("ambiguous: ")


def test_a_silent_port_in_an_installed_devices_range_keeps_every_candidate() -> None:
    """0x22 is a chipset's index as well as an address in the PIC's documented range."""
    dstate.STATE.installed = frozenset(PLAIN)
    silent = note("out", "0x22, al")
    assert silent.startswith("ambiguous: ") and "chip set" in silent, silent
    named = naming.NAMER.arguments("port", {"method": "write", "port": 0x22})["port"]
    assert len(named.candidates) > 1, named
    dstate.STATE.answering = frozenset({0x22})
    assert note("out", "0x22, al") == "PIC 1 (8259A) (0x22)"


def test_start_asks_only_the_ports_an_installed_device_would_settle(tmp_path: Path) -> None:
    asked = Machine({0x22, 0x60, 0x22C})
    launch = dlaunch.Launch(conf=None, cwd=tmp_path, seconds=60)
    answering = lifecycle.this_machine(asked, launch)[2]  # type: ignore[arg-type]
    assert {0x22, 0x22C} <= answering and 0x23 not in answering
    assert "PORTINFO 23" in asked.executed, "a silent one was asked too"
    assert len(asked.executed) < 400, len(asked.executed)


def test_a_tandy_port_is_the_tandys_meaning() -> None:
    pc = note("out", "0xc0, al")
    dstate.STATE.scopes = ("tandy", "ibm-pc")
    tandy = note("out", "0xc0, al")
    assert tandy != pc and "sound" in tandy.lower(), (pc, tandy)


def test_the_port_tool_names_every_candidate_the_machine_leaves() -> None:
    given = {"method": "write", "port": 0x22C}
    dstate.STATE.installed = None
    named = naming.NAMER.arguments("port", given)["port"]
    assert len(named.candidates) > 1 and named.number == "0x022C", named
    dstate.STATE.installed = frozenset(PLAIN | {"sblaster"})
    dstate.STATE.answering = frozenset({0x22C})
    assert naming.NAMER.arguments("port", given)["port"].candidates == ()


def test_a_sessions_end_forgets_its_machine() -> None:
    dstate.STATE.scopes, dstate.STATE.installed = ("tandy", "ibm-pc"), frozenset()
    dstate.STATE.answering = frozenset({0x22})
    dstate.STATE.clear_running_state()
    held = vars(dstate.STATE)      # read past the types the line above narrowed
    assert (held["scopes"], held["installed"], held["answering"]) == (
        ("ibm-pc",), None, frozenset())


def test_start_keeps_what_it_learnt_of_the_machine(tmp_path: Path,
                                                    monkeypatch: pytest.MonkeyPatch) -> None:
    conf = tmp_path / "g.conf"
    conf.write_text("[dosbox]\n")
    def booted(launch: dlaunch.Launch) -> Machine:
        made = Machine({0x22C}, "Tandy")
        made.launch = launch  # type: ignore[assignment]
        return made

    monkeypatch.setattr(ds, "Session", booted)
    got = server.start(conf=str(conf), cwd=str(tmp_path), shared=False)
    assert got["status"] == "ok", got
    assert dstate.STATE.scopes == ("tandy", "ibm-pc")
    assert dstate.STATE.installed == frozenset(PLAIN | {"sblaster"})
    assert dstate.STATE.answering == frozenset({0x22C})
