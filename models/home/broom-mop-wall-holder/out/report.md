# broom-mop-wall-holder — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 82.87 cm3, bbox 55x43x85 mm, 1 body, 900 tris, 2 sealed cavity |
| status | OK | draft |
| walls | OK | thinnest ~1.50 mm (p2), median 5.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | -Y down: support 11.6 cm2, overhang 12.1 cm2, contact 46.5 cm2, h 43 mm [next: +X down 128.8; -X down 129.1] |
| support | WARN | supports ON (tree), brim off for 11.6 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~1.2 MPa peak vs 50 MPa XY (along layers), safety factor ~43.4 near [0.0, 0.0, 11.0] [rough beam estimate, solid section] |
| slice | OK | 1h06m, 42.9 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~43 g, 66 min, ~EUR 0.86; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `broom-mop-wall-holder.stl`
- **step**: `broom-mop-wall-holder.step`
- **print**: `broom-mop-wall-holder.3mf`
- **preview**: `preview.png`
