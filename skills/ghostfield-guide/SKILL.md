---
name: ghostfield-guide
description: Explain Wi-Fi dead zones and room bass modes and how to use the GhostField apps. Use when the user asks about GhostField, Wi-Fi dead zones, router placement, room modes or boomy bass.
always: false
---

# GhostField guide

- Wi-Fi app: https://prabodh1231.github.io/ghostfield/ - draw walls, drag the router, read the relative-signal heat map. It is a 2D model, not dBm.
- Bass app: same site, under `/bass/` once deployed. Horizontal room modes only.
- Room modes: for a rectangular room, f = (c / 2) * sqrt((nx / L)^2 + (ny / W)^2), c = 343 m/s. Call the `ghostfield_room_modes` tool for exact values.
- Dead zone: walls absorb and reflect; reflected waves cancel at some spots. Moving the router a metre often changes the map a lot.
- Source: https://github.com/Prabodh1231/ghostfield
