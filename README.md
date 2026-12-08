# 3D prints

Printer: Bambu Lab H2D (0.4 nozzles). Slicer: Bambu Studio.

## Projects

| Project | Status | Description |
|---|---|---|
| [faucet-spray-face](faucet-spray-face/) | Testing Rev 6 (PLA) | Replacement spray face for a pull-out kitchen faucet wand |

## Layout

Each project folder follows [_template](_template/):

- `README.md` — notes: goal, key measurements, rev log, next steps
- `src/` — source of truth (`.scad`, CAD files)
- `out/` — generated exports (STL); can be regenerated from `src/`
- `print/` — Bambu `.3mf` files with the slicer settings that worked
- `ref/` — photos, measurement sheets, reference drawings

New project: copy `_template/` to a new folder and add a row above.
