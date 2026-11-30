# foil-cling-film-cutter — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 322.89 cm3, bbox 303x64x80 mm, 1 body, 1568 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 20.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 0.9 cm2, overhang 2.0 cm2, contact 46.4 cm2, h 80 mm [next: top down 368.3; -Y down 409.7] |
| support | WARN | supports ON (tree), brim off for 0.9 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~0.1 MPa peak vs 50 MPa XY (along layers), safety factor ~363.5 near [2.3, 61.3, 3.4] [rough beam estimate, solid section] |
| slice | OK | 2h41m, 138.5 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~138 g, 161 min, ~EUR 2.77; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `foil-cling-film-cutter.stl`
- **step**: `foil-cling-film-cutter.step`
- **print**: `foil-cling-film-cutter.3mf`
- **preview**: `preview.png`
