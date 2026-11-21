# GhostField Crew

A Kiro Crew app with one agent and one tool for [GhostField](https://prabodh1231.github.io/ghostfield/), a 2D wave-physics engine that maps Wi-Fi dead zones and room bass modes in the browser.

- Agent `ghostfield`: explains dead zones and bass modes, links to the apps.
- Tool `ghostfield_room_modes`: lowest horizontal room modes (Hz) for a rectangular room.

## Install

```bash
kirocrew app install C:\Users\prabo\Projects\ghostfield-crew
kirocrew app enable ghostfield-crew
```

Needs Python 3 (standard library only). Test: `python tests/test_server.py`.

License: MIT. Engine: https://github.com/Prabodh1231/ghostfield
