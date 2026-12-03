# coaster-holder — PASS (3 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | WARN | 142.21 cm3, bbox 100x100x94 mm, 6 body, 5988 tris — 6 bodies but build() declares 5 parts: smallest is 15889.49 mm3 at (0.0, 0.0, 49.0); stray solid / missing union, or a part is in several pieces |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 4.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 5 parts print separately, closest pair 0.50 mm |
| use | OK | tips at 39.7 deg toward -X incl. 200 g load (COM margin 49.4 mm) |
| orient | OK | stable face: support 4.1 cm2, overhang 30.4 cm2, contact 0.0 cm2, h 96 mm [next: stable face 174.4; stable face 174.9] |
| support | WARN | supports ON (tree), brim on for 4.1 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid; wobbly on bed (tips at 2 deg) |
| strength | OK | ~0.0 MPa peak vs 50 MPa XY (along layers), safety factor ~3983.3 near [29.5, 0.0, 22.0] [rough beam estimate, solid section] |
| slice | OK | 3h51m, 114.7 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~115 g, 231 min, ~EUR 2.29; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `coaster-holder.stl`
- **step**: `coaster-holder.step`
- **print**: `coaster-holder.3mf`
- **preview**: `preview.png`
