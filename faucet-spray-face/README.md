# Faucet spray face

**Status:** parked. Rev 11 is the keeper (center stream seals). Spray mode leaks, including back into the wand body, so don't use the sprayer with this part.
**Material:** PLA for fit tests, PETG for the real part
**Started:** 2026-12

## Goal

Replace the broken black spray face on a pull-out kitchen faucet wand. The original (acetal/POM, part mark
"A312…") split along its rim, so spray mode sprays out the side. Brand and part number are unknown, and
gluing failed (epoxy won't bond to POM), so this is a printed replacement.
Reused from the original: the small aerator insert and its rubber gasket.

## Files

- `out/` has Rev 11 (keeper), Rev 12 (matches `src/`, untested) and the Rev 5 thread ring.
- Superseded exports and sheets are in `out/old/` and `ref/old/`.
- To rebuild Rev 11 from `src/`: set `lip_depth = 1.0`.

## Key measurements (as modeled in Rev 12)

Numbered sheet: `ref/spray_face_rev12_numbered.pdf` (give changes as "#13 → 45.5").

| Feature | Value (mm) | Notes |
|---|---|---|
| Thread | right-hand, 2.0 pitch | 4 turns, runs to the floor (8.0) |
| Thread crest ID (tooth tips) | 50.2 | sets side play; original part 49.5 |
| Thread root Ø (valley bottoms) | 52.2 | chrome male thread OD 51.4 |
| Tooth form | 30° / 40° flanks | follows chrome tooth + 0.15 side clearance; 40° underside prints clean |
| Outside Ø | 55.9 | matches chrome wand OD |
| Rim → floor | 8.0 at wall, 10.4 at collar | inside floor domed; face 1.5 thick at collar |
| Rim → outside face / collar top → face | 11.9 / 14.0 | outside face flat (original is domed) |
| Sealing ridge | ID 42 / OD 45.5 / 1.5 high | ~2 from the wall |
| Center collar | OD 24.0, bore 21.2, 2.1 above rim | wall 1.4; 1×45° chamfer at top; prints ~0.3 under on OD |
| Aerator lip | 0.5 in, 2 tall, 1.25 below chamfer | 45° underside |
| Exit | 1.5 × 45° chamfer | was an R2 flare: unprintable face-down |
| Spray holes | 2 rings (Ø35, Ø38), 18 each, staggered | modeled Ø1.5; original 1.0 |

Main knobs at the top of `src/spray_face.scad`: `fit_offset` (whole thread on diameter), `crest_d`,
`root_d`, `ax_clear`, `flank_upper`, `hole_d`, `flat_face`. Export the thread test ring with
`openscad -D 'part="ring"' -o out/thread_ring.stl src/spray_face.scad`.

## Revision log

- **Rev 1:** first model. Would not thread on.
- **Rev 2:** thread opened 1 mm, holes 0.8 → 1.5 (0.8 printed closed). Still would not thread on.
- **Test rings (1.5 mm, 16 TPI):** no luck. Root cause found: the thread was modeled **left-hand**.
- **Rev 3:** fixed to right-hand. 2.0 pitch confirmed (ring threads on). Ring was ~2 mm short in
  circumference; opened up. Teeth turned out ~1.6× too fat (modeling bug), which also caused droop on the
  tooth undersides. Fixed tooth shape, undersides 45°.
- **Rev 4:** too loose (one side could lift off). The earlier opening-up had been compensating for the fat
  teeth. Crest 50.0 / root 52.0, tooth follows chrome tooth shape, underside 40°, OD 55.9.
- **Rev 5:** Rev 4 ring was just barely too snug, so whole thread +0.2 on diameter (`fit_offset`). First
  full-part prints failed: exit flare overhang printed into air.
- **Rev 6:** exit flare → 45° chamfer; aerator lip underside 45°.
- **Rev 7:** from Rev 6 test print: collar OD 23.6 → 23.2 (#15); floor at wall 7.0 → 8.0 (#7), collar end held
  at 9.9 (#8), so the floor slope is gentler. Threads extended to the new floor (#5 7 → 8). Ridge stays 2.0
  above the floor, so its top sits ~0.75 deeper than in Rev 6.
- **Rev 8:** from Rev 7 test print: ridge looked like it contacted the head first and held the other
  features off their seal. Ridge height 2.0 → 1.5 (#14).
- **Rev 9:** Rev 8 better but still not sealing. Floor at collar 9.9 → 10.4 (#8); rim → face held at 11.9
  (#9), so the face at the collar thins 2.0 → 1.5 (#10).
  Ridge ID 41 → 42 (#12), OD 45 → 45.5 (#13).
- **Rev 10:** collar OD 23.2 → 23.7 (#15, wall 1.0 → 1.25); straight bore above the aerator lip 1.5 → 1.0
  (#19), so the lip sits 0.5 higher and the bore below it is 0.5 longer.
- **Rev 11:** Rev 10 not much better. Collar OD measured 23.4 on the print vs 23.7 modeled, so #15 → 24.0
  to land ~23.7 as printed.
- **Rev 12:** Rev 11 result: center stream works with no stray leaks; spray mode still not right.
  Straight bore above the aerator lip 1.0 → 1.25 (#19).

## Print settings that worked

H2D, 0.4 nozzle, **0.12mm Fine** process, **Generic PLA** (not the high-speed profile: hotter = more droop).
4–5 walls, no supports, no brim (except the narrow test ring if needed), seam back/aligned, XY compensation 0.
**Door/lid open for PLA.** Overhang slowdown on (50–100% bins at 10 mm/s), force cooling for overhangs,
overhang fan 100%. For PETG: door closed, 5 walls, 100% infill.

## Next steps

- [x] Rev 11: center stream seals
- [ ] ~~Print Rev 12, test spray mode~~ (parked; Rev 12 untested)
- [ ] Final: Rev 11 in clear PETG
- [ ] Marker witness test: ink the head's O-ring and white insert rings, screw on, check where the ridge
      and collar touch
- [ ] Water test: stream mode, then spray mode; note where it leaks
- [ ] Drill spray holes to size if needed
- [ ] PETG print
- [ ] Optional: domed face like the original (H2D second nozzle for breakaway support interface)
