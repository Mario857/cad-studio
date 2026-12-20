# bottle-opener — PASS (4 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | WARN | 61.09 cm3, bbox 55x44x100 mm, 3 body, 764 tris — 3 bodies but build() declares 1 part: smallest is 1680.0 mm3 at (-14.5, 18.0, 50.0); stray solid / missing union, or return a list if they are separate parts |
| status | OK | draft |
| walls | OK | thinnest ~5.89 mm (p2), median 9.79 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 3 parts print separately, closest pair 8.00 mm |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 7.0 cm2, overhang 7.1 cm2, contact 6.9 cm2, h 100 mm [next: top down 73.3; +X down 80.3] |
| support | WARN | supports ON (tree), brim off for 7.0 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid; wobbly on bed (tips at 0 deg) |
| strength | WARN | ~28.6 MPa peak vs 45 MPa XY (along layers), safety factor ~1.6 near [-0.0, -7.6, 98.3] [rough beam estimate, solid section] — below target 3 |
| slice | OK | 1h57m, 55.9 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~56 g, 117 min, ~EUR 1.23; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `bottle-opener.stl`
- **step**: `bottle-opener.step`
- **print**: `bottle-opener.3mf`
- **preview**: `preview.png`
