# Dish rack stilts

**Status:** done. Printed four round risers and two bar risers.
**Material:** PETG

## Goal

Raise an existing dish rack about an inch, so it drains properly over a high sink lip.

Modeled by hand in [Tinkercad](https://www.tinkercad.com/things/j4ev2Tzu9FG-dish-rack-stilts) (second design).
The Tinkercad design is the source, so `src/` is empty.

## Key measurements

| Feature | Value (mm) | Notes |
|---|---|---|
| Height | 25 | both risers |
| Top recess depth | 5 | both risers |
| Round: outside Ø | 26 | |
| Round: recess Ø | 22 | 2 wall |
| Bar: length | 61 | |
| Bar: width | 26 at base, 14 at top | sloped sides |
| Bar: recess | 10 × 57 | |

## Files

- `out/dish-rack-stilts.stl`: Tinkercad export with one of each riser.
- `print/dish-rack-stilts.3mf`: the same pair on a plate. Print as many as needed (4 round, 2 bar).

## Print settings that worked

Sliced for the Bambu A1, 0.4 nozzle, **0.20mm Standard**, **Generic PETG**, textured PEI plate. 3 walls,
15% gyroid infill, 2 top / 1 bottom shell layers, concentric ironing on top surfaces, octagram spiral top
pattern, random seam, no supports, auto brim. The full record is the `.3mf`.
