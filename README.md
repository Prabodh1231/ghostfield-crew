# GhostField Crew

A Kiro Crew app with one agent and one tool for [GhostField](https://prabodh1231.github.io/ghostfield/), a 2D wave-physics engine that maps Wi-Fi dead zones and room bass modes in the browser.

- Agent `ghostfield`: explains dead zones and bass modes, links to the apps.
- Tool `ghostfield_room_modes`: lowest horizontal room modes (Hz) for a rectangular room.

## Install

```bash
git clone https://github.com/Prabodh1231/ghostfield-crew
cd ghostfield-crew
kirocrew app install .
kirocrew app enable ghostfield-crew
```

Needs Python 3 (standard library only). Test: `python tests/test_server.py`.

## What it does

Agent `ghostfield` explains Wi-Fi dead zones and room bass modes, and links to the GhostField engine apps.

Tool `ghostfield_room_modes`: takes room length and width in meters, returns the lowest horizontal bass modes in Hz. Example: a 5m by 4m room has modes at 34 Hz and 42.5 Hz.

License: MIT. Engine: https://github.com/Prabodh1231/ghostfield
