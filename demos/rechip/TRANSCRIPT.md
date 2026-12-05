Every call of the run with its reply, in order: 67 calls. `<volatile>` stands for a value that changes from run to run, and `<host>` for one this host decides.

**1. `start`**: OK start: shared DOSBox-X, parked at the debugger before DOS boots

<details><summary>call and reply</summary>

```json
{
  "shared": true,
  "background": true,
  "display": "<host>",
  "profile": "<host>",
  "program": "RECHIPD.EXE -a",
  "symbols": "<host>",
  "flags": ["-set", "cpu core=normal"],
  "capture_video": true,
  "captures_dir": "<host>",
  "cwd": "<host>"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "pid": "<volatile>",
  "cwd": "<volatile>",
  "conf": "<volatile>",
  "conf_digest": "<volatile>",
  "watched": true,
  "bound_s": 14400,
  "elapsed_s": "<volatile>",
  "captures": "./tmp/demos/rechip/video",
  "state_dir": "<volatile>",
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
  "logfile": "<volatile>",
  "declarations": {
    "rearm": {"rearmed": [], "stale": [], "unresolved": [], "ambiguous": [], "unarmable": []}
  },
  "symbols": {
    "held": "<volatile>",
    "base_from": "program",
    "checked": {"against": "<volatile>", "agree": 3214}
  },
  "kept": "1 saved for `promote`",
  "profile": {"name": "<volatile>", "file": "<volatile>", "supplied": ["conf", "logfile", "session_seconds"]},
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**2. `resume`**: OK run: DOS boots and the autoexec hands over to the program

<details><summary>call and reply</summary>

```json
{
  "seconds": 0
}
```

```json
{
  "summary": "resume: running",
  "status": "ok",
  "omitted": ["output", "output_chars", "clipped"],
  "how": "detail=True adds what the debugger printed for this command",
  "session": {"alive": true, "running": true, "altered": false}
}
```

</details>

**3. `log_wait`**: OK ready: the program reports its own idle loop

<details><summary>call and reply</summary>

```json
{
  "pattern": "PERF  \\.",
  "channel": "guest",
  "seconds": 120
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "pattern": "PERF  \\.",
  "channel": "guest",
  "line": "<volatile>",
  "already": "<volatile>",
  "lines_total": "<volatile>",
  "lines_before": "<volatile>",
  "arrived_during": "<volatile>",
  "waited_s": "<volatile>",
  "lines_examined": "<volatile>",
  "session": {"alive": true, "running": true, "altered": false}
}
```

</details>

**4. `stop`**: OK stop: the machine stopped in the program, its symbols placed

<details><summary>call and reply</summary>

```json
{
  "until": "protected"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "interrupted": true,
  "runs_to_protected": "<volatile>",
  "via": "break",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "symbols_placed": {"placed": true, "path": "<volatile>", "base": "0x00400000", "loaded": 7932},
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**5. `screen_map_write`**: OK map: 2 screen and 17 controls, with the program's own pointer

<details><summary>call and reply</summary>

```json
{
  "method": "load",
  "path": "./demos/rechip/rechip-screen-map.json"
}
```

```json
{
  "summary": "screen_map_write load: 2 screens, 17 controls of rechip",
  "status": "ok",
  "path": "./demos/rechip/rechip-screen-map.json",
  "application": "rechip",
  "mode": "verified",
  "screens": 2,
  "controls": 17,
  "pointer": {"x": "__mouse_x", "y": "__mouse_y", "bytes": 4},
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**6. `screen_map_find`**: OK find: the map names the screen song

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "matched": true,
  "screen": "song",
  "layer": "file",
  "kind": "pixel",
  "size": [1024, 768],
  "controls": [
    {"name": "abrir", "rect": [8, 25, 80, 28], "centre": [48, 39]},
    {"name": "rewind", "rect": [12, 708, 56, 20], "centre": [40, 718]},
    {"name": "play", "rect": [192, 708, 56, 20], "centre": [220, 718]},
    {"name": "mid", "rect": [768, 25, 80, 28], "centre": [808, 39]},
    {"name": "mix", "rect": [852, 25, 80, 28], "centre": [892, 39]},
    {"name": "ay", "rect": [936, 25, 80, 28], "centre": [976, 39]},
    {"name": "crossfader", "rect": [298, 23, 424, 28], "centre": [510, 37]},
    {"name": "master", "rect": [868, 730, 148, 19], "centre": [942, 739]},
    {"name": "canal_a", "rect": [8, 490, 336, 200], "centre": [176, 590]},
    {"name": "canal_b", "rect": [344, 490, 336, 200], "centre": [512, 590]},
    {"name": "canal_c", "rect": [680, 490, 336, 200], "centre": [848, 590]},
    {"name": "pattern", "rect": [8, 62, 1008, 380], "centre": [512, 252]}
  ],
  "session": {"alive": true, "running": false, "altered": false}
}
```

</details>

**7. `send_mouse`**: OK dialog: the pointer opened the program's own file dialog

<details><summary>call and reply</summary>

```json
{
  "target": "abrir",
  "button": "left",
  "expect": "filedlg opens dir=",
  "seconds": 20
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 48,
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
    "program": {"x": 48, "y": 39, "corrections": "<volatile>", "range_widened": "<volatile>"}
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
    "expected": "filedlg opens dir=",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "abrir",
  "screen": "<volatile>",
  "identified_at_stop": 2,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**8. `screen_map_find`**: OK map dialog: the map names the screen dialog

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "matched": true,
  "screen": "dialog",
  "layer": "file",
  "kind": "pixel",
  "size": [1024, 768],
  "controls": [
    {"name": "aceptar", "rect": [610, 646, 140, 40], "centre": [680, 666]},
    {"name": "cancelar", "rect": [778, 646, 140, 40], "centre": [848, 666]},
    {"name": "lista", "rect": [296, 153, 592, 450], "centre": [592, 378]},
    {"name": "panel", "rect": [98, 153, 186, 450], "centre": [191, 378]},
    {"name": "rail", "rect": [906, 153, 20, 450], "centre": [916, 378]}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**9. `log`**: OK dialog dir: the dialog opens in C:\MIDI\

<details><summary>call and reply</summary>

```json
{
  "pattern": "filedlg dir=(?P<dir>.*?) n=",
  "channel": "guest",
  "limit": 5
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "pattern": "filedlg dir=(?P<dir>.*?) n=",
  "channel": "guest",
  "lines_total": "<volatile>",
  "truncated": false,
  "lines": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**10. `perform`**: OK walk: the pointer walked the dialog in 1 clicks

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 330, "y": 160, "button": "left", "action": "double"}
  ],
  "settle_seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "ran": [
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 330,
        "y": 160,
        "units": "screen",
        "button": "left",
        "action": "double",
        "route": "guest",
        "pointer": {
          "screen": {"x": 332, "y": 160, "width": 1024, "height": 768},
          "mouse": {"x": 665, "y": 160, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 330, "y": 160, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    }
  ],
  "steps_completed": 1,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**11. `resume`**: OK resume root: the machine lists the root

