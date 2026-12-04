# bike-helmet-hook — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 28.89 cm3, bbox 45x153.6x99 mm, 1 body, 32304 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.89 mm (p2), median 9.55 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | -Y down: support 6.8 cm2, overhang 16.1 cm2, contact 24.6 cm2, h 154 mm [next: stable face 98.5; top down 113.4] |
| support | WARN | supports ON (tree), brim off for 6.8 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~2.4 MPa peak vs 50 MPa XY (along layers), safety factor ~20.6 near [0.0, 102.9, -18.4] [rough beam estimate, solid section] |
| slice | OK | 1h35m, 31.2 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~31 g, 95 min, ~EUR 0.62; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `bike-helmet-hook.stl`
- **step**: `bike-helmet-hook.step`
- **print**: `bike-helmet-hook.3mf`
- **preview**: `preview.png`
