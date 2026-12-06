Every call of the run with its reply, in order: 31 calls. `<volatile>` stands for a value that changes from run to run, and `<host>` for one this host decides.

**1. `start`**: OK start: DOSBox-X in a window, parked at the debugger before DOS boots

<details><summary>call and reply</summary>

```json
{
  "shared": true,
  "background": true,
  "display": "<host>",
  "capture_video": true,
  "captures_dir": "<host>",
  "conf": "./demos/dpaint_maps/dpaint-maps.conf",
  "session_seconds": 900,
  "program": "DP.EXE k",
  "logfile": "./tmp/demos/dpaint_maps/dpaint-maps-e9.log",
  "state_dir": "./tmp/demos/dpaint_maps/dpaint-maps-states",
  "cwd": "<host>"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "pid": "<volatile>",
  "cwd": "~/.local/share/scry-bench/deluxe-paint/dpaint2",
  "conf": "./demos/dpaint_maps/dpaint-maps.conf",
  "conf_digest": "daae6ab9a0232442",
  "watched": true,
  "bound_s": 900,
  "elapsed_s": "<volatile>",
  "captures": "./tmp/demos/dpaint_maps/video",
  "state_dir": "./tmp/demos/dpaint_maps/dpaint-maps-states",
  "shared": true,
  "ready_after_s": "<volatile>",
  "argv": "<volatile>",
  "binary": "<volatile>",
  "binary_origin": "<volatile>",
  "version": "<volatile>",
  "debugger_commands": ["A20", "BPIF", "CAPTURE", "DOSTRACE", "LOADSTATE", "MEMDUMPLIN", "PIC", "PORTINFO", "PRESENCE", "RUNSTATE", "SAVESTATE", "STEPIN", "TAP", "VGAMEMDUMP"],
  "stub": "./src/scry_dosbox_x/guest/SCRY.COM",
  "input_port": "<volatile>",
  "background": true,
  "presence": true,
  "overlay": {"layers": ["edge", "pointer", "record"]},
  "window": "<volatile>",
  "logfile": "./tmp/demos/dpaint_maps/dpaint-maps-e9.log",
  "declarations": {
    "rearm": {"rearmed": [], "stale": [], "unresolved": [], "ambiguous": [], "unarmable": []}
  },
  "kept": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**2. `screen_map_write`**: OK map: 11 screens and 109 controls loaded

<details><summary>call and reply</summary>

```json
{
  "method": "load",
  "path": "./demos/dpaint_maps/dpaint-screen-map.json"
}
```

```json
{
  "summary": "screen_map_write load: 11 screens, 109 controls of dpaint",
  "status": "ok",
  "path": "./demos/dpaint_maps/dpaint-screen-map.json",
  "application": "dpaint",
  "mode": "verified",
  "screens": 11,
  "controls": 109,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**3. `screen_wait`**: OK loaded: Deluxe Paint is up: the map names its screen {'name': 'paint: freehand', 'layer': 'file'}

<details><summary>call and reply</summary>

```json
{
  "screen": "paint: freehand",
  "seconds": 60
}
```

```json
{
  "summary": "screen_wait screen 'paint: freehand': found after 12 frames",
  "status": "ok",
  "verdict": "TARGET",
  "predicate": "screen",
  "already": false,
  "waited_s": "<volatile>",
  "polls": 12,
  "sampled_every": 0,
  "screen": {"name": "paint: freehand", "layer": "file"},
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 12,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {
    "lines_total": 1,
    "truncated": false,
    "lines": ["Bochs port E9h: STUB  . scry device=present proto=7 motion=1"],
    "mark": "<volatile>"
  },
  "stop_seq": 2,
  "instruction": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**4. `machine_map`**: OK placed: DP loaded with its PSP at 08DF, its data at 31B2

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "machine_map (real): 22 mcbs, 2 devs, 21 kern, left out: bios_mem, callbacks, vga (see `omitted`)",
  "status": "ok",
  "cpu_mode": "real",
  "mcbs": [
    {
      "memory": "conventional",
      "mcb_seg": "0450",
      "size_bytes": 10992,
      "psp_seg": "0008",
      "notes": "DOS",
      "filename": "\"\u0005"
    },
    {
      "memory": "conventional",
      "mcb_seg": "0700",
      "size_bytes": 2464,
      "psp_seg": "0701",
      "filename": "COMMAND"
    },
    {
      "memory": "conventional",
      "mcb_seg": "079B",
      "size_bytes": 720,
      "psp_seg": "0701",
      "filename": "COMMAND"
    },
    {
      "memory": "conventional",
      "mcb_seg": "07C9",
      "size_bytes": 1168,
      "psp_seg": "0814",
      "filename": "SCRY"
    },
    {
      "memory": "conventional",
      "mcb_seg": "0813",
      "size_bytes": 2048,
      "psp_seg": "0814",
      "filename": "SCRY"
    },
    {
      "memory": "conventional",
      "mcb_seg": "0894",
      "size_bytes": 1168,
      "psp_seg": "08DF",
      "filename": "DP"
    },
    {
      "memory": "conventional",
      "mcb_seg": "08DE",
      "size_bytes": 232752,
      "psp_seg": "08DF",
      "filename": "DP"
    },
    {
      "memory": "conventional",
      "mcb_seg": "41B2",
      "size_bytes": 8192,
      "psp_seg": "08DF",
      "filename": "DP"
    },
    {
      "memory": "conventional",
      "mcb_seg": "43B3",
      "size_bytes": 38400,
      "psp_seg": "08DF",
      "filename": "DP"
    },
    {
      "memory": "conventional",
      "mcb_seg": "4D14",
      "size_bytes": 3824,
      "psp_seg": "08DF",
      "filename": "DP"
    },
    {
      "memory": "conventional",
      "mcb_seg": "4E04",
      "size_bytes": 3824,
      "psp_seg": "08DF",
      "filename": "DP"
    },
    {
      "memory": "conventional",
      "mcb_seg": "4EF4",
      "size_bytes": 3824,
      "psp_seg": "08DF",
      "filename": "DP"
    },
    {
      "memory": "conventional",
      "mcb_seg": "4FE4",
      "size_bytes": 3824,
      "psp_seg": "08DF",
      "filename": "DP"
    },
    {
      "memory": "conventional",
      "mcb_seg": "50D4",
      "size_bytes": 9008,
      "psp_seg": "0000",
      "notes": "free",
      "filename": "DP"
    },
    {"memory": "conventional", "mcb_seg": "5308", "size_bytes": 16, "psp_seg": "08DF", "filename": "DP"},
    {"memory": "conventional", "mcb_seg": "530A", "size_bytes": 16, "psp_seg": "08DF", "filename": "DP"},
    {"memory": "conventional", "mcb_seg": "530C", "size_bytes": 16, "psp_seg": "08DF", "filename": "DP"},
    {"memory": "conventional", "mcb_seg": "530E", "size_bytes": 16, "psp_seg": "08DF", "filename": "DP"},
    {"memory": "conventional", "mcb_seg": "5310", "size_bytes": 16, "psp_seg": "08DF", "filename": "DP"},
    {
      "memory": "conventional",
      "mcb_seg": "5312",
      "size_bytes": 315072,
      "psp_seg": "0000",
      "notes": "free",
      "filename": ""
    },
    {
      "memory": "upper",
      "mcb_seg": "9FFF",
      "size_bytes": 180224,
      "psp_seg": "0008",
      "notes": "DOS",
      "filename": "SC"
    },
    {
      "memory": "upper",
      "mcb_seg": "CC00",
      "size_bytes": 81904,
      "psp_seg": "0000",
      "notes": "free",
      "filename": ""
    }
  ],
  "devs": [
    {"header": "0071:0048", "attr": "8004", "strat": "0000", "intr": "0000", "name": "NUL"},
    {"header": "0070:0890", "attr": "8013", "strat": "FFFF", "intr": "FFFF", "name": "CON"}
  ],
  "kern": [
    {"seg": "0070", "size_bytes": 16, "what": "DOS_IHSEG"},
    {"seg": "0071", "size_bytes": 800, "what": "DOS_INFOBLOCK_SEG"},
    {"seg": "00a3", "size_bytes": 1376, "what": "DOS_SDA_SEG"},
    {"seg": "00f9", "size_bytes": 64, "what": "DOS_CONDRV_SEG"},
    {"seg": "00fd", "size_bytes": 256, "what": "DOS_CDA_SEG"},
    {"seg": "010d", "size_bytes": 64, "what": "dos.tables.tempdta"},
    {"seg": "0111", "size_bytes": 64, "what": "dos.tables.fcbdelete"},
    {"seg": "0115", "size_bytes": 11520, "what": "SFT secondary table"},
    {"seg": "03e5", "size_bytes": 192, "what": "dos.tables.dbcs"},
    {"seg": "03f1", "size_bytes": 32, "what": "dos.tables.filenamechar"},
    {"seg": "03f3", "size_bytes": 400, "what": "dos.tables.collatingseq"},
    {"seg": "040c", "size_bytes": 64, "what": "Fake FCB SFT"},
    {"seg": "0410", "size_bytes": 864, "what": "dos.tables.dpb"},
    {"seg": "0446", "size_bytes": 48, "what": "External device command packet"},
    {"seg": "0449", "size_bytes": 96, "what": "Fake disk buffer head"},
    {"seg": "044f", "size_bytes": 16, "what": "driver.sys.data.list"},
    {"seg": "0450", "size_bytes": 0, "what": "DOS_MEM_START"},
    {"seg": "c400", "size_bytes": 48, "what": "MS-DOS 7 shell parameters"},
    {"seg": "c403", "size_bytes": 16, "what": "xms_callback"},
    {"seg": "c404", "size_bytes": 32, "what": "ems_baseseg"},
    {"seg": "c406", "size_bytes": 16, "what": "i33loc"}
  ],
  "xms": [],
  "emu_mem": {
    "a20_gate": "ON",
    "cpu_address_bits": 32,
    "cpu_address_mask": "0xffffffff",
    "cpu_address_mask_current": "0xffffffff",
    "memory_reported_size_bytes": 16777216
  },
  "machine": "VGA S3 Trio",
  "control": {
    "cr0": "00000010",
    "cr2": "00000000",
    "cr3": "00000000",
    "cpl": 0,
    "eflags": "<volatile>",
    "vm": 0,
    "iopl": 3,
    "nt": 1,
    "gdtr": {"base": "00000000", "limit": "0000FFFF"},
    "idt": {"base": "00000000", "limit": "000003FF"},
    "tr": {"selector": "0000", "base": "000E3001", "limit": "000000B7*1"},
    "ldtr": {"selector": "0000", "base": "000E3001", "limit": "000000B7*1"}
  },
  "counts": {"mcbs": 22, "devs": 2, "kern": 21, "xms": 0},
  "sources": {
    "mcbs": ["DOS MCBS"],
    "devs": ["DOS DEVS"],
    "kern": ["DOS KERN"],
    "xms": ["DOS XMS"],
    "emu_mem": ["EMU MEM"],
    "machine": ["EMU MACHINE"],
    "control": ["CPU"]
  },
  "coverage_note": "read from the debugger's own listings at this stop. `ems` and `ems_pages` are absent: `DOS EMS` printed a line no known shape matches: '     4    0/   0 000e0000-000e3fff virt -> 00199000-0019cfff phys'. `gdt` and `ldt` are absent: the cpu is in real mode, where the debugger reads the interrupt vector table as descriptors. `paging` is absent: paging is off",
  "truncated": false,
  "omitted": ["bios_mem", "callbacks", "vga"],
  "how": "sections=[...] names the sections to read; dest=<absolute path> writes every section read whole",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**5. `screen_map_find`**: OK is paint: the map says: paint: freehand

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "screen_map_find: paint: freehand (file), 14 controls",
  "status": "ok",
  "matched": true,
  "screen": "paint: freehand",
  "layer": "file",
  "kind": "pixel",
  "size": [640, 480],
  "controls": [
    {"name": "pict", "rect": [103, 0, 33, 11], "centre": [119, 5]},
    {"name": "brush", "rect": [183, 0, 41, 11], "centre": [203, 5]},
    {"name": "color", "rect": [231, 0, 41, 11], "centre": [251, 5]},
    {"name": "brush_dot", "rect": [598, 20, 3, 3], "centre": [599, 21]},
    {"name": "freehand", "rect": [618, 54, 22, 22], "centre": [629, 65]},
    {"name": "line", "rect": [594, 78, 22, 22], "centre": [605, 89]},
    {"name": "rect_filled", "rect": [606, 138, 9, 9], "centre": [610, 142]},
    {"name": "circle_filled", "rect": [630, 138, 9, 9], "centre": [634, 142]},
    {"name": "brush_grab", "rect": [594, 174, 22, 22], "centre": [605, 185]},
    {"name": "text", "rect": [618, 174, 22, 22], "centre": [629, 185]},
    {"name": "black", "rect": [596, 315, 17, 16], "centre": [604, 323]},
    {"name": "blue", "rect": [596, 337, 17, 14], "centre": [604, 344]},
    {"name": "brown", "rect": [596, 441, 17, 15], "centre": [604, 448]},
    {"name": "yellow", "rect": [620, 441, 17, 15], "centre": [628, 448]}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**6. `perform`**: OK open Color: the map named color menu

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "color", "button": "left", "action": "down"},
    {"op": "screen_wait", "screen": "color menu", "seconds": 60},
    {"op": "screen_map_find"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 3 of 3 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 12,
      "frame_after": 28,
      "reply": {
        "summary": "send_mouse: pointer at 251,5, program's own pointer not read; sent, reaction not checked, 16 frames to frame 28",
        "status": "ok",
        "stop_seq": 18,
        "cause": "<volatile>"
      }
    },
    {
      "step": 1,
      "op": "screen_wait",
      "frame_before": 28,
      "frame_after": 28,
      "reply": {"summary": "screen_wait screen 'color menu': already on screen", "status": "ok"}
    },
    {
      "step": 2,
      "op": "screen_map_find",
      "reply": {
        "summary": "screen_map_find: color menu (file), 2 controls",
        "status": "ok",
        "matched": true,
        "screen": "color menu",
        "layer": "file",
        "kind": "pixel",
        "size": [640, 480],
        "controls": [
          {"name": "palette", "rect": [232, 13, 170, 11], "centre": [317, 18]},
          {"name": "color", "rect": [231, 0, 41, 11], "centre": [251, 5]}
        ],
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 28,
      "frame_after": 28
    }
  ],
  "steps_total": 3,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 3,
    "stop_seq_last": 18,
    "surveyed": 1,
    "by_cause": {"the retrace the input's post ran to,": 1},
    "unaccounted": 15
  },
  "steps_completed": 3,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**7. `run_for`**: OK menu open: frame 29

<details><summary>call and reply</summary>

```json
{
  "frames": 1,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 1,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 29,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 19,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 28,
  "frame_after": 29,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**8. `perform`**: OK choose Palette: the map named palette

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "palette", "button": "left", "action": "up"},
    {"op": "run_to", "screen": "palette"},
    {"op": "screen_wait", "screen": "palette", "seconds": 60},
    {"op": "screen_map_find"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 29,
      "frame_after": 48,
      "reply": {"summary": "<volatile>", "status": "ok", "stop_seq": 38, "cause": "<volatile>"}
    },
    {
      "step": 1,
      "op": "run_to",
      "frame_before": 48,
      "frame_after": 49,
      "reply": {"summary": "<volatile>", "status": "ok", "stop_seq": 39, "cause": "<volatile>"}
    },
    {
      "step": 2,
      "op": "screen_wait",
      "frame_before": 49,
      "frame_after": 49,
      "reply": {"summary": "<volatile>", "status": "ok"}
    },
    {
      "step": 3,
      "op": "screen_map_find",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "matched": true,
        "screen": "palette",
        "layer": "file",
        "kind": "pixel",
        "size": [640, 480],
        "controls": [
          {"name": "brown", "rect": [91, 57, 18, 4], "centre": [100, 59]},
          {"name": "red_up", "rect": [4, 34, 7, 10], "centre": [7, 39]},
          {"name": "green_up", "rect": [18, 34, 7, 10], "centre": [21, 39]},
          {"name": "blue_up", "rect": [32, 34, 7, 10], "centre": [35, 39]},
          {"name": "ok", "rect": [10, 143, 55, 12], "centre": [37, 149]},
          {"name": "cancel", "rect": [138, 143, 60, 12], "centre": [168, 149]}
        ],
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 49,
      "frame_after": 49
    }
  ],
  "steps_total": 4,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 20,
    "stop_seq_last": 39,
    "surveyed": 2,
    "by_cause": {"the retrace the input's post ran to,": 1, "the retrace a run to a screen ran to,": 1},
    "unaccounted": 18
  },
  "steps_completed": 4,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**9. `run_for`**: OK dialog open: frame 50

