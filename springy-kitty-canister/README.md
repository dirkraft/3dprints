# Springy kitty canister

**Status:** modeled, not printed yet.
**Started:** 2026-12

## Goal

Storage for [Springy Kitty Flexi Fidget XXL](https://makerworld.com/en/models/3606713-springy-kitty-flexi-fidget-xxl#profileId-4177582)
by NUKDDD. Its license doesn't allow redistribution, so only the link is kept here.
Based on [fidget-sheet-tube](../fidget-sheet-tube/).

## Key measurements (Rev 2)

| Feature | Value (mm) | Notes |
|---|---|---|
| Inside diameter | 100 | |
| Inside depth | 42.2 | 42 requested |
| Body wall / floor | 1.2 / 1.2 | |
| Outside Ø | 102.4 body, 107.6 cap | cap lip gives a grip edge |
| Height closed | 45 | cap top 1.6 |
| Thread | 4.0 pitch, 1.2 deep, 45° flanks | 8 long |
| Thread clearance | 0.4 radial | `CL` in the source |
| Cat inlay | 0.6 deep | six poses, paws toward the rim on a 50 radius |

## Revision log

- **Rev 1:** copy of the fidget tube design at 100 ID, with cord tie points. STLs in `out/old/`.
- **Rev 2:** plain thin-walled cylinder, no tie points. Rev 1 and Rev 2 parts don't fit each other.

## Build

`pip install numpy trimesh manifold3d shapely`, then `python src/canister.py` writes three STLs and `canister_cap.3mf` to `out/`.

## Print settings (suggested)

0.2 mm layers, 3 walls, 15% infill, no supports. Body open end up, cap flat top down (the STL is already
oriented).

**Two-color lid:** open `out/canister_cap.3mf` (cap on filament 1, cats on filament 2). The two cap STLs are the
same parts without the filament assignment.
