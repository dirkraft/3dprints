# Faucet spray face

**Status:** testing Rev 6 (PLA fit check), next: seal test, then PETG
**Material:** PLA for fit tests, PETG for the real part
**Started:** 2026-12

## Goal

Replace the broken black spray face on a pull-out kitchen faucet wand. The original (acetal/POM, part mark
"A312…") split along its rim, so spray mode sprays out the side. Brand and part number are unknown, and
gluing failed (epoxy won't bond to POM), so this is a printed replacement.
Reused from the original: the small aerator insert and its rubber gasket.

## Key measurements (as modeled in Rev 6)

| Feature | Value (mm) | Notes |
|---|---|---|
| Thread | right-hand, 2.0 pitch | 3½ turns, runs to the floor |
| Thread crest ID (tooth tips) | 50.2 | sets side play; original part 49.5 |
| Thread root Ø (valley bottoms) | 52.2 | chrome male thread OD 51.4 |
| Tooth form | 30° / 40° flanks | follows chrome tooth + 0.15 side clearance; 40° underside prints clean |
| Outside Ø | 55.9 | matches chrome wand OD |
| Rim → floor | 7 at wall, 9.9 at collar | inside floor domed; face 2 thick |
| Rim → outside face / collar top → face | 11.9 / 14.0 | outside face flat (original is domed) |
| Sealing ridge | ID 41 / OD 45 / 2 high | ~2 from the wall |
| Center collar | OD 23.6, bore 21.2, 2.1 above rim | 1×45° chamfer at top |
| Aerator lip | 0.5 in, 2 tall, 1.5 below chamfer | 45° underside |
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

## Print settings that worked

H2D, 0.4 nozzle, **0.12mm Fine** process, **Generic PLA** (not the high-speed profile: hotter = more droop).
4–5 walls, no supports, no brim (except the narrow test ring if needed), seam back/aligned, XY compensation 0.
**Door/lid open for PLA.** Overhang slowdown on (50–100% bins at 10 mm/s), force cooling for overhangs,
overhang fan 100%. For PETG: door closed, 5 walls, 100% infill.

## Next steps

- [ ] Print Rev 6 full part, check fit
- [ ] Marker witness test: ink the head's O-ring and white insert rings, screw on, check where the ridge
      and collar touch
- [ ] Water test: stream mode, then spray mode; note where it leaks
- [ ] Drill spray holes to size if needed
- [ ] PETG print
- [ ] Optional: domed face like the original (H2D second nozzle for breakaway support interface)