<details><summary>call and reply</summary>

```json
{
  "frames": 1,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 1,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 50,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 40,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 49,
  "frame_after": 50,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**10. `run_for`**: OK dialog shown: the Palette dialog left on screen for 80 retraces

<details><summary>call and reply</summary>

```json
{
  "frames": 80,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 80,
  "note": "the stop landed in F000:0000CFC5 (linear 0xFCFC5), inside a ROM handler the program called into rather than in the program: `run_for` or `resume` leaves it, and a DPMI guest reaches a protected-mode stop with `stop(until=\"protected\")`",
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 130,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 41,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 50,
  "frame_after": 130,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**11. `perform`**: OK mix: the brown slot picked, and red's arrow held until brown's red reached the top

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "brown", "button": "left"},
    {"op": "send_mouse", "target": "red_up", "button": "left", "action": "down"},
    {"op": "watch_add", "ref": "31B2:31BC", "mode": "change", "fmt": "u8"},
    {
      "op": "screen_wait",
      "screen": "palette",
      "on_watch": "31B2:31BC",
      "condition": "b@31B2:31BC == 0x3f",
      "seconds": 60
    },
    {"op": "declaration_clear", "kind": "watch", "all": true},
    {"op": "send_mouse", "button": "left", "action": "up"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 6 of 6 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 130,
      "frame_after": 151,
      "reply": {
        "summary": "send_mouse: pointer at 100,59, program's own pointer not read; sent, reaction not checked, 21 frames to frame 151",
        "status": "ok",
        "stop_seq": 62,
        "cause": "<volatile>"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 151,
      "frame_after": 171,
      "reply": {
        "summary": "send_mouse: pointer at 7,39, program's own pointer not read; sent, reaction not checked, 20 frames to frame 171",
        "status": "ok",
        "stop_seq": 82,
        "cause": "<volatile>"
      }
    },
    {
      "step": 2,
      "op": "watch_add",
      "frame_before": 171,
      "frame_after": 171,
      "reply": {"summary": "watch_add 31B2:31BC: armed", "status": "ok"}
    },
    {
      "step": 3,
      "op": "screen_wait",
      "frame_before": 171,
      "frame_after": 180,
      "reply": {
        "summary": "screen_wait screen 'palette': found after 24 firings of watch '31B2:31BC'",
        "status": "ok",
        "stop_seq": 83,
        "cause": "<volatile>"
      }
    },
    {
      "step": 4,
      "op": "declaration_clear",
      "frame_before": 180,
      "frame_after": 180,
      "reply": {"summary": "declaration_clear watch all: 1 cleared", "status": "ok"}
    },
    {
      "step": 5,
      "op": "send_mouse",
      "reply": {
        "summary": "send_mouse: pointer at 7,39; sent, reaction not checked, 11 frames to frame 191",
        "status": "ok",
        "units": "screen",
        "button": "left",
        "action": "up",
        "route": "guest",
        "pointer": {
          "screen": {"x": 7, "y": 39, "width": 640, "height": 480},
          "mouse": {"x": 60, "y": 316, "max_x": 5112, "max_y": 3832},
          "buttons": [],
          "bios_mode": "0x12"
        },
        "arrived": true,
        "polls": 11,
        "pc": "<volatile>",
        "cpu_mode": "real",
        "stop_seq": 94,
        "frame": 191,
        "instruction": "<volatile>",
        "regs": "<volatile>",
        "watches": [],
        "cause": "<volatile>",
        "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
        "verify": {
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 180,
      "frame_after": 191
    }
  ],
  "steps_total": 6,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 42,
    "stop_seq_last": 94,
    "surveyed": 4,
    "by_cause": {
      "the retrace the input's post ran to,": 3,
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 1
    },
    "unaccounted": 49
  },
  "steps_completed": 6,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**12. `run_for`**: OK orange shown: the mixed slot left on screen for 45 retraces

<details><summary>call and reply</summary>

```json
{
  "frames": 45,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 45,
  "note": "the stop landed in F000:0000CFC5 (linear 0xFCFC5), inside a ROM handler the program called into rather than in the program: `run_for` or `resume` leaves it, and a DPMI guest reaches a protected-mode stop with `stop(until=\"protected\")`",
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 236,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 95,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 191,
  "frame_after": 236,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**13. `run_for`**: OK mixed: frame 237

<details><summary>call and reply</summary>

```json
{
  "frames": 1,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 1,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 237,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 96,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 236,
  "frame_after": 237,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**14. `palette`**: OK orange: the brown slot now holds #ff5500, orange

<details><summary>call and reply</summary>

```json
{
  "first": 6,
  "count": 1,
  "dest": "./tmp/demos/dpaint_maps/orange.png"
}
```

```json
{
  "summary": "palette: entry 6 #ff5500 of 256; 128x128 PNG x8, inline",
  "status": "ok",
  "entries": 256,
  "first": 6,
  "count": 1,
  "colors": ["#ff5500"],
  "rgb": ["3f1500"],
  "bits": 6,
  "pel_mask": "ffh",
  "image": {
    "path": "./tmp/demos/dpaint_maps/orange.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 128,
    "height": 128,
    "scale": 8,
    "indexed": true,
    "inline": true
  },
  "session": {"alive": true, "running": false, "altered": false}
}
```

Also attached: image/png.

</details>

**15. `perform`**: OK sky, sun and sea: the map named paint: freehand, then paint: rectangle, then paint: circle, then paint: rectangle

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "ok", "button": "left"},
    {"op": "screen_wait", "screen": "paint: freehand", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "target": "rect_filled", "button": "left"},
    {"op": "send_mouse", "target": "brown", "button": "left"},
    {"op": "send_mouse", "x": 4, "y": 14, "button": "left", "action": "drag", "to_x": 587, "to_y": 259},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: rectangle", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "target": "circle_filled", "button": "left"},
    {"op": "send_mouse", "target": "yellow", "button": "left"},
    {
      "op": "send_mouse",
      "x": 296,
      "y": 259,
      "button": "left",
      "action": "drag",
      "to_x": 356,
      "to_y": 259
    },
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: circle", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "target": "rect_filled", "button": "left"},
    {"op": "send_mouse", "target": "blue", "button": "left"},
    {"op": "send_mouse", "x": 4, "y": 260, "button": "left", "action": "drag", "to_x": 587, "to_y": 475},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: rectangle", "seconds": 60},
    {"op": "screen_map_find"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 21 of 21 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 237,
      "frame_after": 258,
      "reply": {
        "summary": "send_mouse: pointer at 37,149, program's own pointer not read; sent, reaction not checked, 21 frames to frame 258",
        "status": "ok",
        "stop_seq": 117,
        "cause": "<volatile>"
      }
    },
    {
      "step": 1,
      "op": "screen_wait",
      "frame_before": 258,
      "frame_after": 260,
      "reply": {
        "summary": "screen_wait screen 'paint: freehand': found after 2 frames",
        "status": "ok",
        "stop_seq": 118,
        "cause": "<volatile>"
      }
    },
    {
      "step": 2,
      "op": "screen_map_find",
      "frame_before": 260,
      "frame_after": 260,
      "reply": {"summary": "screen_map_find: paint: freehand (file), 14 controls", "status": "ok"}
    },
    {
      "step": 3,
      "op": "send_mouse",
      "frame_before": 260,
      "frame_after": 283,
      "reply": {
        "summary": "send_mouse: pointer at 610,142, program's own pointer not read; sent, reaction not checked, 23 frames to frame 283",
        "status": "ok",
        "stop_seq": 141,
        "cause": "<volatile>"
      }
    },
    {
      "step": 4,
      "op": "send_mouse",
      "frame_before": 283,
      "frame_after": 308,
      "reply": {
        "summary": "send_mouse: pointer at 604,448, program's own pointer not read; sent, reaction not checked, 25 frames to frame 308",
        "status": "ok",
        "stop_seq": 166,
        "cause": "<volatile>"
      }
    },
    {
      "step": 5,
      "op": "send_mouse",
      "frame_before": 308,
      "frame_after": 338,
      "reply": {
        "summary": "send_mouse: pointer at 587,259, program's own pointer not read; sent, reaction not checked, 30 frames to frame 338",
        "status": "ok",
        "stop_seq": 196,
        "cause": "<volatile>"
      }
    },
    {
      "step": 6,
      "op": "send_mouse",
      "frame_before": 338,
      "frame_after": 353,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 353",
        "status": "ok",
        "stop_seq": 211,
        "cause": "<volatile>"
      }
    },
    {
      "step": 7,
      "op": "screen_wait",
      "frame_before": 353,
      "frame_after": 353,
      "reply": {"summary": "screen_wait screen 'paint: rectangle': already on screen", "status": "ok"}
    },
    {
      "step": 8,
      "op": "screen_map_find",
      "frame_before": 353,
      "frame_after": 353,
      "reply": {"summary": "screen_map_find: paint: rectangle (file), 14 controls", "status": "ok"}
    },
    {
      "step": 9,
      "op": "send_mouse",
      "frame_before": 353,
      "frame_after": 378,
      "reply": {
        "summary": "send_mouse: pointer at 634,142, program's own pointer not read; sent, reaction not checked, 25 frames to frame 378",
        "status": "ok",
        "stop_seq": 236,
        "cause": "<volatile>"
      }
    },
    {
      "step": 10,
      "op": "send_mouse",
      "frame_before": 378,
      "frame_after": 403,
      "reply": {
        "summary": "send_mouse: pointer at 628,448, program's own pointer not read; sent, reaction not checked, 25 frames to frame 403",
        "status": "ok",
        "stop_seq": 261,
        "cause": "<volatile>"
      }
    },
    {
      "step": 11,
      "op": "send_mouse",
      "frame_before": 403,
      "frame_after": 433,
      "reply": {
        "summary": "send_mouse: pointer at 356,259, program's own pointer not read; sent, reaction not checked, 30 frames to frame 433",
        "status": "ok",
        "stop_seq": 291,
        "cause": "<volatile>"
      }
    },
    {
      "step": 12,
      "op": "send_mouse",
      "frame_before": 433,
      "frame_after": 448,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 448",
        "status": "ok",
        "stop_seq": 306,
        "cause": "<volatile>"
      }
    },
    {
      "step": 13,
      "op": "screen_wait",
      "frame_before": 448,
      "frame_after": 448,
      "reply": {"summary": "screen_wait screen 'paint: circle': already on screen", "status": "ok"}
    },
    {
      "step": 14,
      "op": "screen_map_find",
      "frame_before": 448,
      "frame_after": 448,
      "reply": {"summary": "screen_map_find: paint: circle (file), 14 controls", "status": "ok"}
    },
    {
      "step": 15,
      "op": "send_mouse",
      "frame_before": 448,
      "frame_after": 473,
      "reply": {
        "summary": "send_mouse: pointer at 610,142, program's own pointer not read; sent, reaction not checked, 25 frames to frame 473",
        "status": "ok",
        "stop_seq": 331,
        "cause": "<volatile>"
      }
    },
    {
      "step": 16,
      "op": "send_mouse",
      "frame_before": 473,
      "frame_after": 498,
      "reply": {
        "summary": "send_mouse: pointer at 604,344, program's own pointer not read; sent, reaction not checked, 25 frames to frame 498",
        "status": "ok",
        "stop_seq": 356,
        "cause": "<volatile>"
      }
    },
    {
      "step": 17,
      "op": "send_mouse",
      "frame_before": 498,
      "frame_after": 528,
      "reply": {
        "summary": "send_mouse: pointer at 587,475, program's own pointer not read; sent, reaction not checked, 30 frames to frame 528",
        "status": "ok",
        "stop_seq": 386,
        "cause": "<volatile>"
      }
    },
    {
      "step": 18,
      "op": "send_mouse",
      "frame_before": 528,
      "frame_after": 543,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 543",
        "status": "ok",
        "stop_seq": 401,
        "cause": "<volatile>"
      }
    },
    {
      "step": 19,
      "op": "screen_wait",
      "frame_before": 543,
      "frame_after": 543,
      "reply": {"summary": "screen_wait screen 'paint: rectangle': already on screen", "status": "ok"}
    },
    {
      "step": 20,
      "op": "screen_map_find",
      "reply": {
        "summary": "screen_map_find: paint: rectangle (file), 14 controls",
        "status": "ok",
        "matched": true,
        "screen": "paint: rectangle",
        "layer": "file",
        "kind": "pixel",
        "size": [640, 480],
        "controls": [
          {"name": "pict", "rect": [103, 0, 33, 11], "centre": [119, 5]},
          {"name": "brush", "rect": [183, 0, 41, 11], "centre": [203, 5]},
          {"name": "color", "rect": [231, 0, 41, 11], "centre": [251, 5]},
          {"name": "brush_dot", "rect": [598, 20, 3, 3], "centre": [599, 21]},
          {"name": "freehand", "rect": [618, 54, 22, 22], "centre": [629, 65]},
          {"name": "line", "rect": [594, 78, 22, 22], "centre": [605, 89]},
          {"name": "rect_filled", "rect": [606, 138, 9, 9], "centre": [610, 142]},
          {"name": "circle_filled", "rect": [630, 138, 9, 9], "centre": [634, 142]},
          {"name": "brush_grab", "rect": [594, 174, 22, 22], "centre": [605, 185]},
          {"name": "text", "rect": [618, 174, 22, 22], "centre": [629, 185]},
          {"name": "black", "rect": [596, 315, 17, 16], "centre": [604, 323]},
          {"name": "blue", "rect": [596, 337, 17, 14], "centre": [604, 344]},
          {"name": "brown", "rect": [596, 441, 17, 15], "centre": [604, 448]},
          {"name": "yellow", "rect": [620, 441, 17, 15], "centre": [628, 448]}
        ],
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 543,
      "frame_after": 543
    }
  ],
  "steps_total": 21,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 97,
    "stop_seq_last": 401,
    "surveyed": 14,
    "by_cause": {
      "the retrace the input's post ran to,": 13,
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 1
    },
    "unaccounted": 291
  },
  "steps_completed": 21,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**16. `run_for`**: OK sunset: frame 544

<details><summary>call and reply</summary>

```json
{
  "frames": 1,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 1,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 544,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 402,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 543,
  "frame_after": 544,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**17. `perform`**: OK glints and hull: the map named paint: line, then paint: rectangle

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "line", "button": "left"},
    {"op": "send_mouse", "target": "yellow", "button": "left"},
    {
      "op": "send_mouse",
      "x": 256,
      "y": 272,
      "button": "left",
      "action": "drag",
      "to_x": 336,
      "to_y": 272
    },
    {
      "op": "send_mouse",
      "x": 270,
      "y": 284,
      "button": "left",
      "action": "drag",
      "to_x": 322,
      "to_y": 284
    },
    {
      "op": "send_mouse",
      "x": 284,
      "y": 296,
      "button": "left",
      "action": "drag",
      "to_x": 308,
      "to_y": 296
    },
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: line", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "target": "rect_filled", "button": "left"},
    {"op": "send_mouse", "target": "black", "button": "left"},
    {
      "op": "send_mouse",
      "x": 100,
      "y": 380,
      "button": "left",
      "action": "drag",
      "to_x": 180,
      "to_y": 395
    },
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: rectangle", "seconds": 60},
    {"op": "screen_map_find"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 14 of 14 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 544,
      "frame_after": 568,
      "reply": {
        "summary": "send_mouse: pointer at 605,89, program's own pointer not read; sent, reaction not checked, 24 frames to frame 568",
        "status": "ok",
        "stop_seq": 426,
        "cause": "<volatile>"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 568,
      "frame_after": 593,
      "reply": {
        "summary": "send_mouse: pointer at 628,448, program's own pointer not read; sent, reaction not checked, 25 frames to frame 593",
        "status": "ok",
        "stop_seq": 451,
        "cause": "<volatile>"
      }
    },
    {
      "step": 2,
      "op": "send_mouse",
      "frame_before": 593,
      "frame_after": 623,
      "reply": {
        "summary": "send_mouse: pointer at 336,272, program's own pointer not read; sent, reaction not checked, 30 frames to frame 623",
        "status": "ok",
        "stop_seq": 481,
        "cause": "<volatile>"
      }
    },
    {
      "step": 3,
      "op": "send_mouse",
      "frame_before": 623,
      "frame_after": 653,
      "reply": {
        "summary": "send_mouse: pointer at 322,284, program's own pointer not read; sent, reaction not checked, 30 frames to frame 653",
        "status": "ok",
        "stop_seq": 511,
        "cause": "<volatile>"
      }
    },
    {
      "step": 4,
      "op": "send_mouse",
      "frame_before": 653,
      "frame_after": 683,
      "reply": {
        "summary": "send_mouse: pointer at 308,296, program's own pointer not read; sent, reaction not checked, 30 frames to frame 683",
        "status": "ok",
        "stop_seq": 541,
        "cause": "<volatile>"
      }
    },
    {
      "step": 5,
      "op": "send_mouse",
      "frame_before": 683,
      "frame_after": 698,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 698",
        "status": "ok",
        "stop_seq": 556,
        "cause": "<volatile>"
      }
    },
    {
      "step": 6,
      "op": "screen_wait",
      "frame_before": 698,
      "frame_after": 698,
      "reply": {"summary": "screen_wait screen 'paint: line': already on screen", "status": "ok"}
    },
    {
      "step": 7,
      "op": "screen_map_find",
      "frame_before": 698,
      "frame_after": 698,
      "reply": {"summary": "screen_map_find: paint: line (file), 14 controls", "status": "ok"}
    },
    {
      "step": 8,
      "op": "send_mouse",
      "frame_before": 698,
      "frame_after": 723,
      "reply": {
        "summary": "send_mouse: pointer at 610,142, program's own pointer not read; sent, reaction not checked, 25 frames to frame 723",
        "status": "ok",
        "stop_seq": 581,
        "cause": "<volatile>"
      }
    },
    {
      "step": 9,
      "op": "send_mouse",
      "frame_before": 723,
      "frame_after": 748,
      "reply": {
        "summary": "send_mouse: pointer at 604,323, program's own pointer not read; sent, reaction not checked, 25 frames to frame 748",
        "status": "ok",
        "stop_seq": 606,
        "cause": "<volatile>"
      }
    },
    {
      "step": 10,
      "op": "send_mouse",
      "frame_before": 748,
      "frame_after": 778,
      "reply": {
        "summary": "send_mouse: pointer at 180,395, program's own pointer not read; sent, reaction not checked, 30 frames to frame 778",
        "status": "ok",
        "stop_seq": 636,
        "cause": "<volatile>"
      }
    },
    {
      "step": 11,
      "op": "send_mouse",
      "frame_before": 778,
      "frame_after": 793,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 793",
        "status": "ok",
        "stop_seq": 651,
        "cause": "<volatile>"
      }
    },
    {
      "step": 12,
      "op": "screen_wait",
      "frame_before": 793,
      "frame_after": 793,
      "reply": {"summary": "screen_wait screen 'paint: rectangle': already on screen", "status": "ok"}
    },
    {
      "step": 13,
      "op": "screen_map_find",
      "reply": {
        "summary": "screen_map_find: paint: rectangle (file), 14 controls",
        "status": "ok",
        "matched": true,
        "screen": "paint: rectangle",
        "layer": "file",
        "kind": "pixel",
        "size": [640, 480],
        "controls": [
          {"name": "pict", "rect": [103, 0, 33, 11], "centre": [119, 5]},
          {"name": "brush", "rect": [183, 0, 41, 11], "centre": [203, 5]},
          {"name": "color", "rect": [231, 0, 41, 11], "centre": [251, 5]},
          {"name": "brush_dot", "rect": [598, 20, 3, 3], "centre": [599, 21]},
          {"name": "freehand", "rect": [618, 54, 22, 22], "centre": [629, 65]},
          {"name": "line", "rect": [594, 78, 22, 22], "centre": [605, 89]},
          {"name": "rect_filled", "rect": [606, 138, 9, 9], "centre": [610, 142]},
          {"name": "circle_filled", "rect": [630, 138, 9, 9], "centre": [634, 142]},
          {"name": "brush_grab", "rect": [594, 174, 22, 22], "centre": [605, 185]},
          {"name": "text", "rect": [618, 174, 22, 22], "centre": [629, 185]},
          {"name": "black", "rect": [596, 315, 17, 16], "centre": [604, 323]},
          {"name": "blue", "rect": [596, 337, 17, 14], "centre": [604, 344]},
          {"name": "brown", "rect": [596, 441, 17, 15], "centre": [604, 448]},
          {"name": "yellow", "rect": [620, 441, 17, 15], "centre": [628, 448]}
        ],
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 793,
      "frame_after": 793
    }
  ],
  "steps_total": 14,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 403,
    "stop_seq_last": 651,
    "surveyed": 10,
    "by_cause": {"the retrace the input's post ran to,": 10},
    "unaccounted": 239
  },
  "steps_completed": 14,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**18. `perform`**: OK mast and sail: the map named paint: line, then paint: line

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "line", "button": "left"},
    {"op": "send_mouse", "target": "black", "button": "left"},
    {
      "op": "send_mouse",
      "x": 140,
      "y": 379,
      "button": "left",
      "action": "drag",
      "to_x": 140,
      "to_y": 320
    },
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: line", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "target": "yellow", "button": "left"},
    {
      "op": "send_mouse",
      "x": 142,
      "y": 322,
      "button": "left",
      "action": "drag",
      "to_x": 176,
      "to_y": 374
    },
    {
      "op": "send_mouse",
      "x": 176,
      "y": 374,
      "button": "left",
      "action": "drag",
      "to_x": 142,
      "to_y": 374
    },
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: line", "seconds": 60},
    {"op": "screen_map_find"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 12 of 12 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 793,
      "frame_after": 818,
      "reply": {
        "summary": "send_mouse: pointer at 605,89, program's own pointer not read; sent, reaction not checked, 25 frames to frame 818",
        "status": "ok",
        "stop_seq": 676,
        "cause": "<volatile>"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 818,
      "frame_after": 843,
      "reply": {
        "summary": "send_mouse: pointer at 604,323, program's own pointer not read; sent, reaction not checked, 25 frames to frame 843",
        "status": "ok",
        "stop_seq": 701,
        "cause": "<volatile>"
      }
    },
    {
      "step": 2,
      "op": "send_mouse",
      "frame_before": 843,
      "frame_after": 873,
      "reply": {
        "summary": "send_mouse: pointer at 140,320, program's own pointer not read; sent, reaction not checked, 30 frames to frame 873",
        "status": "ok",
        "stop_seq": 731,
        "cause": "<volatile>"
      }
    },
    {
      "step": 3,
      "op": "send_mouse",
      "frame_before": 873,
      "frame_after": 888,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 888",
        "status": "ok",
        "stop_seq": 746,
        "cause": "<volatile>"
      }
    },
    {
      "step": 4,
      "op": "screen_wait",
      "frame_before": 888,
      "frame_after": 888,
      "reply": {"summary": "screen_wait screen 'paint: line': already on screen", "status": "ok"}
    },
    {
      "step": 5,
      "op": "screen_map_find",
      "frame_before": 888,
      "frame_after": 888,
      "reply": {"summary": "screen_map_find: paint: line (file), 14 controls", "status": "ok"}
    },
    {
      "step": 6,
      "op": "send_mouse",
      "frame_before": 888,
      "frame_after": 913,
      "reply": {
        "summary": "send_mouse: pointer at 628,448, program's own pointer not read; sent, reaction not checked, 25 frames to frame 913",
        "status": "ok",
        "stop_seq": 771,
        "cause": "<volatile>"
      }
    },
    {
      "step": 7,
      "op": "send_mouse",
      "frame_before": 913,
      "frame_after": 943,
      "reply": {
        "summary": "send_mouse: pointer at 176,374, program's own pointer not read; sent, reaction not checked, 30 frames to frame 943",
        "status": "ok",
        "stop_seq": 801,
        "cause": "<volatile>"
      }
    },
    {
      "step": 8,
      "op": "send_mouse",
      "frame_before": 943,
      "frame_after": 973,
      "reply": {
        "summary": "send_mouse: pointer at 142,374, program's own pointer not read; sent, reaction not checked, 30 frames to frame 973",
        "status": "ok",
        "stop_seq": 831,
        "cause": "<volatile>"
      }
    },
    {
      "step": 9,
      "op": "send_mouse",
      "frame_before": 973,
      "frame_after": 988,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 988",
        "status": "ok",
        "stop_seq": 846,
        "cause": "<volatile>"
      }
    },
    {
      "step": 10,
      "op": "screen_wait",
      "frame_before": 988,
      "frame_after": 988,
      "reply": {"summary": "screen_wait screen 'paint: line': already on screen", "status": "ok"}
    },
    {
      "step": 11,
      "op": "screen_map_find",
      "reply": {
        "summary": "screen_map_find: paint: line (file), 14 controls",
        "status": "ok",
        "matched": true,
        "screen": "paint: line",
        "layer": "file",
        "kind": "pixel",
        "size": [640, 480],
        "controls": [
          {"name": "pict", "rect": [103, 0, 33, 11], "centre": [119, 5]},
          {"name": "brush", "rect": [183, 0, 41, 11], "centre": [203, 5]},
          {"name": "color", "rect": [231, 0, 41, 11], "centre": [251, 5]},
          {"name": "brush_dot", "rect": [598, 20, 3, 3], "centre": [599, 21]},
          {"name": "freehand", "rect": [618, 54, 22, 22], "centre": [629, 65]},
          {"name": "line", "rect": [594, 78, 22, 22], "centre": [605, 89]},
          {"name": "rect_filled", "rect": [606, 138, 9, 9], "centre": [610, 142]},
          {"name": "circle_filled", "rect": [630, 138, 9, 9], "centre": [634, 142]},
          {"name": "brush_grab", "rect": [594, 174, 22, 22], "centre": [605, 185]},
          {"name": "text", "rect": [618, 174, 22, 22], "centre": [629, 185]},
          {"name": "black", "rect": [596, 315, 17, 16], "centre": [604, 323]},
          {"name": "blue", "rect": [596, 337, 17, 14], "centre": [604, 344]},
          {"name": "brown", "rect": [596, 441, 17, 15], "centre": [604, 448]},
          {"name": "yellow", "rect": [620, 441, 17, 15], "centre": [628, 448]}
        ],
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 988,
      "frame_after": 988
    }
  ],
  "steps_total": 12,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 652,
    "stop_seq_last": 846,
    "surveyed": 8,
    "by_cause": {"the retrace the input's post ran to,": 8},
    "unaccounted": 187
  },
  "steps_completed": 12,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**19. `perform`**: OK SCRY: the map named paint: text, then paint: freehand

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "black", "button": "left"},
    {"op": "send_mouse", "target": "text", "button": "left"},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: text", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "x": 40, "y": 60, "button": "left"},
    {"op": "send_keys", "keys": ["S", "C", "R", "Y"], "modifiers": ["shift"]},
    {"op": "send_mouse", "target": "freehand", "button": "left"},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: freehand", "seconds": 60},
    {"op": "screen_map_find"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 11 of 11 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 988,
      "frame_after": 1013,
      "reply": {
        "summary": "send_mouse: pointer at 604,323, program's own pointer not read; sent, reaction not checked, 25 frames to frame 1013",
        "status": "ok",
        "stop_seq": 871,
        "cause": "<volatile>"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 1013,
      "frame_after": 1038,
      "reply": {
        "summary": "send_mouse: pointer at 629,185, program's own pointer not read; sent, reaction not checked, 25 frames to frame 1038",
        "status": "ok",
        "stop_seq": 896,
        "cause": "<volatile>"
      }
    },
    {
      "step": 2,
      "op": "send_mouse",
      "frame_before": 1038,
      "frame_after": 1053,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1053",
        "status": "ok",
        "stop_seq": 911,
        "cause": "<volatile>"
      }
    },
    {
      "step": 3,
      "op": "screen_wait",
      "frame_before": 1053,
      "frame_after": 1053,
      "reply": {"summary": "screen_wait screen 'paint: text': already on screen", "status": "ok"}
    },
    {
      "step": 4,
      "op": "screen_map_find",
      "frame_before": 1053,
      "frame_after": 1053,
      "reply": {"summary": "screen_map_find: paint: text (file), 14 controls", "status": "ok"}
    },
    {
      "step": 5,
      "op": "send_mouse",
      "frame_before": 1053,
      "frame_after": 1078,
      "reply": {
        "summary": "send_mouse: pointer at 40,60, program's own pointer not read; sent, reaction not checked, 25 frames to frame 1078",
        "status": "ok",
        "stop_seq": 936,
        "cause": "<volatile>"
      }
    },
    {
      "step": 6,
      "op": "send_keys",
      "frame_before": 1078,
      "frame_after": 1128,
      "reply": {
        "summary": "send_keys (guest): sent, reaction not checked, 50 frames to frame 1128",
        "status": "ok",
        "stop_seq": 986,
        "cause": "<volatile>"
      }
    },
    {
      "step": 7,
      "op": "send_mouse",
      "frame_before": 1128,
      "frame_after": 1153,
      "reply": {
        "summary": "send_mouse: pointer at 629,65, program's own pointer not read; sent, reaction not checked, 25 frames to frame 1153",
        "status": "ok",
        "stop_seq": 1011,
        "cause": "<volatile>"
      }
    },
    {
      "step": 8,
      "op": "send_mouse",
      "frame_before": 1153,
      "frame_after": 1168,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1168",
        "status": "ok",
        "stop_seq": 1026,
        "cause": "<volatile>"
      }
    },
    {
      "step": 9,
      "op": "screen_wait",
      "frame_before": 1168,
      "frame_after": 1168,
      "reply": {"summary": "screen_wait screen 'paint: freehand': already on screen", "status": "ok"}
    },
    {
      "step": 10,
      "op": "screen_map_find",
      "reply": {
        "summary": "screen_map_find: paint: freehand (file), 14 controls",
        "status": "ok",
        "matched": true,
        "screen": "paint: freehand",
        "layer": "file",
        "kind": "pixel",
        "size": [640, 480],
        "controls": [
          {"name": "pict", "rect": [103, 0, 33, 11], "centre": [119, 5]},
          {"name": "brush", "rect": [183, 0, 41, 11], "centre": [203, 5]},
          {"name": "color", "rect": [231, 0, 41, 11], "centre": [251, 5]},
          {"name": "brush_dot", "rect": [598, 20, 3, 3], "centre": [599, 21]},
          {"name": "freehand", "rect": [618, 54, 22, 22], "centre": [629, 65]},
          {"name": "line", "rect": [594, 78, 22, 22], "centre": [605, 89]},
          {"name": "rect_filled", "rect": [606, 138, 9, 9], "centre": [610, 142]},
          {"name": "circle_filled", "rect": [630, 138, 9, 9], "centre": [634, 142]},
          {"name": "brush_grab", "rect": [594, 174, 22, 22], "centre": [605, 185]},
          {"name": "text", "rect": [618, 174, 22, 22], "centre": [629, 185]},
          {"name": "black", "rect": [596, 315, 17, 16], "centre": [604, 323]},
          {"name": "blue", "rect": [596, 337, 17, 14], "centre": [604, 344]},
          {"name": "brown", "rect": [596, 441, 17, 15], "centre": [604, 448]},
          {"name": "yellow", "rect": [620, 441, 17, 15], "centre": [628, 448]}
        ],
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 1168,
      "frame_after": 1168
    }
  ],
  "steps_total": 11,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 847,
    "stop_seq_last": 1026,
    "surveyed": 7,
    "by_cause": {"the retrace the input's post ran to,": 7},
    "unaccounted": 173
  },
  "steps_completed": 11,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**20. `run_for`**: OK boat drawn: frame 1169

