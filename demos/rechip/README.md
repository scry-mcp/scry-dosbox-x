# ReChip!: control the application from the MCP with screen maps

<!-- demo-motion:begin -->
<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="screen.png"><img src="loop.webp" alt="SCRY opening PopCorn in ReChip! with the mouse and switching the crossfader between the original MIDI and the AY chip through a sixteen-second stretch, the song playing throughout"></picture></p>

1. The original MIDI plays for four seconds.
2. The pointer snaps the crossfader to AY: the chip's conversion, alone.
3. It snaps back to MIDI: the original, still in step with the pattern.
4. AY again: the pointer snaps to the chip, and its conversion plays.
5. The AY conversion carries the melody, uncut, to the end of the film.

<!-- moments-ms: 3997,1999,1999,3997,3997 -->
<!-- demo-motion:end -->

*ReChip!*, a 32-bit DOS program, converts music for vintage sound chips and plays it in a live
tracker. This demo drives it with the mouse: the pointer opens `POPCORN.MID` through the
program's own File dialog, then crosses the screen and snaps the crossfader between the original
MIDI and its AY conversion while the song plays. The loop is one continuous shot of that run,
with its sound, and the program's own pointer is seen travelling from control to control.

<!-- demo-lead:begin rechip -->
<p align="center"><a href="./"><picture><source media="(prefers-reduced-motion: reduce)" srcset="screen.png"><img src="loop.webp" alt="SCRY opening PopCorn in ReChip! with the mouse and switching the crossfader between the original MIDI and the AY chip through a sixteen-second stretch, the song playing throughout"></picture></a></p>
<p align="center"><em>On ReChip!'s tracker: SCRY opens PopCorn with the mouse and snaps the crossfader between the original MIDI and the AY conversion while the song plays.</em></p>

<table align="center">
<tr><th align="left">You ask</th><td>Use the mouse to open PopCorn.mid and switch between the MIDI and the AY a few times to hear the conversion.</td></tr>
<tr><th align="left">SCRY</th><td>It opens the song and uses the interface's screen maps to find the controls, so it moves through the interface with ease.</td></tr>
</table>
<!-- demo-lead:end rechip -->

## The program

ReChip! is not distributed with this repository. The demo needs a directory with the DEV build
`build/RECHIPD.EXE`, its symbol table `build/RECHIPD.SYM` and the DOSBox-X conf `build/mcp.conf`.
The DEV build writes its log to the `0xE9` port, which is what the checks read, and its symbols
name the tracker's own pointer, which is what a mouse move is judged against.

Its `.scry/start/dev.json` is a start profile: a saved set of `start` arguments. The demo starts
the program with no song (`RECHIPD.EXE -a`), so the song only comes in through the program's own
File dialog.

## Run it

```sh
uv run python demos/rechip/demo.py --cwd /path/to/rechip
```

Each line it prints is one call and its check. The window opens behind the others, so the run
does not take your keyboard; `--watch` brings it in front, for when you want to watch it.

- `--cwd PATH` (absolute or `~`-led) is the directory holding the program's build.
- `--binary PATH` (absolute or `~`-led) picks the DOSBox-X to start. Left out, it is
  `DOSBOX_X_BINARY`, else the `dosbox-x` on your `PATH`.
- `--display N` opens the window on that display. Left out, it opens on the main one.
- `--watch` shows the run: the window comes in front and takes your keyboard until the run ends.
- `--transcript PATH` moves the whole transcript; the run's other files go beside it.
- `--update-readme` rewrites this page's generated parts, `TRANSCRIPT.md`, `screen.png`,
  `loop.webp` and, because the demo names its sound, `loop.webm`, from a run where every step
  passed. It needs ffmpeg and `img2webp` on your `PATH`.

Exit codes: 0 every step passed, 1 a step failed, 2 a usage error, 3 nothing was demonstrated.
That last one is a copy without its start profile or its build, a relative path or a server that
did not start.

The mouse calls aim at the tracker's controls by name, from the screen map the demo carries. The
map also says where the program keeps its own pointer, so a move is judged by that pointer: the
emulator's driver and the program's pointer can disagree, and only the second one is what the
tracker reads.

## What SCRY did

This is a test of SCRY on **a program we are developing now**. As we go, we **generate the
screen maps and the information SCRY needs**, which makes testing easier and helps it understand
the application.

SCRY **opened *PopCorn* in ReChip!** and, while the song played, switched several times between
the original MIDI and its **conversion for the AY sound chip**, so that both can be heard and
compared.

