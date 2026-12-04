# extension-cord-wall-hanger — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 126.37 cm3, bbox 90x58x120 mm, 1 body, 2372 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.45 mm (p2), median 11.22 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | stable face: support 1.9 cm2, overhang 4.9 cm2, contact 0.0 cm2, h 123 mm [next: -X down 119.7; +X down 131.1] |
| support | WARN | supports ON (tree), brim on for 1.9 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid; wobbly on bed (tips at 0 deg) |
| strength | OK | ~1.4 MPa peak vs 50 MPa XY (along layers), safety factor ~35.0 near [-1.4, -3.3, 117.3] [rough beam estimate, solid section] |
| slice | OK | 2h06m, 69.0 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~69 g, 126 min, ~EUR 1.38; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `extension-cord-wall-hanger.stl`
- **step**: `extension-cord-wall-hanger.step`
- **print**: `extension-cord-wall-hanger.3mf`
- **preview**: `preview.png`