<details><summary>call and reply</summary>

```json
{
  "frames": 1,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 1,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 1169,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 1027,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 1168,
  "frame_after": 1169,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**21. `perform`**: OK flip the boat: the map named paint: grab, then paint: custom brush, then brush menu, then paint: custom brush, then paint: custom brush

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "brush_grab", "button": "left"},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: grab", "seconds": 60},
    {"op": "screen_map_find"},
    {
      "op": "send_mouse",
      "x": 96,
      "y": 316,
      "button": "left",
      "action": "drag",
      "to_x": 184,
      "to_y": 399
    },
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: custom brush", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "target": "brush", "button": "left", "action": "down"},
    {"op": "screen_wait", "screen": "brush menu", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "target": "flip_horizontal", "button": "left", "action": "up"},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: custom brush", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "x": 440, "y": 357, "button": "left"},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: custom brush", "seconds": 60},
    {"op": "screen_map_find"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 19 of 19 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 1169,
      "frame_after": 1193,
      "reply": {
        "summary": "send_mouse: pointer at 605,185, program's own pointer not read; sent, reaction not checked, 24 frames to frame 1193",
        "status": "ok",
        "stop_seq": 1051,
        "cause": "<volatile>"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 1193,
      "frame_after": 1208,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1208",
        "status": "ok",
        "stop_seq": 1066,
        "cause": "<volatile>"
      }
    },
    {
      "step": 2,
      "op": "screen_wait",
      "frame_before": 1208,
      "frame_after": 1208,
      "reply": {"summary": "screen_wait screen 'paint: grab': already on screen", "status": "ok"}
    },
    {
      "step": 3,
      "op": "screen_map_find",
      "frame_before": 1208,
      "frame_after": 1208,
      "reply": {"summary": "screen_map_find: paint: grab (file), 14 controls", "status": "ok"}
    },
    {
      "step": 4,
      "op": "send_mouse",
      "frame_before": 1208,
      "frame_after": 1238,
      "reply": {
        "summary": "send_mouse: pointer at 184,399, program's own pointer not read; sent, reaction not checked, 30 frames to frame 1238",
        "status": "ok",
        "stop_seq": 1096,
        "cause": "<volatile>"
      }
    },
    {
      "step": 5,
      "op": "send_mouse",
      "frame_before": 1238,
      "frame_after": 1253,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1253",
        "status": "ok",
        "stop_seq": 1111,
        "cause": "<volatile>"
      }
    },
    {
      "step": 6,
      "op": "screen_wait",
      "frame_before": 1253,
      "frame_after": 1253,
      "reply": {"summary": "screen_wait screen 'paint: custom brush': already on screen", "status": "ok"}
    },
    {
      "step": 7,
      "op": "screen_map_find",
      "frame_before": 1253,
      "frame_after": 1253,
      "reply": {"summary": "screen_map_find: paint: custom brush (file), 14 controls", "status": "ok"}
    },
    {
      "step": 8,
      "op": "send_mouse",
      "frame_before": 1253,
      "frame_after": 1273,
      "reply": {
        "summary": "send_mouse: pointer at 203,5, program's own pointer not read; sent, reaction not checked, 20 frames to frame 1273",
        "status": "ok",
        "stop_seq": 1131,
        "cause": "<volatile>"
      }
    },
    {
      "step": 9,
      "op": "screen_wait",
      "frame_before": 1273,
      "frame_after": 1273,
      "reply": {"summary": "screen_wait screen 'brush menu': already on screen", "status": "ok"}
    },
    {
      "step": 10,
      "op": "screen_map_find",
      "frame_before": 1273,
      "frame_after": 1273,
      "reply": {"summary": "screen_map_find: brush menu (file), 2 controls", "status": "ok"}
    },
    {
      "step": 11,
      "op": "send_mouse",
      "frame_before": 1273,
      "frame_after": 1293,
      "reply": {
        "summary": "send_mouse: pointer at 269,18, program's own pointer not read; sent, reaction not checked, 20 frames to frame 1293",
        "status": "ok",
        "stop_seq": 1151,
        "cause": "<volatile>"
      }
    },
    {
      "step": 12,
      "op": "send_mouse",
      "frame_before": 1293,
      "frame_after": 1308,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1308",
        "status": "ok",
        "stop_seq": 1166,
        "cause": "<volatile>"
      }
    },
    {
      "step": 13,
      "op": "screen_wait",
      "frame_before": 1308,
      "frame_after": 1318,
      "reply": {
        "summary": "screen_wait screen 'paint: custom brush': found after 10 frames",
        "status": "ok",
        "stop_seq": 1167,
        "cause": "<volatile>"
      }
    },
    {
      "step": 14,
      "op": "screen_map_find",
      "frame_before": 1318,
      "frame_after": 1318,
      "reply": {"summary": "screen_map_find: paint: custom brush (file), 14 controls", "status": "ok"}
    },
    {
      "step": 15,
      "op": "send_mouse",
      "frame_before": 1318,
      "frame_after": 1339,
      "reply": {
        "summary": "send_mouse: pointer at 440,357, program's own pointer not read; sent, reaction not checked, 21 frames to frame 1339",
        "status": "ok",
        "stop_seq": 1188,
        "cause": "<volatile>"
      }
    },
    {
      "step": 16,
      "op": "send_mouse",
      "frame_before": 1339,
      "frame_after": 1354,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1354",
        "status": "ok",
        "stop_seq": 1203,
        "cause": "<volatile>"
      }
    },
    {
      "step": 17,
      "op": "screen_wait",
      "frame_before": 1354,
      "frame_after": 1354,
      "reply": {"summary": "screen_wait screen 'paint: custom brush': already on screen", "status": "ok"}
    },
    {
      "step": 18,
      "op": "screen_map_find",
      "reply": {
        "summary": "screen_map_find: paint: custom brush (file), 14 controls",
        "status": "ok",
        "matched": true,
        "screen": "paint: custom brush",
        "layer": "file",
        "kind": "pixel",
        "size": [640, 480],
        "controls": [
          {"name": "pict", "rect": [103, 0, 33, 11], "centre": [119, 5]},
          {"name": "brush", "rect": [183, 0, 41, 11], "centre": [203, 5]},
          {"name": "color", "rect": [231, 0, 41, 11], "centre": [251, 5]},
          {"name": "brush_dot", "rect": [598, 20, 3, 3], "centre": [599, 21]},
          {"name": "freehand", "rect": [618, 54, 22, 22], "centre": [629, 65]},
          {"name": "line", "rect": [594, 78, 22, 22], "centre": [605, 89]},
          {"name": "rect_filled", "rect": [606, 138, 9, 9], "centre": [610, 142]},
          {"name": "circle_filled", "rect": [630, 138, 9, 9], "centre": [634, 142]},
          {"name": "brush_grab", "rect": [594, 174, 22, 22], "centre": [605, 185]},
          {"name": "text", "rect": [618, 174, 22, 22], "centre": [629, 185]},
          {"name": "black", "rect": [596, 315, 17, 16], "centre": [604, 323]},
          {"name": "blue", "rect": [596, 337, 17, 14], "centre": [604, 344]},
          {"name": "brown", "rect": [596, 441, 17, 15], "centre": [604, 448]},
          {"name": "yellow", "rect": [620, 441, 17, 15], "centre": [628, 448]}
        ],
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 1354,
      "frame_after": 1354
    }
  ],
  "steps_total": 19,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 1028,
    "stop_seq_last": 1203,
    "surveyed": 10,
    "by_cause": {
      "the retrace the input's post ran to,": 9,
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 1
    },
    "unaccounted": 166
  },
  "steps_completed": 19,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**22. `run_for`**: OK boat flipped: frame 1355

<details><summary>call and reply</summary>

```json
{
  "frames": 1,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 1,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 1355,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 1204,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 1354,
  "frame_after": 1355,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**23. `perform`**: OK Pict, and the brush put down: the map named pict menu, then paint: custom brush, then paint: freehand

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "target": "pict", "button": "left", "action": "down"},
    {"op": "screen_wait", "screen": "pict menu", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "button": "left", "action": "up"},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: custom brush", "seconds": 60},
    {"op": "screen_map_find"},
    {"op": "send_mouse", "target": "brush_dot", "button": "left"},
    {"op": "send_mouse", "target": "freehand", "button": "left"},
    {"op": "send_mouse", "x": 610, "y": 300},
    {"op": "screen_wait", "screen": "paint: freehand", "seconds": 60},
    {"op": "screen_map_find"}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 12 of 12 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 1355,
      "frame_after": 1374,
      "reply": {
        "summary": "send_mouse: pointer at 119,5, program's own pointer not read; sent, reaction not checked, 19 frames to frame 1374",
        "status": "ok",
        "stop_seq": 1223,
        "cause": "<volatile>"
      }
    },
    {
      "step": 1,
      "op": "screen_wait",
      "frame_before": 1374,
      "frame_after": 1374,
      "reply": {"summary": "screen_wait screen 'pict menu': already on screen", "status": "ok"}
    },
    {
      "step": 2,
      "op": "screen_map_find",
      "frame_before": 1374,
      "frame_after": 1374,
      "reply": {"summary": "screen_map_find: pict menu (file), 1 control", "status": "ok"}
    },
    {
      "step": 3,
      "op": "send_mouse",
      "frame_before": 1374,
      "frame_after": 1389,
      "reply": {
        "summary": "send_mouse: pointer at 119,5; sent, reaction not checked, 15 frames to frame 1389",
        "status": "ok",
        "stop_seq": 1238,
        "cause": "<volatile>"
      }
    },
    {
      "step": 4,
      "op": "send_mouse",
      "frame_before": 1389,
      "frame_after": 1404,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1404",
        "status": "ok",
        "stop_seq": 1253,
        "cause": "<volatile>"
      }
    },
    {
      "step": 5,
      "op": "screen_wait",
      "frame_before": 1404,
      "frame_after": 1404,
      "reply": {"summary": "screen_wait screen 'paint: custom brush': already on screen", "status": "ok"}
    },
    {
      "step": 6,
      "op": "screen_map_find",
      "frame_before": 1404,
      "frame_after": 1404,
      "reply": {"summary": "screen_map_find: paint: custom brush (file), 14 controls", "status": "ok"}
    },
    {
      "step": 7,
      "op": "send_mouse",
      "frame_before": 1404,
      "frame_after": 1429,
      "reply": {
        "summary": "send_mouse: pointer at 599,21, program's own pointer not read; sent, reaction not checked, 25 frames to frame 1429",
        "status": "ok",
        "stop_seq": 1278,
        "cause": "<volatile>"
      }
    },
    {
      "step": 8,
      "op": "send_mouse",
      "frame_before": 1429,
      "frame_after": 1454,
      "reply": {
        "summary": "send_mouse: pointer at 629,65, program's own pointer not read; sent, reaction not checked, 25 frames to frame 1454",
        "status": "ok",
        "stop_seq": 1303,
        "cause": "<volatile>"
      }
    },
    {
      "step": 9,
      "op": "send_mouse",
      "frame_before": 1454,
      "frame_after": 1469,
      "reply": {
        "summary": "send_mouse: pointer at 610,300, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1469",
        "status": "ok",
        "stop_seq": 1318,
        "cause": "<volatile>"
      }
    },
    {
      "step": 10,
      "op": "screen_wait",
      "frame_before": 1469,
      "frame_after": 1469,
      "reply": {"summary": "screen_wait screen 'paint: freehand': already on screen", "status": "ok"}
    },
    {
      "step": 11,
      "op": "screen_map_find",
      "reply": {
        "summary": "screen_map_find: paint: freehand (file), 14 controls",
        "status": "ok",
        "matched": true,
        "screen": "paint: freehand",
        "layer": "file",
        "kind": "pixel",
        "size": [640, 480],
        "controls": [
          {"name": "pict", "rect": [103, 0, 33, 11], "centre": [119, 5]},
          {"name": "brush", "rect": [183, 0, 41, 11], "centre": [203, 5]},
          {"name": "color", "rect": [231, 0, 41, 11], "centre": [251, 5]},
          {"name": "brush_dot", "rect": [598, 20, 3, 3], "centre": [599, 21]},
          {"name": "freehand", "rect": [618, 54, 22, 22], "centre": [629, 65]},
          {"name": "line", "rect": [594, 78, 22, 22], "centre": [605, 89]},
          {"name": "rect_filled", "rect": [606, 138, 9, 9], "centre": [610, 142]},
          {"name": "circle_filled", "rect": [630, 138, 9, 9], "centre": [634, 142]},
          {"name": "brush_grab", "rect": [594, 174, 22, 22], "centre": [605, 185]},
          {"name": "text", "rect": [618, 174, 22, 22], "centre": [629, 185]},
          {"name": "black", "rect": [596, 315, 17, 16], "centre": [604, 323]},
          {"name": "blue", "rect": [596, 337, 17, 14], "centre": [604, 344]},
          {"name": "brown", "rect": [596, 441, 17, 15], "centre": [604, 448]},
          {"name": "yellow", "rect": [620, 441, 17, 15], "centre": [628, 448]}
        ],
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 1469,
      "frame_after": 1469
    }
  ],
  "steps_total": 12,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 1205,
    "stop_seq_last": 1318,
    "surveyed": 6,
    "by_cause": {"the retrace the input's post ran to,": 6},
    "unaccounted": 108
  },
  "steps_completed": 12,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**24. `run_for`**: OK last frame: frame 1470

