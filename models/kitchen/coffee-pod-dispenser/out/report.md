# coffee-pod-dispenser — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 98.43 cm3, bbox 74.5x74.5x237 mm, 1 body, 1676 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.49 mm (p2), median 5.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | OK | tips at 20.2 deg toward -X incl. 35 g load (COM margin 36.8 mm) |
| orient | OK | as modeled: support 2.2 cm2, overhang 2.8 cm2, contact 53.6 cm2, h 237 mm [next: top down 523.0; +Y down 888.7] |
| support | WARN | supports ON (tree), brim off for 2.2 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~0.0 MPa peak vs 25 MPa Z (across layers), safety factor ~8202.3 near [0.0, 0.0, 49.0] [rough beam estimate, solid section] |
| slice | OK | 2h24m, 87.6 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~88 g, 144 min, ~EUR 1.75; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `coffee-pod-dispenser.stl`
- **step**: `coffee-pod-dispenser.step`
- **print**: `coffee-pod-dispenser.3mf`
- **preview**: `preview.png`
