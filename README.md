# 3D prints

Printer: Bambu Lab H2D (0.4 nozzles). Slicer: Bambu Studio.

## Projects

| Project | Description |
|---|---|
| [aquarium-stand-clips](aquarium-stand-clips/) | Stand attachment that keeps the tank from sliding off |
| [cup-holder-riser](cup-holder-riser/) | Spacer for deep cup wells in a car |
| [dish-rack-stilts](dish-rack-stilts/) | Risers that lift a dish rack over a high sink lip |
| [faucet-spray-face](faucet-spray-face/) | Replacement spray face for a pull-out kitchen faucet wand |
| [fidget-sheet-tube](fidget-sheet-tube/) | Screw-cap tube with tethered cap for a printed fidget sheet |
| [springy-kitty-canister](springy-kitty-canister/) | Screw-cap canister with a two-color cat lid for a flexi kitty |

## Layout

Each project folder follows [_template](_template/):

- `README.md` — notes: goal, key measurements, rev log, next steps
- `src/` — source of truth (`.scad`, CAD files)
- `out/` — generated exports (STL); can be regenerated from `src/`
- `print/` — Bambu `.3mf` files with the slicer settings that worked
- `ref/` — photos, measurement sheets, reference drawings

New project: copy `_template/` to a new folder and add a row above.