<details><summary>call and reply</summary>

```json
{
  "frames": 1,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 1,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 1470,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 1319,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 1469,
  "frame_after": 1470,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**25. `screen_view`**: OK word row: the row reads frame x 4, then orange x 37, then black x 4, then orange x 3, then black x 2, then orange x 6, then black x 5, then orange x 4, then black x 5, then orange x 518, then frame x 4

<details><summary>call and reply</summary>

```json
{
  "crop": [0, 57, 592, 1],
  "scale": 1,
  "dest": "./tmp/demos/dpaint_maps/row-57.png",
  "attach": false
}
```

```json
{
  "summary": "screen_view M_EGA: 592x1 at [0, 57] pixels; 592x1 PNG x1, not inlined",
  "status": "ok",
  "vga_mode": "M_EGA",
  "kind": "pixel",
  "width": 640,
  "height": 480,
  "mode": "render",
  "crop": [0, 57, 592, 1],
  "screen_indexed": true,
  "entries": 256,
  "image": {
    "path": "./tmp/demos/dpaint_maps/row-57.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 592,
    "height": 1,
    "scale": 1,
    "indexed": true,
    "inline": false,
    "not_inlined": "attach=false"
  },
  "display_start": "0h",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**26. `screen_view`**: OK sun row: the row reads frame x 4, then orange x 239, then yellow x 107, then orange x 238, then frame x 4

<details><summary>call and reply</summary>

```json
{
  "crop": [0, 230, 592, 1],
  "scale": 1,
  "dest": "./tmp/demos/dpaint_maps/row-230.png",
  "attach": false
}
```

```json
{
  "summary": "screen_view M_EGA: 592x1 at [0, 230] pixels; 592x1 PNG x1, not inlined",
  "status": "ok",
  "vga_mode": "M_EGA",
  "kind": "pixel",
  "width": 640,
  "height": 480,
  "mode": "render",
  "crop": [0, 230, 592, 1],
  "screen_indexed": true,
  "entries": 256,
  "image": {
    "path": "./tmp/demos/dpaint_maps/row-230.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 592,
    "height": 1,
    "scale": 1,
    "indexed": true,
    "inline": false,
    "not_inlined": "attach=false"
  },
  "display_start": "0h",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**27. `screen_view`**: OK glint row: the row reads frame x 4, then blue x 252, then yellow x 81, then blue x 251, then frame x 4

<details><summary>call and reply</summary>

```json
{
  "crop": [0, 272, 592, 1],
  "scale": 1,
  "dest": "./tmp/demos/dpaint_maps/row-272.png",
  "attach": false
}
```

```json
{
  "summary": "screen_view M_EGA: 592x1 at [0, 272] pixels; 592x1 PNG x1, not inlined",
  "status": "ok",
  "vga_mode": "M_EGA",
  "kind": "pixel",
  "width": 640,
  "height": 480,
  "mode": "render",
  "crop": [0, 272, 592, 1],
  "screen_indexed": true,
  "entries": 256,
  "image": {
    "path": "./tmp/demos/dpaint_maps/row-272.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 592,
    "height": 1,
    "scale": 1,
    "indexed": true,
    "inline": false,
    "not_inlined": "attach=false"
  },
  "display_start": "0h",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**28. `screen_view`**: OK sail row: the row reads frame x 4, then blue x 136, then black x 1, then blue x 19, then yellow x 1, then blue x 258, then yellow x 1, then blue x 20, then black x 1, then blue x 147, then frame x 4

<details><summary>call and reply</summary>

```json
{
  "crop": [0, 350, 592, 1],
  "scale": 1,
  "dest": "./tmp/demos/dpaint_maps/row-350.png",
  "attach": false
}
```

```json
{
  "summary": "screen_view M_EGA: 592x1 at [0, 350] pixels; 592x1 PNG x1, not inlined",
  "status": "ok",
  "vga_mode": "M_EGA",
  "kind": "pixel",
  "width": 640,
  "height": 480,
  "mode": "render",
  "crop": [0, 350, 592, 1],
  "screen_indexed": true,
  "entries": 256,
  "image": {
    "path": "./tmp/demos/dpaint_maps/row-350.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 592,
    "height": 1,
    "scale": 1,
    "indexed": true,
    "inline": false,
    "not_inlined": "attach=false"
  },
  "display_start": "0h",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**29. `screen_view`**: OK hull row: the row reads frame x 4, then blue x 96, then black x 81, then blue x 219, then black x 81, then blue x 107, then frame x 4

<details><summary>call and reply</summary>

```json
{
  "crop": [0, 388, 592, 1],
  "scale": 1,
  "dest": "./tmp/demos/dpaint_maps/row-388.png",
  "attach": false
}
```

```json
{
  "summary": "screen_view M_EGA: 592x1 at [0, 388] pixels; 592x1 PNG x1, not inlined",
  "status": "ok",
  "vga_mode": "M_EGA",
  "kind": "pixel",
  "width": 640,
  "height": 480,
  "mode": "render",
  "crop": [0, 388, 592, 1],
  "screen_indexed": true,
  "entries": 256,
  "image": {
    "path": "./tmp/demos/dpaint_maps/row-388.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 592,
    "height": 1,
    "scale": 1,
    "indexed": true,
    "inline": false,
    "not_inlined": "attach=false"
  },
  "display_start": "0h",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**30. `screen_view`**: OK screen: mode M_EGA, 640x480 by palette index

<details><summary>call and reply</summary>

```json
{
  "dest": "./tmp/demos/dpaint_maps/screen.png"
}
```

```json
{
  "summary": "screen_view M_EGA: 640x480 at [0, 0] pixels; 640x480 PNG x1, inline",
  "status": "ok",
  "vga_mode": "M_EGA",
  "kind": "pixel",
  "width": 640,
  "height": 480,
  "mode": "render",
  "crop": [0, 0, 640, 480],
  "screen_indexed": true,
  "entries": 256,
  "image": {
    "path": "./tmp/demos/dpaint_maps/screen.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 640,
    "height": 480,
    "scale": 1,
    "indexed": true,
    "inline": true
  },
  "display_start": "0h",
  "session": {"alive": true, "running": false, "altered": false}
}
```

Also attached: image/png.

</details>

**31. `close`**: OK close: closed: quit

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "close: quit, exit code 0",
  "status": "ok",
  "closed": true,
  "pid": "<volatile>",
  "cwd": "~/.local/share/scry-bench/deluxe-paint/dpaint2",
  "conf": "./demos/dpaint_maps/dpaint-maps.conf",
  "conf_digest": "daae6ab9a0232442",
  "watched": true,
  "bound_s": 900,
  "elapsed_s": "<volatile>",
  "captures": "./tmp/demos/dpaint_maps/video",
  "state_dir": "./tmp/demos/dpaint_maps/dpaint-maps-states",
  "ended_by": "quit",
  "exit_code": 0,
  "omitted": ["stdout_tail", "errorlog_tail"],
  "how": "close(detail=True) keeps the emulator's last words on a clean quit too; once a close has answered its output is gone (the logfile stays at its path)",
  "draft": "<volatile>",
  "session": {"alive": false, "running": false, "altered": false}
}
```

</details>