<details><summary>call and reply</summary>

```json
{
  "seconds": 0
}
```

```json
{
  "summary": "resume: running",
  "status": "ok",
  "omitted": ["output", "output_chars", "clipped"],
  "how": "detail=True adds what the debugger printed for this command",
  "session": {
    "alive": true,
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**12. `log_wait`**: OK root: the dialog lists the root of C:

<details><summary>call and reply</summary>

```json
{
  "pattern": "filedlg scan done dir=C:\\\\ entries=",
  "channel": "guest",
  "seconds": 120
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "pattern": "filedlg scan done dir=C:\\\\ entries=",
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
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**13. `stop`**: OK stop root: the machine stopped in the program

<details><summary>call and reply</summary>

```json
{
  "until": "protected"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "interrupted": true,
  "runs_to_protected": "<volatile>",
  "via": "break",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**14. `send_mouse`**: OK library: the pointer entered the MIDI folder

<details><summary>call and reply</summary>

```json
{
  "x": 330,
  "y": 358,
  "button": "left",
  "action": "double",
  "expect": "filedlg dir=C:\\\\MIDI\\\\ ",
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 330,
  "y": 358,
  "units": "screen",
  "button": "left",
  "action": "double",
  "route": "guest",
  "pointer": {
    "screen": "<volatile>",
    "mouse": "<volatile>",
    "buttons": [],
    "bios_mode": "0x6d",
    "vbe_mode": "0x105",
    "program": {"x": 330, "y": 358, "corrections": "<volatile>"}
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
    "expected": "filedlg dir=C:\\\\MIDI\\\\ ",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**15. `resume`**: OK resume library: the machine lists the library

<details><summary>call and reply</summary>

```json
{
  "seconds": 0
}
```

```json
{
  "summary": "resume: running",
  "status": "ok",
  "omitted": ["output", "output_chars", "clipped"],
  "how": "detail=True adds what the debugger printed for this command",
  "session": {
    "alive": true,
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**16. `log_wait`**: OK library list: the dialog lists the MIDI library

<details><summary>call and reply</summary>

```json
{
  "pattern": "filedlg scan done dir=C:\\\\MIDI\\\\ entries=",
  "channel": "guest",
  "seconds": 120
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "pattern": "filedlg scan done dir=C:\\\\MIDI\\\\ entries=",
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
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**17. `stop`**: OK stop library: the machine stopped in the program

<details><summary>call and reply</summary>

```json
{
  "until": "protected"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "interrupted": true,
  "runs_to_protected": "<volatile>",
  "via": "break",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**18. `send_mouse`**: OK warm up: the pointer opened the warm-up song and the soundbank loaded

<details><summary>call and reply</summary>

```json
{
  "x": 330,
  "y": 178,
  "button": "left",
  "action": "double",
  "expect": "open file=.*AXELF\\.MID",
  "seconds": 180
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 330,
  "y": 178,
  "units": "screen",
  "button": "left",
  "action": "double",
  "route": "guest",
  "pointer": {
    "screen": "<volatile>",
    "mouse": "<volatile>",
    "buttons": [],
    "bios_mode": "0x6d",
    "vbe_mode": "0x105",
    "program": {"x": 330, "y": 178, "corrections": "<volatile>"}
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
    "expected": "open file=.*AXELF\\.MID",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**19. `resume`**: OK resume warm: the warm-up song starts

<details><summary>call and reply</summary>

```json
{
  "seconds": 0
}
```

```json
{
  "summary": "resume: running",
  "status": "ok",
  "omitted": ["output", "output_chars", "clipped"],
  "how": "detail=True adds what the debugger printed for this command",
  "session": {
    "alive": true,
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**20. `log_wait`**: OK warm ready: the warm-up song sounds

<details><summary>call and reply</summary>

```json
{
  "pattern": "PERF  \\. audio play=1",
  "channel": "guest",
  "seconds": 120
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "pattern": "PERF  \\. audio play=1",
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
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**21. `stop`**: OK stop warm: the machine stopped in the program again

<details><summary>call and reply</summary>

```json
{
  "until": "protected"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "interrupted": true,
  "runs_to_protected": "<volatile>",
  "via": "break",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**22. `screen_wait`**: OK warm tracker: the tracker is back after the warm-up

<details><summary>call and reply</summary>

```json
{
  "screen": "song",
  "seconds": 120
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "predicate": "screen",
  "already": true,
  "waited_s": "<volatile>",
  "polls": "<volatile>",
  "sampled_every": 0,
  "screen": {"name": "song", "layer": "file"},
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**23. `screen_map_find`**: OK find warm: the map names the screen song

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "matched": true,
  "screen": "song",
  "layer": "file",
  "kind": "pixel",
  "size": [1024, 768],
  "controls": [
    {"name": "abrir", "rect": [8, 25, 80, 28], "centre": [48, 39]},
    {"name": "rewind", "rect": [12, 708, 56, 20], "centre": [40, 718]},
    {"name": "play", "rect": [192, 708, 56, 20], "centre": [220, 718]},
    {"name": "mid", "rect": [768, 25, 80, 28], "centre": [808, 39]},
    {"name": "mix", "rect": [852, 25, 80, 28], "centre": [892, 39]},
    {"name": "ay", "rect": [936, 25, 80, 28], "centre": [976, 39]},
    {"name": "crossfader", "rect": [298, 23, 424, 28], "centre": [510, 37]},
    {"name": "master", "rect": [868, 730, 148, 19], "centre": [942, 739]},
    {"name": "canal_a", "rect": [8, 490, 336, 200], "centre": [176, 590]},
    {"name": "canal_b", "rect": [344, 490, 336, 200], "centre": [512, 590]},
    {"name": "canal_c", "rect": [680, 490, 336, 200], "centre": [848, 590]},
    {"name": "pattern", "rect": [8, 62, 1008, 380], "centre": [512, 252]}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**24. `send_mouse`**: OK dialog again: the pointer opened the file dialog again

<details><summary>call and reply</summary>

```json
{
  "target": "abrir",
  "button": "left",
  "expect": "filedlg opens dir=",
  "seconds": 20
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 48,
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
    "program": {"x": 48, "y": 39, "corrections": "<volatile>"}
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
    "expected": "filedlg opens dir=",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "abrir",
  "screen": "<volatile>",
  "identified_at_stop": 559,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**25. `log`**: OK dialog dir again: the dialog opens in C:\MIDI\

<details><summary>call and reply</summary>

```json
{
  "pattern": "filedlg dir=(?P<dir>.*?) n=",
  "channel": "guest",
  "limit": 5
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "pattern": "filedlg dir=(?P<dir>.*?) n=",
  "channel": "guest",
  "lines_total": "<volatile>",
  "truncated": false,
  "lines": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**26. `perform`**: OK walk again: the pointer walked the dialog in 1 clicks

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 330, "y": 160, "button": "left", "action": "double"}
  ],
  "settle_seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "ran": [
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 330,
        "y": 160,
        "units": "screen",
        "button": "left",
        "action": "double",
        "route": "guest",
        "pointer": {
          "screen": {"x": 332, "y": 160, "width": 1024, "height": 768},
          "mouse": {"x": 665, "y": 160, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 330, "y": 160, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    }
  ],
  "steps_completed": 1,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**27. `resume`**: OK resume root again: the machine lists the root

<details><summary>call and reply</summary>

```json
{
  "seconds": 0
}
```

```json
{
  "summary": "resume: running",
  "status": "ok",
  "omitted": ["output", "output_chars", "clipped"],
  "how": "detail=True adds what the debugger printed for this command",
  "session": {
    "alive": true,
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**28. `log_wait`**: OK root again: the dialog lists the root of C: again

<details><summary>call and reply</summary>

```json
{
  "pattern": "filedlg scan done dir=C:\\\\ entries=",
  "channel": "guest",
  "seconds": 120
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "pattern": "filedlg scan done dir=C:\\\\ entries=",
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
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**29. `stop`**: OK stop root again: the machine stopped in the program

<details><summary>call and reply</summary>

```json
{
  "until": "protected"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "interrupted": true,
  "runs_to_protected": "<volatile>",
  "via": "break",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**30. `send_mouse`**: OK library again: the pointer entered the MIDI folder again

<details><summary>call and reply</summary>

```json
{
  "x": 330,
  "y": 358,
  "button": "left",
  "action": "double",
  "expect": "filedlg dir=C:\\\\MIDI\\\\ ",
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 330,
  "y": 358,
  "units": "screen",
  "button": "left",
  "action": "double",
  "route": "guest",
  "pointer": {
    "screen": "<volatile>",
    "mouse": "<volatile>",
    "buttons": [],
    "bios_mode": "0x6d",
    "vbe_mode": "0x105",
    "program": {"x": 330, "y": 358, "corrections": "<volatile>"}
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
    "expected": "filedlg dir=C:\\\\MIDI\\\\ ",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**31. `resume`**: OK resume library again: the machine lists it

<details><summary>call and reply</summary>

```json
{
  "seconds": 0
}
```

```json
{
  "summary": "resume: running",
  "status": "ok",
  "omitted": ["output", "output_chars", "clipped"],
  "how": "detail=True adds what the debugger printed for this command",
  "session": {
    "alive": true,
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**32. `log_wait`**: OK library list again: the dialog lists the MIDI library again

<details><summary>call and reply</summary>

```json
{
  "pattern": "filedlg scan done dir=C:\\\\MIDI\\\\ entries=",
  "channel": "guest",
  "seconds": 120
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "pattern": "filedlg scan done dir=C:\\\\MIDI\\\\ entries=",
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
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**33. `stop`**: OK stop library again: the machine stopped in the program

<details><summary>call and reply</summary>

```json
{
  "until": "protected"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "interrupted": true,
  "runs_to_protected": "<volatile>",
  "via": "break",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**34. `send_mouse`**: OK popcorn: the pointer opened PopCorn and the program logged it

<details><summary>call and reply</summary>

```json
{
  "x": 330,
  "y": 448,
  "button": "left",
  "action": "double",
  "expect": "open file=.*POPCORN\\.MID",
  "seconds": 180
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 330,
  "y": 448,
  "units": "screen",
  "button": "left",
  "action": "double",
  "route": "guest",
  "pointer": {
    "screen": "<volatile>",
    "mouse": "<volatile>",
    "buttons": [],
    "bios_mode": "0x6d",
    "vbe_mode": "0x105",
    "program": {"x": 330, "y": 448, "corrections": "<volatile>"}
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
    "expected": "open file=.*POPCORN\\.MID",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**35. `log_wait`**: OK opened: the program's own line names POPCORN.MID

<details><summary>call and reply</summary>

```json
{
  "pattern": "open file=.*POPCORN\\.MID",
  "channel": "guest",
  "seconds": 120
}
```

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

**36. `resume`**: OK resume sounding: PopCorn starts playing

<details><summary>call and reply</summary>

```json
{
  "seconds": 0
}
```

```json
{
  "summary": "resume: running",
  "status": "ok",
  "omitted": ["output", "output_chars", "clipped"],
  "how": "detail=True adds what the debugger printed for this command",
  "session": {
    "alive": true,
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**37. `log_wait`**: OK sounding: PopCorn sounds

<details><summary>call and reply</summary>

```json
{
  "pattern": "PERF  \\. audio play=1",
  "channel": "guest",
  "seconds": 120,
  "since_mark": "<host>"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "pattern": "PERF  \\. audio play=1",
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
    "running": true,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**38. `stop`**: OK stop film: the machine stopped in the program before the film

<details><summary>call and reply</summary>

```json
{
  "until": "protected"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "interrupted": true,
  "runs_to_protected": "<volatile>",
  "via": "break",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**39. `screen_wait`**: OK tracker: the tracker is back: no load bar

<details><summary>call and reply</summary>

```json
{
  "screen": "song",
  "seconds": 120
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "TARGET",
  "predicate": "screen",
  "already": true,
  "waited_s": "<volatile>",
  "polls": "<volatile>",
  "sampled_every": 0,
  "screen": {"name": "song", "layer": "file"},
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**40. `run_for`**: OK settle: the program is idle on the tracker before the film

<details><summary>call and reply</summary>

```json
{
  "frames": 90,
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "cycles": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**41. `screen_map_find`**: OK find film: the map names the screen song

<details><summary>call and reply</summary>

```json
{}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "matched": true,
  "screen": "song",
  "layer": "file",
  "kind": "pixel",
  "size": [1024, 768],
  "controls": [
    {"name": "abrir", "rect": [8, 25, 80, 28], "centre": [48, 39]},
    {"name": "rewind", "rect": [12, 708, 56, 20], "centre": [40, 718]},
    {"name": "play", "rect": [192, 708, 56, 20], "centre": [220, 718]},
    {"name": "mid", "rect": [768, 25, 80, 28], "centre": [808, 39]},
    {"name": "mix", "rect": [852, 25, 80, 28], "centre": [892, 39]},
    {"name": "ay", "rect": [936, 25, 80, 28], "centre": [976, 39]},
    {"name": "crossfader", "rect": [298, 23, 424, 28], "centre": [510, 37]},
    {"name": "master", "rect": [868, 730, 148, 19], "centre": [942, 739]},
    {"name": "canal_a", "rect": [8, 490, 336, 200], "centre": [176, 590]},
    {"name": "canal_b", "rect": [344, 490, 336, 200], "centre": [512, 590]},
    {"name": "canal_c", "rect": [680, 490, 336, 200], "centre": [848, 590]},
    {"name": "pattern", "rect": [8, 62, 1008, 380], "centre": [512, 252]}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**42. `send_mouse`**: OK rewind: the pointer put the song at its first row

<details><summary>call and reply</summary>

```json
{
  "target": "rewind",
  "button": "left",
  "expect": "ACT   \\. seek ms=0",
  "seconds": 10
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 40,
  "y": 718,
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
    "program": {"x": 40, "y": 718, "corrections": "<volatile>"}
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
    "expected": "ACT   \\. seek ms=0",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "rewind",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**43. `log`**: OK at mid: the program reports fader=0%

<details><summary>call and reply</summary>

```json
{
  "pattern": "fader=(\\d+)%",
  "channel": "guest",
  "limit": 5
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "pattern": "fader=(\\d+)%",
  "channel": "guest",
  "lines_total": "<volatile>",
  "truncated": true,
  "lines": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**44. `debug`**: OK capture on: the mixer writes the film's sound from here

<details><summary>call and reply</summary>

```json
{
  "command": "CAPTURE WAV ON"
}
```

```json
{
  "summary": "debug 'CAPTURE WAV ON': 28 chars",
  "status": "ok",
  "command": "CAPTURE WAV ON",
  "output": "<volatile>",
  "clipped": false,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**45. `log`**: OK mark: the loop's first frame is the one the picture stands on

<details><summary>call and reply</summary>

```json
{
  "pattern": "PERF  \\.",
  "channel": "guest",
  "limit": 1
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "pattern": "PERF  \\.",
  "channel": "guest",
  "lines_total": "<volatile>",
  "truncated": true,
  "lines": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**46. `run_for`**: OK mid pad: the original MIDI plays 4 s

<details><summary>call and reply</summary>

```json
{
  "frames": 280,
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "cycles": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**47. `perform`**: OK cross to ay: the pointer crossed the screen to the AY snap

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 186, "y": 612},
    {"op": "send_mouse", "x": 507, "y": 378},
    {"op": "send_mouse", "x": 828, "y": 145},
    {"op": "send_mouse", "x": 974, "y": 39}
  ],
  "settle_seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "ran": [
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 186,
        "y": 612,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 188, "y": 612, "width": 1024, "height": 768},
          "mouse": {"x": 377, "y": 612, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 186, "y": 612, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 507,
        "y": 378,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 508, "y": 378, "width": 1024, "height": 768},
          "mouse": {"x": 1018, "y": 378, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 507, "y": 378, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 828,
        "y": 145,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 829, "y": 145, "width": 1024, "height": 768},
          "mouse": {"x": 1661, "y": 145, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 828, "y": 145, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 974,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 975, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1953, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 974, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    }
  ],
  "steps_completed": 4,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**48. `send_mouse`**: OK ay: the pointer put the crossfader on the AY chip

<details><summary>call and reply</summary>

```json
{
  "target": "ay",
  "button": "left",
  "expect": "ACT   \\. fader=100%",
  "seconds": 10
}
```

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

**49. `run_for`**: OK ay pad: the chip plays 2 s

<details><summary>call and reply</summary>

```json
{
  "frames": 4,
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "cycles": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**50. `perform`**: OK cross to mid: the pointer crossed back to the MIDI snap

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 949, "y": 39},
    {"op": "send_mouse", "x": 891, "y": 39},
    {"op": "send_mouse", "x": 833, "y": 39},
    {"op": "send_mouse", "x": 806, "y": 39}
  ],
  "settle_seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "ran": [
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 949,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 950, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1903, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 949, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 891,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 892, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1787, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 891, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 833,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 834, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1671, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 833, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 806,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 807, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1617, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 806, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    }
  ],
  "steps_completed": 4,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**51. `send_mouse`**: OK mid again: the pointer put the crossfader back on the MIDI

<details><summary>call and reply</summary>

```json
{
  "target": "mid",
  "button": "left",
  "expect": "ACT   \\. fader=0%",
  "seconds": 10
}
```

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

**52. `run_for`**: OK mid pad again: the original MIDI plays 2 s

<details><summary>call and reply</summary>

```json
{
  "frames": 4,
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "cycles": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**53. `perform`**: OK cross to ay again: the pointer crossed to the AY snap again

<details><summary>call and reply</summary>

```json
{
  "steps": [
    {"op": "send_mouse", "x": 834, "y": 39},
    {"op": "send_mouse", "x": 891, "y": 39},
    {"op": "send_mouse", "x": 948, "y": 39},
    {"op": "send_mouse", "x": 974, "y": 39}
  ],
  "settle_seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "ran": [
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 834,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 835, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1673, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 834, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 891,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 892, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1787, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 891, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 948,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 949, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1901, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 948, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    },
    {
      "op": "send_mouse",
      "reply": {
        "summary": "<volatile>",
        "status": "ok",
        "x": 974,
        "y": 39,
        "units": "screen",
        "route": "guest",
        "pointer": {
          "screen": {"x": 975, "y": 39, "width": 1024, "height": 768},
          "mouse": {"x": 1953, "y": 39, "max_x": 2050, "max_y": 767},
          "buttons": [],
          "bios_mode": "0x6d",
          "vbe_mode": "0x105",
          "program": {"x": 974, "y": 39, "corrections": 1}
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
          "checked": false,
          "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
        },
        "session": {
          "alive": true,
          "running": false,
          "altered": true,
          "range_widened": {"x": 2050, "y": 767}
        }
      },
      "frame_before": "<volatile>",
      "frame_after": "<volatile>"
    }
  ],
  "steps_completed": 4,
  "failed_at": {"available": false, "why": "no step failed"},
  "held": 0,
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**54. `send_mouse`**: OK ay again: the pointer put the crossfader on the AY chip again

<details><summary>call and reply</summary>

```json
{
  "target": "ay",
  "button": "left",
  "expect": "ACT   \\. fader=100%",
  "seconds": 10
}
```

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

**55. `run_for`**: OK ay pad again: the chip plays 4 s

<details><summary>call and reply</summary>

```json
{
  "frames": 144,
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "cycles": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**56. `run_for`**: OK film end: the chip plays the last 4 s

<details><summary>call and reply</summary>

```json
{
  "frames": 280,
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "cycles": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**57. `debug`**: OK capture off: the film's sound: 705070 samples, 15.99 s at 44100 Hz, peaks -13479..12600

<details><summary>call and reply</summary>

```json
{
  "command": "CAPTURE WAV OFF"
}
```

```json
{
  "summary": "debug 'CAPTURE WAV OFF': 130 chars",
  "status": "ok",
  "command": "CAPTURE WAV OFF",
  "output": "<volatile>",
  "clipped": false,
  "captures": [
    {"kind": "wav", "path": "./tmp/demos/rechip/video/rechipd_000.wav"}
  ],
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**58. `send_mouse`**: OK pause: the song paused

<details><summary>call and reply</summary>

```json
{
  "target": "play",
  "button": "left",
  "expect": "ACT   \\. play=0",
  "seconds": 10
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 220,
  "y": 718,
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
    "program": {"x": 220, "y": 718, "corrections": "<volatile>"}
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
    "expected": "ACT   \\. play=0",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "play",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**59. `send_mouse`**: OK rewind again: the song back at its first row

<details><summary>call and reply</summary>

```json
{
  "target": "rewind",
  "button": "left",
  "expect": "ACT   \\. seek ms=0",
  "seconds": 10
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 40,
  "y": 718,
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
    "program": {"x": 40, "y": 718, "corrections": "<volatile>"}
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
    "expected": "ACT   \\. seek ms=0",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "rewind",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**60. `send_mouse`**: OK resume for the still: the song playing again to fill the bar

<details><summary>call and reply</summary>

```json
{
  "target": "play",
  "button": "left",
  "expect": "ACT   \\. play=1",
  "seconds": 10
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 220,
  "y": 718,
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
    "program": {"x": 220, "y": 718, "corrections": "<volatile>"}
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
    "expected": "ACT   \\. play=1",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "play",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**61. `run_for`**: OK fill: the bar's pre-buffer filled

<details><summary>call and reply</summary>

```json
{
  "frames": 220,
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "cycles": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**62. `send_mouse`**: OK pause for the still: the song paused where the bar is full

<details><summary>call and reply</summary>

```json
{
  "target": "play",
  "button": "left",
  "expect": "ACT   \\. play=0",
  "seconds": 10
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 220,
  "y": 718,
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
    "program": {"x": 220, "y": 718, "corrections": "<volatile>"}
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
  "verify": {
    "checked": true,
    "seen": true,
    "expected": "ACT   \\. play=0",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "play",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**63. `send_mouse`**: OK rewind for the still: the song back at its first row

<details><summary>call and reply</summary>

```json
{
  "target": "rewind",
  "button": "left",
  "expect": "ACT   \\. seek ms=0",
  "seconds": 10
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 40,
  "y": 718,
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
    "program": {"x": 40, "y": 718, "corrections": "<volatile>"}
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
    "expected": "ACT   \\. seek ms=0",
    "verdict": "TARGET",
    "line": "<volatile>",
    "seen_before_waiting": "<volatile>",
    "lines_before": "<volatile>",
    "waited_s": "<volatile>",
    "lines_total": "<volatile>"
  },
  "target": "rewind",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**64. `send_mouse`**: OK park: the pointer off every control

<details><summary>call and reply</summary>

```json
{
  "target": "pattern"
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "x": 512,
  "y": 252,
  "units": "screen",
  "route": "guest",
  "pointer": {
    "screen": "<volatile>",
    "mouse": "<volatile>",
    "buttons": [],
    "bios_mode": "0x6d",
    "vbe_mode": "0x105",
    "program": {"x": 512, "y": 252, "corrections": "<volatile>"}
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
    "checked": false,
    "why": "no `expect` was given, so the reply says what went into the guest and NOT that the program took it; pass expect=<E9 pattern> to confirm its reaction"
  },
  "target": "pattern",
  "screen": "<volatile>",
  "identified_at_stop": 746,
  "session": {"alive": true, "running": false, "altered": true, "range_widened": "<volatile>"}
}
```

</details>

**65. `run_for`**: OK still: the meter has fallen and the picture is still

<details><summary>call and reply</summary>

```json
{
  "frames": 200,
  "seconds": 30
}
```

```json
{
  "summary": "<volatile>",
  "status": "ok",
  "verdict": "ELAPSED",
  "polls": "<volatile>",
  "pc": "<volatile>",
  "cpu_mode": "<volatile>",
  "frame": "<volatile>",
  "regs": "<volatile>",
  "watches": [],
  "cause": "<volatile>",
  "e9": "<volatile>",
  "stop_seq": "<volatile>",
  "instruction": "<volatile>",
  "emulated_before_s": "<volatile>",
  "emulated_after_s": "<volatile>",
  "frame_before": "<volatile>",
  "frame_after": "<volatile>",
  "cycles": "<volatile>",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

</details>

**66. `screen_view`**: OK screen: mode M_LIN8, 1024x768 by palette index

<details><summary>call and reply</summary>

```json
{
  "dest": "./tmp/demos/rechip/screen.png"
}
```

```json
{
  "summary": "screen_view M_LIN8: 1024x768 at [0, 0] pixels; 1024x768 PNG x1, inline",
  "status": "ok",
  "vga_mode": "M_LIN8",
  "kind": "pixel",
  "width": 1024,
  "height": 768,
  "mode": "render",
  "crop": [0, 0, 1024, 768],
  "screen_indexed": true,
  "entries": 256,
  "image": {
    "path": "./tmp/demos/rechip/screen.png",
    "bytes": "<volatile>",
    "sha256": "<volatile>",
    "width": 1024,
    "height": 768,
    "scale": 1,
    "indexed": true,
    "inline": true
  },
  "display_start": "0h",
  "session": {
    "alive": true,
    "running": false,
    "altered": true,
    "range_widened": {"x": 2050, "y": 767}
  }
}
```

Also attached: image/png.

</details>

**67. `close`**: OK close: closed: DOSBox-X quit on its own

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
  "cwd": "<volatile>",
  "conf": "<volatile>",
  "conf_digest": "<volatile>",
  "watched": true,
  "bound_s": 14400,
  "elapsed_s": "<volatile>",
  "captures": "<volatile>",
  "state_dir": "<volatile>",
  "ended_by": "quit",
  "exit_code": 0,
  "omitted": ["stdout_tail", "errorlog_tail"],
  "how": "close(detail=True) keeps the emulator's last words on a clean quit too; once a close has answered its output is gone (the logfile stays at its path)",
  "draft": "<volatile>",
  "session": {"alive": false, "running": false, "altered": false}
}
```

</details>
