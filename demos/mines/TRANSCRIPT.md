Every call of the run with its reply, in order: 47 calls. `<volatile>` stands for a value that changes from run to run, and `<host>` for one this host decides.

**1. `start`**: OK start: shared DOSBox-X, parked at the debugger before DOS boots

<details><summary>call and reply</summary>

```json
{
  "shared": true,
  "background": true,
  "display": "<host>",
  "conf": "./demos/mines/mines.conf",
  "cwd": "./demos/mines",
  "session_seconds": 900,
  "program": "MINES.COM",
  "break_on_int3": true,
  "logfile": "./tmp/demos/mines/mines-e9.log",
  "state_dir": "./tmp/demos/mines/mines-states",
  "capture_video": true,
  "captures_dir": "<host>"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "pid": "<volatile>",
  "cwd": "./demos/mines",
  "conf": "./demos/mines/mines.conf",
  "conf_digest": "d7ad5cdd0a4642de",
  "watched": true,
  "bound_s": 900,
  "elapsed_s": "<volatile>",
  "captures": "./tmp/demos/mines/video",
  "state_dir": "./tmp/demos/mines/mines-states",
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
  "logfile": "./tmp/demos/mines/mines-e9.log",
  "declarations": {
    "rearm": {"rearmed": [], "stale": [], "unresolved": [], "ambiguous": [], "unarmable": []}
  },
  "kept": "1 saved for `promote`",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**2. `resume`**: OK ready: the program's own int 3, in VBE mode 103h, loaded at 08DF

<details><summary>call and reply</summary>

```json
{
  "seconds": 60
}
```

```json
{
  "summary": "resume: OTHER_STOP, stopped at 08DF:00000129",
  "status": "ok",
  "verdict": "OTHER_STOP",
  "omitted": ["output", "output_chars", "clipped"],
  "how": "detail=True adds what the debugger printed for this command",
  "waited_s": "<volatile>",
  "pc": "08DF:00000129",
  "cpu_mode": "real",
  "frame": 0,
  "regs": {
    "EAX": "0x00000004",
    "EBX": "0x00020003",
    "ECX": "0x00000190",
    "EDX": "0x0000012c",
    "ESI": "0x00000e83",
    "EDI": "0x00001835",
    "EBP": "0x0000091c",
    "ESP": "0x0000fffe",
    "EIP": "0x00000129",
    "CS": "0x08df",
    "DS": "0x08df",
    "ES": "0x08df",
    "FS": "0x0000",
    "GS": "0x0000",
    "SS": "0x08df"
  },
  "watches": [],
  "cause": "most likely the held `BPINT 03`: the guest is at `int 03`, at 08DF:00000129",
  "e9": {
    "lines_total": 2,
    "truncated": false,
    "lines": ["Bochs port E9h: STUB  . scry device=present proto=7 motion=1", "Bochs port E9h: MINES ready"],
    "mark": "<volatile>"
  },
  "stop_seq": 2,
  "instruction": {
    "address": "08DF:00000129",
    "bytes": "CD03",
    "text": "int 3",
    "flow": "call",
    "code_bits": 16,
    "bytes_from": "memory",
    "note": "breakpoint (0x03)",
    "symbol": {"available": false, "why": "no symbol table is loaded"},
    "delta": {"available": false, "why": "no symbol table is loaded"}
  },
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**3. `symbols_load`**: OK symbols: 141 symbols placed at base 0x00008df0

<details><summary>call and reply</summary>

```json
{
  "path": "./demos/mines/mines.sym",
  "base": "0x8df0"
}
```

```json
{
  "summary": "symbols_load: 141 loaded of 141 parsed, base 0x00008df0, not checked against a build: no executable named mines.exe beside the table, so it could not be checked against its build",
  "status": "ok",
  "base": "0x00008df0",
  "limit": {
    "available": false,
    "why": "no descriptor was read: the base was given, or each section has its own"
  },
  "descriptor": {
    "available": false,
    "why": "no descriptor was read: the base was given, or each section has its own"
  },
  "declarations": {"rearmed": [], "stale": [], "unresolved": [], "ambiguous": [], "unarmable": []},
  "pending": false,
  "checked": {
    "available": false,
    "why": "no executable named mines.exe beside the table, so it could not be checked against its build"
  },
  "base_from": "caller",
  "parsed": 141,
  "kept": 141,
  "excluded_sections": 0,
  "excluded_pattern": 0,
  "excluded_unplaceable": 0,
  "unencodable": [],
  "unencodable_total": 0,
  "truncated_names": 3,
  "disambiguated": 0,
  "renamed": 3,
  "unreadable": 0,
  "overlay_idle": 0,
  "table_mode": "replaced",
  "table_total": 141,
  "loaded": 141,
  "bytes": 2822,
  "symbols_typed": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**4. `screen_map_write`**: OK map: 5 screens and 8 controls loaded

<details><summary>call and reply</summary>

```json
{
  "method": "load",
  "path": "./demos/mines/mines-screen-map.json"
}
```

```json
{
  "summary": "screen_map_write load: 5 screens, 8 controls of mines",
  "status": "ok",
  "path": "./demos/mines/mines-screen-map.json",
  "application": "mines",
  "mode": "verified",
  "screens": 5,
  "controls": 8,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**5. `run_to`**: OK title: the game's loop reached: the title drawn and the pointer up

<details><summary>call and reply</summary>

```json
{
  "ref": "main_loop",
  "control": "retrace",
  "seconds": 60
}
```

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

**6. `screen_map_find`**: OK is title: the title screen, its controls start

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "screen_map_find: title (file), 1 control",
  "status": "ok",
  "matched": true,
  "screen": "title",
  "layer": "file",
  "kind": "pixel",
  "size": [800, 600],
  "controls": [
    {"name": "start", "rect": [216, 300, 368, 32], "centre": [400, 316]}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**7. `debug`**: OK film sound on: the mixer writes the film's sound from here

<details><summary>call and reply</summary>

```json
{
  "command": "CAPTURE WAV ON"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "command": "CAPTURE WAV ON",
  "output": "<volatile>",
  "clipped": false,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**8. `run_for`**: OK title hold: 60 retraces with the title up

<details><summary>call and reply</summary>

```json
{
  "frames": 60,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 60,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 62,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 4,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 2,
  "frame_after": 62,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**9. `send_mouse`**: OK play: a click on the title started a beginner's game

<details><summary>call and reply</summary>

```json
{
  "target": "start",
  "button": "left",
  "expect": "NEW 9 9 10$"
}
```

```json
{
  "summary": "send_mouse: pointer at 400,316, program's own pointer not read; reaction seen, 21 frames to frame 83",
  "status": "ok",
  "x": 400,
  "y": 316,
  "units": "screen",
  "button": "left",
  "action": "click",
  "route": "guest",
  "pointer": {
    "screen": {"x": 400, "y": 316, "width": 800, "height": 600},
    "mouse": {"x": 400, "y": 316, "max_x": 799, "max_y": 599},
    "buttons": [],
    "bios_mode": "0x6b",
    "vbe_mode": "0x103"
  },
  "driver_arrived": true,
  "polls": 21,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "stop_seq": 25,
  "frame": 83,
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
    "EDI": "0x000017d1",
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
    "lines_total": "<volatile>",
    "truncated": false,
    "lines": ["Bochs port E9h: NEW 9 9 10"],
    "mark": "<volatile>"
  },
  "motion": true,
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "NEW 9 9 10$",
    "verdict": "TARGET",
    "line": "Bochs port E9h: NEW 9 9 10",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "start",
  "screen": "title",
  "identified_at_stop": 3,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**10. `run_to`**: OK board drawn: the board drawn

<details><summary>call and reply</summary>

```json
{
  "ref": "main_loop",
  "control": "retrace",
  "seconds": 60
}
```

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
  "frame": 83,
  "regs": {
    "EAX": "0x00000000",
    "EBX": "0x00000000",
    "ECX": "0x00000000",
    "EDX": "0x00000000",
    "ESI": "0x000017d5",
    "EDI": "0x000017d1",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 26,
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

**11. `screen_map_find`**: OK is board: the board screen, its controls game

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "screen_map_find: board (file), 1 control",
  "status": "ok",
  "matched": true,
  "screen": "board",
  "layer": "file",
  "kind": "pixel",
  "size": [800, 600],
  "controls": [
    {"name": "game", "rect": [4, 0, 48, 24], "centre": [28, 12]}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**12. `perform`**: OK menu walk: the pointer walked 3 moves

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 304, "y": 237},
    {"op": "send_mouse", "x": 124, "y": 91},
    {"op": "send_mouse", "x": 28, "y": 12}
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
      "frame_before": 83,
      "frame_after": 98,
      "reply": {
        "summary": "send_mouse: pointer at 304,237, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 98",
        "status": "ok",
        "stop_seq": 41,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 98,
      "frame_after": 113,
      "reply": {
        "summary": "send_mouse: pointer at 124,91, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 113",
        "status": "ok",
        "stop_seq": 56,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 2,
      "op": "send_mouse",
      "reply": {
        "summary": "send_mouse: pointer at 28,12, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 128",
        "status": "ok",
        "x": 28,
        "y": 12,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 28, "y": 12, "width": 800, "height": 600},
          "mouse": {"x": 28, "y": 12, "max_x": 799, "max_y": 599},
          "buttons": [],
          "bios_mode": "0x6b",
          "vbe_mode": "0x103"
        },
        "driver_arrived": true,
        "polls": 15,
        "pc": "08DF:00000E08",
        "cpu_mode": "real",
        "stop_seq": 71,
        "frame": 128,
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
          "EDI": "0x000017d1",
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
        "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
        "motion": true,
        "verify": {
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 113,
      "frame_after": 128
    }
  ],
  "steps_total": 3,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 27,
    "stop_seq_last": 71,
    "surveyed": 3,
    "by_cause": {
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 3
    },
    "unaccounted": 42
  },
  "steps_completed": 3,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**13. `send_mouse`**: OK menu: Game opened the menu

<details><summary>call and reply</summary>

```json
{
  "target": "game",
  "button": "left",
  "expect": "MENU OPEN$"
}
```

```json
{
  "summary": "send_mouse: pointer at 28,12, program's own pointer not read; reaction seen, 25 frames to frame 153",
  "status": "ok",
  "x": 28,
  "y": 12,
  "units": "screen",
  "button": "left",
  "action": "click",
  "route": "guest",
  "pointer": {
    "screen": {"x": 28, "y": 12, "width": 800, "height": 600},
    "mouse": {"x": 28, "y": 12, "max_x": 799, "max_y": 599},
    "buttons": [],
    "bios_mode": "0x6b",
    "vbe_mode": "0x103"
  },
  "driver_arrived": true,
  "polls": 25,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "stop_seq": 96,
  "frame": 153,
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
    "EDI": "0x000017d1",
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
    "lines_total": "<volatile>",
    "truncated": false,
    "lines": ["Bochs port E9h: MENU OPEN"],
    "mark": "<volatile>"
  },
  "motion": true,
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "MENU OPEN$",
    "verdict": "TARGET",
    "line": "Bochs port E9h: MENU OPEN",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "game",
  "screen": "board",
  "identified_at_stop": 26,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**14. `run_to`**: OK menu drawn: the menu drawn

<details><summary>call and reply</summary>

```json
{
  "ref": "main_loop",
  "control": "retrace",
  "seconds": 60
}
```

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
  "frame": 153,
  "regs": {
    "EAX": "0x00000000",
    "EBX": "0x00000000",
    "ECX": "0x00000000",
    "EDX": "0x00000000",
    "ESI": "0x000017d5",
    "EDI": "0x000017d1",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 97,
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

**15. `screen_map_find`**: OK is menu: the menu screen, its controls new game, beginner, intermediate, expert

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "screen_map_find: menu (file), 4 controls",
  "status": "ok",
  "matched": true,
  "screen": "menu",
  "layer": "file",
  "kind": "pixel",
  "size": [800, 600],
  "controls": [
    {"name": "new game", "rect": [2, 26, 164, 24], "centre": [84, 38]},
    {"name": "beginner", "rect": [2, 50, 164, 24], "centre": [84, 62]},
    {"name": "intermediate", "rect": [2, 74, 164, 24], "centre": [84, 86]},
    {"name": "expert", "rect": [2, 98, 164, 24], "centre": [84, 110]}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**16. `perform`**: OK level walk: the pointer walked 2 moves

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 56, "y": 37},
    {"op": "send_mouse", "x": 84, "y": 62}
  ],
  "summaries": true
}
```

```json
{
  "summary": "perform: 2 of 2 steps",
  "status": "ok",
  "ran": [
    {
      "step": 0,
      "op": "send_mouse",
      "frame_before": 153,
      "frame_after": 168,
      "reply": {
        "summary": "send_mouse: pointer at 56,37, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 168",
        "status": "ok",
        "stop_seq": 112,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "reply": {
        "summary": "send_mouse: pointer at 84,62, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 183",
        "status": "ok",
        "x": 84,
        "y": 62,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 84, "y": 62, "width": 800, "height": 600},
          "mouse": {"x": 84, "y": 62, "max_x": 799, "max_y": 599},
          "buttons": [],
          "bios_mode": "0x6b",
          "vbe_mode": "0x103"
        },
        "driver_arrived": true,
        "polls": 15,
        "pc": "08DF:00000E08",
        "cpu_mode": "real",
        "stop_seq": 127,
        "frame": 183,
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
          "EDI": "0x000017d1",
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
        "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
        "motion": true,
        "verify": {
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 168,
      "frame_after": 183
    }
  ],
  "steps_total": 2,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 98,
    "stop_seq_last": 127,
    "surveyed": 2,
    "by_cause": {
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 2
    },
    "unaccounted": 28
  },
  "steps_completed": 2,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**17. `send_mouse`**: OK level: Beginner started a new beginner's game

<details><summary>call and reply</summary>

```json
{
  "target": "beginner",
  "button": "left",
  "expect": "NEW 9 9 10$"
}
```

```json
{
  "summary": "send_mouse: pointer at 84,62, program's own pointer not read; reaction seen, 25 frames to frame 208",
  "status": "ok",
  "x": 84,
  "y": 62,
  "units": "screen",
  "button": "left",
  "action": "click",
  "route": "guest",
  "pointer": {
    "screen": {"x": 84, "y": 62, "width": 800, "height": 600},
    "mouse": {"x": 84, "y": 62, "max_x": 799, "max_y": 599},
    "buttons": [],
    "bios_mode": "0x6b",
    "vbe_mode": "0x103"
  },
  "driver_arrived": true,
  "polls": 25,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "stop_seq": 152,
  "frame": 208,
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
    "EDI": "0x000017d1",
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
    "lines_total": "<volatile>",
    "truncated": false,
    "lines": ["Bochs port E9h: MENU CLOSE", "Bochs port E9h: NEW 9 9 10"],
    "mark": "<volatile>"
  },
  "motion": true,
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "NEW 9 9 10$",
    "verdict": "TARGET",
    "line": "Bochs port E9h: NEW 9 9 10",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "beginner",
  "screen": "menu",
  "identified_at_stop": 97,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**18. `run_to`**: OK board again: the new board drawn

<details><summary>call and reply</summary>

```json
{
  "ref": "main_loop",
  "control": "retrace",
  "seconds": 60
}
```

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
  "frame": 208,
  "regs": {
    "EAX": "0x00000000",
    "EBX": "0x00000000",
    "ECX": "0x00000000",
    "EDX": "0x00000000",
    "ESI": "0x000017d5",
    "EDI": "0x000017d1",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 153,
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

**19. `screen_map_find`**: OK is board again: the board screen, its controls game

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "screen_map_find: board (file), 1 control",
  "status": "ok",
  "matched": true,
  "screen": "board",
  "layer": "file",
  "kind": "pixel",
  "size": [800, 600],
  "controls": [
    {"name": "game", "rect": [4, 0, 48, 24], "centre": [28, 12]}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**20. `read_memory`**: OK size: rows 9, cols 9

<details><summary>call and reply</summary>

```json
{
  "ref": "rows",
  "length": 2
}
```

```json
{
  "summary": "read_memory rows: 2 bytes at 08DF:00000FFF: 0909",
  "status": "ok",
  "ref": "rows",
  "seg_off": "08DF:00000FFF",
  "length": 2,
  "hex": "0909",
  "addr": "0x00009def",
  "names": [
    {"field": "given.ref", "number": "0x00009def", "kind": "symbol", "name": "rows"}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**21. `read_memory`**: OK mines: mines at 0,3, 1,2, 1,4, 2,0, 5,4, 6,5, 6,8, 7,2, 8,0, 8,3

<details><summary>call and reply</summary>

```json
{
  "ref": "mines",
  "length": 81
}
```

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

**22. `run_for`**: OK mines hold: 90 retraces with the board up while its mines are read

<details><summary>call and reply</summary>

```json
{
  "frames": 90,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 90,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 298,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 154,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 208,
  "frame_after": 298,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**23. `read_memory`**: OK origin: the board's top-left corner at pixel 292,192

<details><summary>call and reply</summary>

```json
{
  "ref": "board_x",
  "length": 4
}
```

```json
{
  "summary": "read_memory board_x: 4 bytes at 08DF:00001001: 2401c000",
  "status": "ok",
  "ref": "board_x",
  "seg_off": "08DF:00001001",
  "length": 4,
  "hex": "2401c000",
  "addr": "0x00009df1",
  "names": [
    {"field": "given.ref", "number": "0x00009df1", "kind": "symbol", "name": "board_x"}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**24. `perform`**: OK safe walk: the pointer walked 3 moves

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 141, "y": 99},
    {"op": "send_mouse", "x": 247, "y": 167},
    {"op": "send_mouse", "x": 304, "y": 204}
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
      "frame_before": 298,
      "frame_after": 309,
      "reply": {
        "summary": "send_mouse: pointer at 141,99, program's own pointer not read; no button pressed; sent, reaction not checked, 11 frames to frame 309",
        "status": "ok",
        "stop_seq": 165,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 309,
      "frame_after": 324,
      "reply": {
        "summary": "send_mouse: pointer at 247,167, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 324",
        "status": "ok",
        "stop_seq": 180,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 2,
      "op": "send_mouse",
      "reply": {
        "summary": "send_mouse: pointer at 304,204, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 339",
        "status": "ok",
        "x": 304,
        "y": 204,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 304, "y": 204, "width": 800, "height": 600},
          "mouse": {"x": 304, "y": 204, "max_x": 799, "max_y": 599},
          "buttons": [],
          "bios_mode": "0x6b",
          "vbe_mode": "0x103"
        },
        "driver_arrived": true,
        "polls": 15,
        "pc": "08DF:00000E08",
        "cpu_mode": "real",
        "stop_seq": 195,
        "frame": 339,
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
          "EDI": "0x000017d1",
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
        "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
        "motion": true,
        "verify": {
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 324,
      "frame_after": 339
    }
  ],
  "steps_total": 3,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 155,
    "stop_seq_last": 195,
    "surveyed": 3,
    "by_cause": {
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 3
    },
    "unaccounted": 38
  },
  "steps_completed": 3,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**25. `send_mouse`**: OK safe: a left click on the safe cell at 0,0: the game revealed it

<details><summary>call and reply</summary>

```json
{
  "x": 304,
  "y": 204,
  "button": "left",
  "expect": "REVEAL 0 0 "
}
```

```json
{
  "summary": "send_mouse: pointer at 304,204, program's own pointer not read; reaction seen, 25 frames to frame 364",
  "status": "ok",
  "x": 304,
  "y": 204,
  "units": "screen",
  "button": "left",
  "action": "click",
  "route": "guest",
  "pointer": {
    "screen": {"x": 304, "y": 204, "width": 800, "height": 600},
    "mouse": {"x": 304, "y": 204, "max_x": 799, "max_y": 599},
    "buttons": [],
    "bios_mode": "0x6b",
    "vbe_mode": "0x103"
  },
  "driver_arrived": true,
  "polls": 25,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "stop_seq": 220,
  "frame": 364,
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
    "lines_total": "<volatile>",
    "truncated": false,
    "lines": ["Bochs port E9h: REVEAL 0 0 4"],
    "mark": "<volatile>"
  },
  "motion": true,
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "REVEAL 0 0 ",
    "verdict": "TARGET",
    "line": "Bochs port E9h: REVEAL 0 0 4",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**26. `run_to`**: OK safe drawn: the first safe cell and its neighbours opened

<details><summary>call and reply</summary>

```json
{
  "ref": "main_loop",
  "control": "retrace",
  "seconds": 60
}
```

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
  "frame": 364,
  "regs": {
    "EAX": "0x00000000",
    "EBX": "0x00000000",
    "ECX": "0x00000000",
    "EDX": "0x00000000",
    "ESI": "0x000017d5",
    "EDI": "0x000013f0",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 221,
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

**27. `perform`**: OK clear a: 5 clicks, the pointer walked to each: every cell they open is safe

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 328, "y": 204},
    {"op": "send_mouse", "x": 352, "y": 204},
    {"op": "send_mouse", "x": 352, "y": 204, "button": "left", "expect": "REVEAL 0 2 "},
    {"op": "send_mouse", "x": 376, "y": 204},
    {"op": "send_mouse", "x": 400, "y": 204},
    {"op": "send_mouse", "x": 400, "y": 204, "button": "left", "expect": "REVEAL 0 4 "},
    {"op": "send_mouse", "x": 424, "y": 204, "button": "left", "expect": "REVEAL 0 5 "},
    {"op": "send_mouse", "x": 448, "y": 204, "button": "left", "expect": "REVEAL 0 6 "},
    {"op": "send_mouse", "x": 412, "y": 216},
    {"op": "send_mouse", "x": 376, "y": 228},
    {"op": "send_mouse", "x": 376, "y": 228, "button": "left", "expect": "REVEAL 1 3 "}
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

**28. `perform`**: OK clear b: 6 clicks, the pointer walked to each: every cell they open is safe

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 382, "y": 259},
    {"op": "send_mouse", "x": 394, "y": 317},
    {"op": "send_mouse", "x": 400, "y": 348},
    {"op": "send_mouse", "x": 400, "y": 348, "button": "left", "expect": "REVEAL 6 4 "},
    {"op": "send_mouse", "x": 424, "y": 348},
    {"op": "send_mouse", "x": 448, "y": 348},
    {"op": "send_mouse", "x": 448, "y": 348, "button": "left", "expect": "REVEAL 6 6 "},
    {"op": "send_mouse", "x": 472, "y": 348, "button": "left", "expect": "REVEAL 6 7 "},
    {"op": "send_mouse", "x": 447, "y": 354},
    {"op": "send_mouse", "x": 401, "y": 366},
    {"op": "send_mouse", "x": 376, "y": 372},
    {"op": "send_mouse", "x": 376, "y": 372, "button": "left", "expect": "REVEAL 7 3 "},
    {"op": "send_mouse", "x": 400, "y": 372, "button": "left", "expect": "REVEAL 7 4 "},
    {"op": "send_mouse", "x": 424, "y": 372, "button": "left", "expect": "REVEAL 7 5 "}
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
      "frame_before": 579,
      "frame_after": 594,
      "reply": {
        "summary": "send_mouse: pointer at 382,259, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 594",
        "status": "ok",
        "stop_seq": 451,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 594,
      "frame_after": 609,
      "reply": {
        "summary": "send_mouse: pointer at 394,317, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 609",
        "status": "ok",
        "stop_seq": 466,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 2,
      "op": "send_mouse",
      "frame_before": 609,
      "frame_after": 624,
      "reply": {
        "summary": "send_mouse: pointer at 400,348, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 624",
        "status": "ok",
        "stop_seq": 481,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 3,
      "op": "send_mouse",
      "frame_before": 624,
      "frame_after": 649,
      "reply": {
        "summary": "send_mouse: pointer at 400,348, program's own pointer not read; reaction seen, 25 frames to frame 649",
        "status": "ok",
        "stop_seq": 506,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 4,
      "op": "send_mouse",
      "frame_before": 649,
      "frame_after": 664,
      "reply": {
        "summary": "send_mouse: pointer at 424,348, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 664",
        "status": "ok",
        "stop_seq": 521,
        "cause": "no declared code breakpoint at 08DF:00000E07, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 5,
      "op": "send_mouse",
      "frame_before": 664,
      "frame_after": 679,
      "reply": {
        "summary": "send_mouse: pointer at 448,348, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 679",
        "status": "ok",
        "stop_seq": 536,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 6,
      "op": "send_mouse",
      "frame_before": 679,
      "frame_after": 704,
      "reply": {
        "summary": "send_mouse: pointer at 448,348, program's own pointer not read; reaction seen, 25 frames to frame 704",
        "status": "ok",
        "stop_seq": 561,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 7,
      "op": "send_mouse",
      "frame_before": 704,
      "frame_after": 729,
      "reply": {
        "summary": "send_mouse: pointer at 472,348, program's own pointer not read; reaction seen, 25 frames to frame 729",
        "status": "ok",
        "stop_seq": 586,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 8,
      "op": "send_mouse",
      "frame_before": 729,
      "frame_after": 744,
      "reply": {
        "summary": "send_mouse: pointer at 447,354, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 744",
        "status": "ok",
        "stop_seq": 601,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 9,
      "op": "send_mouse",
      "frame_before": 744,
      "frame_after": 759,
      "reply": {
        "summary": "send_mouse: pointer at 401,366, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 759",
        "status": "ok",
        "stop_seq": 616,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 10,
      "op": "send_mouse",
      "frame_before": 759,
      "frame_after": 774,
      "reply": {
        "summary": "send_mouse: pointer at 376,372, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 774",
        "status": "ok",
        "stop_seq": 631,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 11,
      "op": "send_mouse",
      "frame_before": 774,
      "frame_after": 799,
      "reply": {
        "summary": "send_mouse: pointer at 376,372, program's own pointer not read; reaction seen, 25 frames to frame 799",
        "status": "ok",
        "stop_seq": 656,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 12,
      "op": "send_mouse",
      "frame_before": 799,
      "frame_after": 824,
      "reply": {
        "summary": "send_mouse: pointer at 400,372, program's own pointer not read; reaction seen, 25 frames to frame 824",
        "status": "ok",
        "stop_seq": 681,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 13,
      "op": "send_mouse",
      "reply": {
        "summary": "send_mouse: pointer at 424,372, program's own pointer not read; reaction seen, 25 frames to frame 849",
        "status": "ok",
        "x": 424,
        "y": 372,
        "units": "screen",
        "button": "left",
        "action": "click",
        "route": "guest",
        "pointer": {
          "screen": {"x": 424, "y": 372, "width": 800, "height": 600},
          "mouse": {"x": 424, "y": 372, "max_x": 799, "max_y": 599},
          "buttons": [],
          "bios_mode": "0x6b",
          "vbe_mode": "0x103"
        },
        "driver_arrived": true,
        "polls": 25,
        "pc": "08DF:00000E08",
        "cpu_mode": "real",
        "stop_seq": 706,
        "frame": 849,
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
          "lines": ["Bochs port E9h: REVEAL 7 5 1"],
          "mark": "<volatile>"
        },
        "motion": true,
        "verify": {
          "checked": true,
          "seen": true,
          "expected": "REVEAL 7 5 ",
          "verdict": "TARGET",
          "line": "Bochs port E9h: REVEAL 7 5 1",
          "seen_before_waiting": true,
          "lines_before": 0,
          "waited_s": "<volatile>",
          "lines_total": 1
        },
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 824,
      "frame_after": 849
    }
  ],
  "steps_total": 14,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 437,
    "stop_seq_last": 706,
    "surveyed": 14,
    "by_cause": {
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 14
    },
    "unaccounted": 256
  },
  "steps_completed": 14,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**29. `perform`**: OK clear c: 7 clicks, the pointer walked to each: every cell they open is safe

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 448, "y": 372, "button": "left", "expect": "REVEAL 7 6 "},
    {"op": "send_mouse", "x": 472, "y": 372, "button": "left", "expect": "REVEAL 7 7 "},
    {"op": "send_mouse", "x": 496, "y": 372, "button": "left", "expect": "REVEAL 7 8 "},
    {"op": "send_mouse", "x": 452, "y": 378},
    {"op": "send_mouse", "x": 372, "y": 390},
    {"op": "send_mouse", "x": 328, "y": 396},
    {"op": "send_mouse", "x": 328, "y": 396, "button": "left", "expect": "REVEAL 8 1 "},
    {"op": "send_mouse", "x": 352, "y": 396, "button": "left", "expect": "REVEAL 8 2 "},
    {"op": "send_mouse", "x": 376, "y": 396},
    {"op": "send_mouse", "x": 400, "y": 396},
    {"op": "send_mouse", "x": 400, "y": 396, "button": "left", "expect": "REVEAL 8 4 "},
    {"op": "send_mouse", "x": 424, "y": 396, "button": "left", "expect": "REVEAL 8 5 "}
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
      "frame_before": 849,
      "frame_after": 874,
      "reply": {
        "summary": "send_mouse: pointer at 448,372, program's own pointer not read; reaction seen, 25 frames to frame 874",
        "status": "ok",
        "stop_seq": 731,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 1,
      "op": "send_mouse",
      "frame_before": 874,
      "frame_after": 899,
      "reply": {
        "summary": "send_mouse: pointer at 472,372, program's own pointer not read; reaction seen, 25 frames to frame 899",
        "status": "ok",
        "stop_seq": 756,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 2,
      "op": "send_mouse",
      "frame_before": 899,
      "frame_after": 924,
      "reply": {
        "summary": "send_mouse: pointer at 496,372, program's own pointer not read; reaction seen, 25 frames to frame 924",
        "status": "ok",
        "stop_seq": 781,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 3,
      "op": "send_mouse",
      "frame_before": 924,
      "frame_after": 939,
      "reply": {
        "summary": "send_mouse: pointer at 452,378, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 939",
        "status": "ok",
        "stop_seq": 796,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 4,
      "op": "send_mouse",
      "frame_before": 939,
      "frame_after": 954,
      "reply": {
        "summary": "send_mouse: pointer at 372,390, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 954",
        "status": "ok",
        "stop_seq": 811,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 5,
      "op": "send_mouse",
      "frame_before": 954,
      "frame_after": 969,
      "reply": {
        "summary": "send_mouse: pointer at 328,396, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 969",
        "status": "ok",
        "stop_seq": 826,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 6,
      "op": "send_mouse",
      "frame_before": 969,
      "frame_after": 994,
      "reply": {
        "summary": "send_mouse: pointer at 328,396, program's own pointer not read; reaction seen, 25 frames to frame 994",
        "status": "ok",
        "stop_seq": 851,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 7,
      "op": "send_mouse",
      "frame_before": 994,
      "frame_after": 1019,
      "reply": {
        "summary": "send_mouse: pointer at 352,396, program's own pointer not read; reaction seen, 25 frames to frame 1019",
        "status": "ok",
        "stop_seq": 876,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 8,
      "op": "send_mouse",
      "frame_before": 1019,
      "frame_after": 1034,
      "reply": {
        "summary": "send_mouse: pointer at 376,396, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1034",
        "status": "ok",
        "stop_seq": 891,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 9,
      "op": "send_mouse",
      "frame_before": 1034,
      "frame_after": 1049,
      "reply": {
        "summary": "send_mouse: pointer at 400,396, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1049",
        "status": "ok",
        "stop_seq": 906,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 10,
      "op": "send_mouse",
      "frame_before": 1049,
      "frame_after": 1074,
      "reply": {
        "summary": "send_mouse: pointer at 400,396, program's own pointer not read; reaction seen, 25 frames to frame 1074",
        "status": "ok",
        "stop_seq": 931,
        "cause": "no declared code breakpoint at 08DF:00000E08, and the debugger does not say which row stopped the machine, so what made this stop cannot be told"
      }
    },
    {
      "step": 11,
      "op": "send_mouse",
      "reply": {
        "summary": "send_mouse: pointer at 424,396, program's own pointer not read; reaction seen, 25 frames to frame 1099",
        "status": "ok",
        "x": 424,
        "y": 396,
        "units": "screen",
        "button": "left",
        "action": "click",
        "route": "guest",
        "pointer": {
          "screen": {"x": 424, "y": 396, "width": 800, "height": 600},
          "mouse": {"x": 424, "y": 396, "max_x": 799, "max_y": 599},
          "buttons": [],
          "bios_mode": "0x6b",
          "vbe_mode": "0x103"
        },
        "driver_arrived": true,
        "polls": 25,
        "pc": "08DF:00000E08",
        "cpu_mode": "real",
        "stop_seq": 956,
        "frame": 1099,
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
          "EDI": "0x00000fc4",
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
          "lines_total": 2,
          "truncated": false,
          "lines": ["Bochs port E9h: REVEAL 8 5 4", "Bochs port E9h: WIN"],
          "mark": "<volatile>"
        },
        "motion": true,
        "verify": {
          "checked": true,
          "seen": true,
          "expected": "REVEAL 8 5 ",
          "verdict": "TARGET",
          "line": "Bochs port E9h: REVEAL 8 5 4",
          "seen_before_waiting": true,
          "lines_before": 0,
          "waited_s": "<volatile>",
          "lines_total": 1
        },
        "session": {"alive": true, "running": false, "altered": false}
      },
      "frame_before": 1074,
      "frame_after": 1099
    }
  ],
  "steps_total": 12,
  "truncated": false,
  "ran_path": "<volatile>",
  "replies_path": "<volatile>",
  "stops": {
    "stop_seq_first": 707,
    "stop_seq_last": 956,
    "surveyed": 12,
    "by_cause": {
      "no declared code breakpoint, and the debugger does not say which row stopped the machine, so what made this stop cannot be told": 12
    },
    "unaccounted": 238
  },
  "steps_completed": 12,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**30. `run_to`**: OK cleared drawn: the last reveal and the win dialog drawn

<details><summary>call and reply</summary>

```json
{
  "ref": "main_loop",
  "control": "retrace",
  "seconds": 60
}
```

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
  "frame": 1099,
  "regs": {
    "EAX": "0x00000000",
    "EBX": "0x00000000",
    "ECX": "0x00000000",
    "EDX": "0x00000000",
    "ESI": "0x000017d5",
    "EDI": "0x00000fc4",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 957,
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

**31. `debug`**: OK film sound off: the film's sound: 750576 samples, 15.64 s at 48000 Hz, peaks -16056..16191

<details><summary>call and reply</summary>

```json
{
  "command": "CAPTURE WAV OFF"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "command": "CAPTURE WAV OFF",
  "output": "<volatile>",
  "clipped": false,
  "captures": [
    {"kind": "wav", "path": "./tmp/demos/mines/video/mines_000.wav"}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**32. `log`**: OK won: the game logged WIN

<details><summary>call and reply</summary>

```json
{
  "channel": "guest",
  "pattern": "WIN$"
}
```

```json
{
  "summary": "log guest /WIN$/: 1 of 1 line",
  "status": "ok",
  "pattern": "WIN$",
  "channel": "guest",
  "lines_total": 1,
  "truncated": false,
  "lines": ["Bochs port E9h: WIN"],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**33. `send_mouse`**: OK park: the pointer parked at 790,590, off every region the map signs

<details><summary>call and reply</summary>

```json
{
  "x": 790,
  "y": 590
}
```

```json
{
  "summary": "send_mouse: pointer at 790,590, program's own pointer not read; no button pressed; sent, reaction not checked, 15 frames to frame 1114",
  "status": "ok",
  "x": 790,
  "y": 590,
  "units": "screen",
  "route": "guest",
  "pointer": {
    "screen": {"x": 790, "y": 590, "width": 800, "height": 600},
    "mouse": {"x": 790, "y": 590, "max_x": 799, "max_y": 599},
    "buttons": [],
    "bios_mode": "0x6b",
    "vbe_mode": "0x103"
  },
  "driver_arrived": true,
  "polls": 15,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "stop_seq": 972,
  "frame": 1114,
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
    "EDI": "0x00000fc4",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "motion": true,
  "verify": {
    "checked": false,
    "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
  },
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**34. `screen_map_find`**: OK is win: the win screen, its controls ok

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "screen_map_find: win (file), 1 control",
  "status": "ok",
  "matched": true,
  "screen": "win",
  "layer": "file",
  "kind": "pixel",
  "size": [800, 600],
  "controls": [
    {"name": "ok", "rect": [360, 316, 80, 28], "centre": [400, 330]}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**35. `screen_view`**: OK screen: mode M_LIN8, 800x600 by palette index

<details><summary>call and reply</summary>

```json
{
  "dest": "./tmp/demos/mines/screen.png"
}
```

```json
{
  "summary": "screen_view M_LIN8: 800x600 at [0, 0] pixels; 800x600 PNG x1, inline",
  "status": "ok",
  "vga_mode": "M_LIN8",
  "kind": "pixel",
  "width": 800,
  "height": 600,
  "mode": "render",
  "crop": [0, 0, 800, 600],
  "screen_indexed": true,
  "entries": 256,
  "image": {
    "path": "./tmp/demos/mines/screen.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 800,
    "height": 600,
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

**36. `run_for`**: OK win: 240 retraces with the win dialog up

<details><summary>call and reply</summary>

```json
{
  "frames": 240,
  "seconds": 60
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 240,
  "pc": "<volatile>",
  "cpu_mode": "real",
  "frame": 1354,
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 973,
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": 1114,
  "frame_after": 1354,
  "cycles": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**37. `send_mouse`**: OK again: OK started the next game

<details><summary>call and reply</summary>

```json
{
  "target": "ok",
  "button": "left",
  "expect": "NEW 9 9 10$"
}
```

```json
{
  "summary": "send_mouse: pointer at 400,330, program's own pointer not read; reaction seen, 21 frames to frame 1375",
  "status": "ok",
  "x": 400,
  "y": 330,
  "units": "screen",
  "button": "left",
  "action": "click",
  "route": "guest",
  "pointer": {
    "screen": {"x": 400, "y": 330, "width": 800, "height": 600},
    "mouse": {"x": 400, "y": 330, "max_x": 799, "max_y": 599},
    "buttons": [],
    "bios_mode": "0x6b",
    "vbe_mode": "0x103"
  },
  "driver_arrived": true,
  "polls": 21,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "stop_seq": 994,
  "frame": 1375,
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
    "EDI": "0x000017d1",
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
    "lines_total": "<volatile>",
    "truncated": false,
    "lines": ["Bochs port E9h: OK", "Bochs port E9h: NEW 9 9 10"],
    "mark": "<volatile>"
  },
  "motion": true,
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "NEW 9 9 10$",
    "verdict": "TARGET",
    "line": "Bochs port E9h: NEW 9 9 10",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "ok",
  "screen": "win",
  "identified_at_stop": 972,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**38. `run_to`**: OK next board drawn: the next board drawn

<details><summary>call and reply</summary>

```json
{
  "ref": "main_loop",
  "control": "retrace",
  "seconds": 60
}
```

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
  "frame": 1375,
  "regs": {
    "EAX": "0x00000000",
    "EBX": "0x00000000",
    "ECX": "0x00000000",
    "EDX": "0x00000000",
    "ESI": "0x000017d5",
    "EDI": "0x000017d1",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 995,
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

**39. `read_memory`**: OK next mines: mines at 0,7, 1,1, 1,7, 2,0, 4,1, 4,4, 5,0, 5,2, 7,5, 8,4

<details><summary>call and reply</summary>

```json
{
  "ref": "mines",
  "length": 81
}
```

```json
{
  "summary": "read_memory mines: 81 bytes at 08DF:00001030: 00000000000000010000010000000000010001000000000000000000000000000000000000010000010000000001000100000000000000000000000000000000... (17 more bytes in `hex`)",
  "status": "ok",
  "ref": "mines",
  "seg_off": "08DF:00001030",
  "length": 81,
  "hex": "000000000000000100000100000000000100010000000000000000000000000000000000000100000100000000010001000000000000000000000000000000000000000001000000000000000100000000",
  "addr": "0x00009e20",
  "names": [
    {"field": "given.ref", "number": "0x00009e20", "kind": "symbol", "name": "mines"}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**40. `send_mouse`**: OK mine: a left click on the mine at 0,7, the machine left stopped a few retraces later, the explosion already sounding

<details><summary>call and reply</summary>

```json
{
  "x": 472,
  "y": 204,
  "button": "left",
  "expect": "BOOM 0 7$"
}
```

```json
{
  "summary": "send_mouse: pointer at 472,204, program's own pointer not read; reaction seen, 25 frames to frame 1400",
  "status": "ok",
  "x": 472,
  "y": 204,
  "units": "screen",
  "button": "left",
  "action": "click",
  "route": "guest",
  "pointer": {
    "screen": {"x": 472, "y": 204, "width": 800, "height": 600},
    "mouse": {"x": 472, "y": 204, "max_x": 799, "max_y": 599},
    "buttons": [],
    "bios_mode": "0x6b",
    "vbe_mode": "0x103"
  },
  "driver_arrived": true,
  "polls": 25,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "stop_seq": 1020,
  "frame": 1400,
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
    "EDI": "0x00000fe3",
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
    "lines_total": "<volatile>",
    "truncated": false,
    "lines": ["Bochs port E9h: BOOM 0 7"],
    "mark": "<volatile>"
  },
  "motion": true,
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "BOOM 0 7$",
    "verdict": "TARGET",
    "line": "Bochs port E9h: BOOM 0 7",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**41. `log`**: OK boom: the game logged BOOM 0 7

<details><summary>call and reply</summary>

```json
{
  "channel": "guest",
  "pattern": "BOOM"
}
```

```json
{
  "summary": "log guest /BOOM/: 1 of 1 line",
  "status": "ok",
  "pattern": "BOOM",
  "channel": "guest",
  "lines_total": 1,
  "truncated": false,
  "lines": ["Bochs port E9h: BOOM 0 7"],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**42. `audio_record`**: OK record: 45 retraces recorded from where the click left the machine

<details><summary>call and reply</summary>

```json
{
  "frames": 45,
  "dest": "./tmp/demos/mines/run.wav"
}
```

```json
{
  "summary": "audio_record wav 45 frames: ELAPSED, 30816 samples at 48000 Hz at ./tmp/demos/mines/run.wav",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": 45,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "frame": 1445,
  "regs": {
    "EAX": "0x00000004",
    "EBX": "0x00000000",
    "ECX": "0x00000000",
    "EDX": "0x000003da",
    "ESI": "0x000017d5",
    "EDI": "0x00000fe3",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "stop_seq": 1021,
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
  "emulated_before_s": 19.9438682,
  "emulated_after_s": 20.5851884,
  "frame_before": 1400,
  "frame_after": 1445,
  "cycles": 1789637,
  "kind": "wav",
  "frames": 45,
  "began": true,
  "ended": true,
  "path": "<volatile>",
  "bytes": 123308,
  "channels": 2,
  "sample_rate_hz": 48000,
  "samples": 30816,
  "emulated_s": 0.6413202,
  "sample_min": -18099,
  "sample_max": 18479,
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**43. `audio_compare`**: OK exact: the explosion is boom.wav, sample for sample

<details><summary>call and reply</summary>

```json
{
  "method": "diff",
  "a": "./tmp/demos/mines/run.wav",
  "b": "./demos/mines/boom.wav",
  "align": false
}
```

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

**44. `audio_compare`**: OK heard: a sound, peaking at -4.98 dBFS

<details><summary>call and reply</summary>

```json
{
  "method": "measure",
  "path": "./tmp/demos/mines/run.wav"
}
```

```json
{
  "summary": "audio_compare measure: ch0 peak -4.98 dBFS, onset 0.0 s, ch1 peak -4.98 dBFS, onset 0.0 s",
  "status": "ok",
  "sample_rate_hz": 48000,
  "channels": 2,
  "bits": 16,
  "window": "<volatile>",
  "measures": [
    {
      "channel": 0,
      "peak_dbfs": -4.98,
      "rms_dbfs": -18.47,
      "silent": false,
      "silence_spans": {"count": 1, "first": [0.5212, 0.642]},
      "onset_s": 0.0,
      "clipping_run": 7,
      "clipped": false
    },
    {
      "channel": 1,
      "peak_dbfs": -4.98,
      "rms_dbfs": -18.47,
      "silent": false,
      "silence_spans": {"count": 1, "first": [0.5212, 0.642]},
      "onset_s": 0.0,
      "clipping_run": 7,
      "clipped": false
    }
  ],
  "pcm_sha256": "467cdc5a1a262cda05d7494b682ca184618fa89f34fc448488f94165ec62e4dd",
  "path": "<volatile>",
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**45. `send_mouse`**: OK park again: the pointer parked at 790,590, off every region the map signs

<details><summary>call and reply</summary>

```json
{
  "x": 790,
  "y": 590
}
```

```json
{
  "summary": "send_mouse: pointer at 790,590, program's own pointer not read; no button pressed; sent, reaction not checked, 11 frames to frame 1456",
  "status": "ok",
  "x": 790,
  "y": 590,
  "units": "screen",
  "route": "guest",
  "pointer": {
    "screen": {"x": 790, "y": 590, "width": 800, "height": 600},
    "mouse": {"x": 790, "y": 590, "max_x": 799, "max_y": 599},
    "buttons": [],
    "bios_mode": "0x6b",
    "vbe_mode": "0x103"
  },
  "driver_arrived": true,
  "polls": 11,
  "pc": "08DF:00000E08",
  "cpu_mode": "real",
  "stop_seq": 1032,
  "frame": 1456,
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
    "EDI": "0x00000fe3",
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
  "e9": {"lines_total": 0, "truncated": false, "lines": [], "mark": "<volatile>"},
  "motion": true,
  "verify": {
    "checked": false,
    "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
  },
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**46. `screen_map_find`**: OK is lose: the lose screen, its controls ok

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "screen_map_find: lose (file), 1 control",
  "status": "ok",
  "matched": true,
  "screen": "lose",
  "layer": "file",
  "kind": "pixel",
  "size": [800, 600],
  "controls": [
    {"name": "ok", "rect": [360, 316, 80, 28], "centre": [400, 330]}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**47. `close`**: OK close: closed: quit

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
  "cwd": "./demos/mines",
  "conf": "./demos/mines/mines.conf",
  "conf_digest": "d7ad5cdd0a4642de",
  "watched": true,
  "bound_s": 900,
  "elapsed_s": "<volatile>",
  "captures": "./tmp/demos/mines/video",
  "state_dir": "./tmp/demos/mines/mines-states",
  "ended_by": "quit",
  "exit_code": 0,
  "omitted": ["stdout_tail", "errorlog_tail"],
  "how": "close(detail=True) keeps the emulator's last words on a clean quit too; once a close has answered its output is gone (the logfile stays at its path)",
  "draft": "<volatile>",
  "session": {"alive": false, "running": false, "altered": false}
}
```

</details>
