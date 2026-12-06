# Minesweeper: clear the board without a miss

<!-- demo-motion:begin -->
<p align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="screen.png"><img src="loop.webp" alt="Minesweeper&#x27;s board cleared without a miss: SCRY reads where the mines are, then walks the pointer from cell to cell and opens every safe cell"></picture></p>

1. The title, and the Game menu's Beginner: SCRY starts the board it will read.
2. It reads the 81 bytes that say where the mines are, then clicks a cell they say is safe.
3. The pointer walks from cell to cell, opening the board the memory mapped.
4. Each click waits for the game's own reveal, so none lands on a mine.
5. The last safe cells open, and the game says every safe cell is open.

<!-- moments-ms: 2936,2223,3064,3848,3563 -->
<!-- demo-motion:end -->

`MINES.COM` is a Minesweeper this repository builds, at 800 x 600 in 256 colours. The demo
plays it with the mouse, by the names its screen map gives its buttons: a file that names the
game's controls. Then it reads where the mines are out of the game's memory, and clears every
safe cell without a miss: the program's own arrow crosses the board cell by cell, so the film
shows the hand that plays it. The film is one continuous stretch of the run's own video, with
the game's sound; after it, the demo steps on a mine on purpose, so the explosion can be held
against its reference recording.

<!-- demo-lead:begin mines -->
<p align="center"><a href="./"><picture><source media="(prefers-reduced-motion: reduce)" srcset="screen.png"><img src="loop.webp" alt="Minesweeper's board cleared without a miss: SCRY reads where the mines are, then walks the pointer from cell to cell and opens every safe cell"></picture></a></p>
<p align="center"><em>On Minesweeper's board: SCRY reads where the mines are out of the game's memory and clears every safe cell with the mouse, without a miss.</em></p>

<table align="center">
<tr><th align="left">You ask</th><td>Clear a Minesweeper board without stepping on a mine.</td></tr>
<tr><th align="left">SCRY</th><td>It reads the game's table of mines out of memory, then clicks every safe cell with the mouse, so the whole board opens without a guess.</td></tr>
</table>
<!-- demo-lead:end mines -->

## The program

The game is `mines.asm`, in this folder with the program built from it, its symbol table, its
conf and its screen map. Its header says how to build it and what it logs for a debugger.

To play it yourself: `cd demos/mines && dosbox-x -conf mines.conf`, then type `MINES`.

## Run it

```sh
uv run python demos/mines/demo.py
```

Each line it prints is one call and its check. The window opens behind the others, so the run
does not take your keyboard; `--watch` brings it in front, for when you want to watch it.

- `--binary PATH` (absolute or `~`-led) picks the DOSBox-X to start. Left out, it is
  `DOSBOX_X_BINARY`, else the `dosbox-x` on your `PATH`.
- `--display N` opens the window on that display. Left out, it opens on the main one.
- `--watch` shows the run: the window comes in front and takes your keyboard until the run ends.
- `--transcript PATH` moves the whole transcript; the run's other files go beside it.
- `--update-readme` rewrites this page's generated parts, `TRANSCRIPT.md`, `screen.png`,
  `loop.webp` and `loop.webm`, from a run where every step passed. It needs ffmpeg and
  `img2webp` on your `PATH`.

Exit codes: 0 every step passed, 1 a step failed, 2 a usage error, 3 nothing was demonstrated.
That last one is a server that did not start.

The explosion is recorded from the emulated Sound Blaster and must equal [`boom.wav`](boom.wav)
sample for sample. A change to the game's sound or timing makes that file out of date: the
run's own `run.wav`, beside its transcript, is then the one to copy over it.

The loop is one continuous stretch of the video the session records itself, cut at the moments
the list above names; its sound is the same stretch recorded off the mixer. `loop.webm` carries
both, and the page shows the silent `loop.webp` with the still for a reader who asks for no
motion.

## What SCRY did