It did all of it with the mouse. SCRY's **screen map**
([`screen_map_write`](../../docs/reference/read.md#screen_map_write)) gives a name to each
control of the program, and [`send_mouse`](../../docs/reference/input.md#send_mouse) clicks on
the one it is asked for.

ReChip! writes a **log** of what it is doing. SCRY reads it
([`log_wait`](../../docs/reference/machine.md#log_wait)) to know that the song has opened and is
playing before it carries on.

## Try it yourself

<!-- demo-try:begin -->
You can try it with [ReChip!](https://github.com/MS-DOS-Club/rechip), which has a free demo for MS-DOS.
<!-- demo-try:end -->

[Add the server to your client](../../README.md#install) and open it in your copy of the program. Each of these is a step of
the demo, in the order the demo makes them.

<!-- demo-transcript:begin -->
### 1. Open PopCorn with the mouse

Ask:

> Open ReChip and play PopCorn for ten seconds.

Call:

```text
log_wait(pattern="open file=.*POPCORN\\.MID", channel="guest", seconds=120)
```

Reply, 2 of 13 fields:

```json
{
  "verdict": "TARGET",
  "pattern": "open file=.*POPCORN\\.MID"
}
```

The pointer double-clicks the song in the program's own file dialog, and the program answers with the line it opened: the line names `POPCORN.MID`.

<details><summary>The whole reply</summary>

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "pattern": "open file=.*POPCORN\\.MID",
  "channel": "guest",
  "line": "<volatile>",
  "already": "<volatile>",
  "lines_total": "<volatile>",
  "lines_before": "<volatile>",
  "arrived_during": "<volatile>",
  "waited_s": "<volatile>",
  "lines_examined": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

### 2. Switch to the AY chip with the mouse

Ask:

> Switch the crossfader to the AY chip.

Call:

```text
send_mouse(target="ay", button="left", expect="ACT   \\. fader=100%", seconds=10)
```

Reply, 2 of 26 fields:

```json
{
  "target": "ay",
  "arrived": true
}
```

The map names the crossfader's AY snap. The program logs `fader=100%` at the click, so the step proves the switch in the program's own words.

<details><summary>The whole reply</summary>

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 976,
  "y": 39,
  "units": "screen",
  "button": "left",
  "action": "click",
  "route": "guest",
  "pointer": {
    "screen": "<volatile>",
    "mouse": "<volatile>",
    "buttons": [],
    "bios_mode": "0x6d",
    "vbe_mode": "0x105",
    "program": {"x": 976, "y": 39, "corrections": "<volatile>"}
  },
  "arrived": true,
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "stop_seq": "<volatile>",
  "frame": "<volatile>",
  "instruction": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "motion": true,
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "ACT   \\. fader=100%",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "ay",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

### 3. Switch back to the MIDI with the mouse

Ask:

> Switch the crossfader back to the MIDI.

Call:

```text
send_mouse(target="mid", button="left", expect="ACT   \\. fader=0%", seconds=10)
```

Reply, 2 of 26 fields:

```json
{
  "target": "mid",
  "arrived": true
}
```

The same map control, the other snap: the program logs `fader=0%` at the click, so the switch is the program's own report, not the pointer's.

<details><summary>The whole reply</summary>

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 808,
  "y": 39,
  "units": "screen",
  "button": "left",
  "action": "click",
  "route": "guest",
  "pointer": {
    "screen": "<volatile>",
    "mouse": "<volatile>",
    "buttons": [],
    "bios_mode": "0x6d",
    "vbe_mode": "0x105",
    "program": {"x": 808, "y": 39, "corrections": "<volatile>"}
  },
  "arrived": true,
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "stop_seq": "<volatile>",
  "frame": "<volatile>",
  "instruction": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "motion": true,
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "ACT   \\. fader=0%",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "mid",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>
<!-- demo-transcript:end -->

<details><summary>The whole demo as one prompt</summary>

1. Start from the start profile `.scry/start/dev.json` of the copy, with a window, on the
   normal core, with the symbols `build/RECHIPD.SYM`, the program `RECHIPD.EXE -a`, and record
   the session's video.
2. Run it; wait for its idle loop, then stop in the program, load
   `demos/rechip/rechip-screen-map.json`, and identify its screen.
3. Open the program's own file dialog with the mouse, walk up to the root of `C:` and into
   `MIDI`, and open `AXELF.MID` first: the soundbank loads, so PopCorn's load bar is never
   filmed.
4. Open the dialog again and open `POPCORN.MID`; wait for the program to log the open, then for
   its report that the song sounds.
5. Rewind to the first row, start the WAV capture, and run the film: four seconds of MIDI, snap
   the crossfader to AY for two, back to MIDI for two, and back to AY for the last eight, reading
   the program's own `fader=` report after each snap.
6. Stop the capture, then pause, rewind, play long enough to fill the bar, pause and rewind
   again, park the pointer, and take the picture; close.

</details>

## Tools this demo uses

| Group | Tools |
|---|---|
| [Session](../../docs/reference/session.md) | `start`, `close` |
| [Run](../../docs/reference/run.md) | `resume`, `stop`, `run_for`, `screen_wait` |
| [Machine](../../docs/reference/machine.md) | `log_wait`, `log` |
| [Input](../../docs/reference/input.md) | `send_mouse` |
| [Read](../../docs/reference/read.md) | `screen_map_write`, `screen_map_find` |
| [Sequences](../../docs/reference/sequences.md) | `perform` |
| [Write](../../docs/reference/write.md) | `debug` |
| [Screen](../../docs/reference/screen.md) | `screen_view` |

Each group is a page of the reference. Some of the names need a word:

- Run: the tools that let the program run and stop it again.
- Machine: the program's log and the map of what DOS loaded.

## The transcript

[TRANSCRIPT.md](TRANSCRIPT.md) has every call of the run with its reply. The paths of your
copy read `<host>` there, because they are your computer's.
