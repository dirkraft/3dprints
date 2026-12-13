# Fidget sheet tube

**Status:** done. Printed and working.
**Material:** PLA
**Started:** 2026-12

## Goal

Kid-proof storage for a rolled-up printed fidget sheet: screw cap, tied to the tube with a cord so it
doesn't get lost.

The sheet is [TriFlex - Super Flexible Fabric](https://makerworld.com/en/models/1958162-triflex-super-flexible-fabric#profileId-2104740)
by Rossero. Its license (Standard Digital File License) doesn't allow redistribution, so only the link is
kept here.

## Key measurements

| Feature | Value (mm) | Notes |
|---|---|---|
| Inside diameter | 40 | |
| Inside depth | 202 | sheet is 200 |
| Outside Ø | 50.6 | cap and bands flush |
| Height closed | 211.1 | body 204, cap 18.9 |
| Thread | 4.0 pitch, 1.2 deep, 45° flanks | right-hand, 12 neck |
| Thread clearance | 0.3 radial | `CL` in the source |
| Cord window / cap bar | | cord up to 2 thick |

## Build

`pip install numpy trimesh manifold3d`, then `python src/tube.py` writes both STLs to `out/`.

## Revision log

- **Rev 1:** plain tube, knurled screw cap.
- **Rev 2:** cord tie points (external eyelet on the tube, recessed bar in the cap). Eyelet stuck out too far.
- **Rev 3:** flush window and bar on the tube, smooth cap. This is the printed version.

## Print settings that worked

H2D, 0.4 nozzle, **0.20mm Standard**, **Generic PLA**, textured PEI plate. 2 walls, 15% infill, no supports,
auto brim, seam random. Body and cap on one plate. The full record is `print/fidget-sheet-tube.3mf`.

## Cord

About 30 cm of cord, leaving about 15 cm between the knots. Keep it short so it can't loop around a child's neck.

## Photos

![Unrolled sheet, tube and cap](ref/unrolled.jpg)
![Sheet rolled into the tube](ref/rolled-in-tube.jpg)
![Closed](ref/closed.jpg)