SCRY **read where the mines are** straight from the game's memory. With the game's **symbol
map** and [`read_memory`](../../docs/reference/read.md#read_memory), it knew the whole board
before opening a single cell.

Then it **cleared the board with the mouse**.
[`perform`](../../docs/reference/sequences.md#perform) took the pointer from cell to cell, and
each click **waited for the game to confirm** that the cell opened.

The result: **every safe cell open**, without a single guess.

## Try it yourself

<!-- demo-try:begin -->
We wrote this game as a demo to test SCRY with. You will find it
[in the repository](https://github.com/scry-mcp/scry-dosbox-x/tree/main/demos/mines), with its source code, ready to use.
<!-- demo-try:end -->

[Add the server to your client](../../README.md#install) and ask it to start DOSBox-X on `demos/mines/mines.conf` with `MINES.COM` as its program, run to
the program's own `int 3` and load `mines.sym` there. Each of these is a step of
the demo, in the order the demo makes them.

<!-- demo-transcript:begin -->
### 1. Run to a routine by its name

Ask:

> Run the game until it reaches `main_loop`.

Call:

```text
run_to(ref="main_loop", control="retrace", seconds=60)
```

Reply, 2 of 19 fields:

```json
{
  "summary": "run_to main_loop: TARGET at 08DF:00000131, control counted 0",
  "verdict": "TARGET"
}
```

`TARGET` means the run stopped at `main_loop`, where the game goes once its title is drawn. So the screen read next is whole on any computer.

<details><summary>The whole reply</summary>

```json
{
  "summary": "run_to main_loop: TARGET at 08DF:00000131, control counted 0",
  "status": "ok",
  "verdict": "TARGET",
  "target": "08DF:0131",
  "ref": "main_loop",
  "pc": "08DF:00000131",
  "cpu_mode": "real",
  "target_disarmed": true,
  "control_hits": 0,
  "controls": [
    {"ref": "retrace", "at": "08DF:0DFF", "hits_in_run": 0, "removed": true}
  ],
  "frame": 2,
  "regs": {
    "EAX": "0x00000000",
    "EBX": "0x0002010f",
    "ECX": "0x00000148",
    "EDX": "0x00000180",
    "ESI": "0x000017d5",
    "EDI": "0x00001835",
    "EBP": "0x0000091c",
    "ESP": "0x0000fffe",
    "EIP": "0x00000131",
    "CS": "0x08df",
    "DS": "0x08df",
    "ES": "0x08df",
    "FS": "0x0000",
    "GS": "0x0000",
    "SS": "0x08df"
  },
  "watches": [],
  "cause": "run_to's target main_loop at 08DF:00000131",
  "e9": {"lines_total": 1, "truncated": false, "lines": ["Bochs port E9h: TITLE"], "mark": "<volatile>"},
  "stop_seq": 3,
  "instruction": {
    "address": "08DF:00000131",
    "bytes": "E8CB0C",
    "text": "call 0xdff",
    "flow": "call",
    "code_bits": 16,
    "bytes_from": "memory",
    "symbol": "main_loop",
    "delta": 0
  },
  "names": [
    {"field": "given.ref", "number": "0x00008f21", "kind": "symbol", "name": "main_loop"}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

### 2. Read the board out of memory

Ask:

> Read the 81 bytes at `mines`, the game's own table of where the mines are.

Call:

```text
read_memory(ref="mines", length=81)
```

Reply, 2 of 9 fields:

```json
{
  "summary": "read_memory mines: 81 bytes at 08DF:00001030: 00000001000000…",
  "length": 81
}
```

`mines` is a symbol of the build, one byte per cell. Where the mines are is data the server can read and a player cannot.

<details><summary>The whole reply</summary>

```json
{
  "summary": "read_memory mines: 81 bytes at 08DF:00001030: 00000001000000000000000100010000000001000000000000000000000000000000000000000000000000000000000000010000000000000000000100000100... (17 more bytes in `hex`)",
  "status": "ok",
  "ref": "mines",
  "seg_off": "08DF:00001030",
  "length": 81,
  "hex": "000000010000000000000001000100000000010000000000000000000000000000000000000000000000000000000000000100000000000000000001000001000001000000000000010000010000000000",
  "addr": "0x00009e20",
  "names": [
    {"field": "given.ref", "number": "0x00009e20", "kind": "symbol", "name": "mines"}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

### 3. Walk the pointer over the safe cells

Ask:

> Open every safe cell, walking the pointer to each and waiting for the game to log its reveal.

Call:

```text
perform(steps=[{"op": "send_mouse", "x": 328, "y": 204}, "… 10 more"], summaries=true)
```

Reply, 2 of 12 fields:

```json
{
  "summary": "perform: 11 of 11 steps",
  "steps_completed": 11
}
```

Each click waits for the line the game logs when it reveals that cell, so a click that missed fails at once; the pointer's moves are cells it passes.

<details><summary>The whole reply</summary>

```json
{
  "summary": "perform: 11 of 11 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 364,
      "frame_after": 379,
      "reply": {
        "summary": "send_mouse: pointer at 328,204, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 379",
        "status": "ok",
        "stop_seq": 236,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 379,
      "frame_after": 394,
      "reply": {
        "summary": "send_mouse: pointer at 352,204, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 394",
        "status": "ok",
        "stop_seq": 251,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 2,
      "op": "send_mouse",
      "frame_before": 394,
      "frame_after": 419,
      "reply": {
        "summary": "send_mouse: pointer at 352,204, program's own pointer not read; reaction seen, 25 frames to frame 419",
        "status": "ok",
        "stop_seq": 276,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 3,
      "op": "send_mouse",
      "frame_before": 419,
      "frame_after": 434,
      "reply": {
        "summary": "send_mouse: pointer at 376,204, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 434",
        "status": "ok",
        "stop_seq": 291,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 4,
      "op": "send_mouse",
      "frame_before": 434,
      "frame_after": 449,
      "reply": {
        "summary": "send_mouse: pointer at 400,204, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 449",
        "status": "ok",
        "stop_seq": 306,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 5,
      "op": "send_mouse",
      "frame_before": 449,
      "frame_after": 474,
      "reply": {
        "summary": "send_mouse: pointer at 400,204, program's own pointer not read; reaction seen, 25 frames to frame 474",
        "status": "ok",
        "stop_seq": 331,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 6,
      "op": "send_mouse",
      "frame_before": 474,
      "frame_after": 499,
      "reply": {
        "summary": "send_mouse: pointer at 424,204, program's own pointer not read; reaction seen, 25 frames to frame 499",
        "status": "ok",
        "stop_seq": 356,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 7,
      "op": "send_mouse",
      "frame_before": 499,
      "frame_after": 524,
      "reply": {
        "summary": "send_mouse: pointer at 448,204, program's own pointer not read; reaction seen, 25 frames to frame 524",
        "status": "ok",
        "stop_seq": 381,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 8,
      "op": "send_mouse",
      "frame_before": 524,
      "frame_after": 539,
      "reply": {
        "summary": "send_mouse: pointer at 412,216, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 539",
        "status": "ok",
        "stop_seq": 396,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 9,
      "op": "send_mouse",
      "frame_before": 539,
      "frame_after": 554,
      "reply": {
        "summary": "send_mouse: pointer at 376,228, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 554",
        "status": "ok",
        "stop_seq": 411,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 10,
      "op": "send_mouse",
      "reply": {
        "summary": "send_mouse: pointer at 376,228, program's own pointer not read; reaction seen, 25 frames to frame 579",
        "status": "ok",
        "x": 376,
        "y": 228,
        "units": "screen",
        "button": "left",
        "action": "click",
        "route": "guest",
        "pointer": {
          "screen": {"x": 376, "y": 228, "width": 800, "height": 600},
          "mouse": {"x": 376, "y": 228, "max_x": 799, "max_y": 599},
          "buttons": [],
          "bios_mode": "0x6b",
          "vbe_mode": "0x103"
        },
        "driver_arrived": true,
        "polls": 25,
        "pc": "08DF:00000E08",
        "cpu_mode": "real",
        "stop_seq": 436,
        "frame": 579,
        "instruction": {
          "address": "08DF:00000E08",
          "bytes": "A808",
          "text": "test al, 8",
          "flow": "sequential",
          "code_bits": 16,
          "bytes_from": "memory",
          "symbol": "retrace",
          "delta": 9
        },
        "regs": {
          "EAX": "0x00000004",
          "EBX": "0x00000000",
          "ECX": "0x00000000",
          "EDX": "0x000003da",
          "ESI": "0x000017d5",
          "EDI": "0x000013f0",
          "EBP": "0x0000091c",
          "ESP": "0x0000fffc",
          "EIP": "0x00000e08",
          "CS": "0x08df",
          "DS": "0x08df",
          "ES": "0x08df",
          "FS": "0x0000",
          "GS": "0x0000",
          "SS": "0x08df"
        },
        "watches": [],
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told",
        "e9": {
          "lines_total": 1,
          "truncated": false,
          "lines": ["Bochs port E9h: REVEAL 1 3 1"],
          "mark": "<volatile>"
        },
        "motion": true,
        "verify": {
          "checked": true,
          "seen": true,
          "expected": "REVEAL 1 3 ",
          "verdict": "TARGET",
          "line": "Bochs port E9h: REVEAL 1 3 1",
          "seen_before_waiting": true,
          "lines_before": 0,
          "waited_s": "<volatile>",
          "lines_total": 1
        },
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 554,
      "frame_after": 579
    }
  ],
  "steps_total": 11,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 222,
    "stop_seq_last": 436,
    "surveyed": 11,
    "by_cause": {
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 11
    },
    "unaccounted": 204
  },
  "steps_completed": 11,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

### 4. Compare a sound with its reference

Ask:

> Compare the explosion you recorded with `boom.wav`, sample by sample.

Call:

```text
audio_compare(method="diff", a="./tmp/demos/mines/run.wav", b="./demos/mines/boom.wav", align=false)
```

Reply, 2 of 12 fields:

```json
{
  "summary": "audio_compare diff: exact, equal, envelope 1.0",
  "exact": true
}
```

`exact` is true only when every sample is equal. The recording comes from the emulated Sound Blaster's digital output, not from the speakers.

<details><summary>The whole reply</summary>

```json
{
  "summary": "audio_compare diff: exact, equal, envelope 1.0",
  "status": "ok",
  "exact": true,
  "snr_db": {
    "available": false,
    "why": "the two are equal after alignment: there is no error to measure the signal against"
  },
  "class": "exact",
  "envelope_correlation": 1.0,
  "onset_delta_ms": 0.0,
  "length_delta_samples": 0,
  "aligned_by_samples": 0,
  "a": "<volatile>",
  "b": "./demos/mines/boom.wav",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>
<!-- demo-transcript:end -->

<details><summary>The whole demo as one prompt</summary>

1. Start DOSBox-X windowed on `demos/mines/mines.conf` with `MINES.COM` as its program,
   recording its own video, stopping at the program's own `int 3`, with the log in a file.
2. Run to that `int 3`, load `mines.sym` at the segment it stopped in, and load the screen map
   `mines-screen-map.json` beside the conf.
3. Run to `main_loop`, tell me which screen this is, and start recording the mixer's sound.
   Hold the title a moment, click its start, and run to `main_loop`.
4. Walk the pointer to the Game menu and click it; run to `main_loop` and check it is the menu.
   Walk the pointer to Beginner, click it and run to `main_loop`.
5. Read the board's size, where its mines are and the pixel of its top-left corner, all by
   symbol, and hold the board a moment.
6. Walk the pointer to the first cell the mines say is safe, click it, and run to `main_loop`.
   Then walk the pointer cell by cell over the rest of the safe cells, waiting for each reveal,
   and run to `main_loop`; the game logs WIN. Stop recording the sound; the film is this whole
   stretch.
7. Move the pointer off the board, tell me which screen this is, show it to me and run 240
   frames.
8. Click OK, run to `main_loop`, read the new board's mines and click on the first one until
   the game logs BOOM.
9. Record 45 frames of sound from there, measure them and compare them with `boom.wav` without
   aligning.
10. Move the pointer away, tell me which screen this is, and close.

</details>

## Tools this demo uses

| Group | Tools |
|---|---|
| [Session](../../docs/reference/session.md) | `start`, `close` |
| [Run](../../docs/reference/run.md) | `resume`, `run_to`, `run_for` |
| [Symbols](../../docs/reference/symbols.md) | `symbols_load` |
| [Read](../../docs/reference/read.md) | `screen_map_write`, `screen_map_find`, `read_memory` |
| [Input](../../docs/reference/input.md) | `send_mouse` |
| [Sequences](../../docs/reference/sequences.md) | `perform` |
| [Machine](../../docs/reference/machine.md) | `log` |
| [Files](../../docs/reference/files.md) | `audio_compare` |
| [Screen](../../docs/reference/screen.md) | `screen_view` |
| [Captures](../../docs/reference/captures.md) | `audio_record` |
| [Write](../../docs/reference/write.md) | `debug` |

Each group is a page of the reference. Some of the names need a word:

- Run: the tools that let the program run and stop it again.
- Sequences: the tools that run several calls as one.
- Machine: the program's log and the map of what DOS loaded.
- Symbols: the tool that loads a symbol table.
- Write: the debugger's own commands, which start and stop the mixer's recording here.

## The transcript

[TRANSCRIPT.md](TRANSCRIPT.md) has every call of the run with its reply. Process ids, ports,
wall-clock times and temporary paths read `<volatile>` there, because they change from run to
run.
