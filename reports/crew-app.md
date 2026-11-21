# GhostField Crew app

## What it does
- One agent, `ghostfield` (`agents/ghostfield.json`): explains Wi-Fi dead zones and room bass modes, states the model limits (2D, relative signal not dBm, horizontal modes only), links to https://prabodh1231.github.io/ghostfield/.
- One skill, `ghostfield-guide`, with the links and the mode formula.
- One tool, `ghostfield_room_modes` (declared under `agentTools` in `app.json`). Input: `length_m`, `width_m` (0.5 to 50), optional `count` (1 to 20). Output: lowest modes with type (axial or tangential) and Hz, using f = c/2 * sqrt((nx/L)^2 + (ny/W)^2), c = 343 m/s. Example: 5 m x 4 m gives 34.3 Hz (1,0) and 42.9 Hz (0,1).
- Backend `backend/server.py`: standard-library HTTP server. `POST /agent-tools` checks the app proxy signature (`verify_proxy_request`) and denies the call if it fails or the host module is missing. `/health` is open. Input is validated and the body is capped at 16 KB. No secrets, no outbound network calls.

## Install and run
```
kirocrew app install C:\Users\prabo\Projects\ghostfield-crew
kirocrew app enable ghostfield-crew
```
Then chat with the `ghostfield` agent: "My room is 5 m by 4 m. Why is the bass boomy?" Local test: `python tests/test_server.py`.

## Tested
- 3 unit tests pass (mode math, input validation, HTTP route with the signature check mocked both ways).

## Not tested
- `kirocrew app install` and `enable` were not run (they change the user's install).
- The real proxy signature: only mocked.
- Whether the agent sees the tool without listing it in `tools` (modelled on the design-tweak, dev-fleet and issue-radar apps in `~/.kiro/crew/app-sources`; `tools` is left empty).
- No `--ui` page; no chat with a real model.
- The bass link is the site root: `/bass/` is not deployed yet.
