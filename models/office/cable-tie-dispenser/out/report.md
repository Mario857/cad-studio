# cable-tie-dispenser — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 117.9 cm3, bbox 83x35x60 mm, 1 body, 636 tris |
| status | OK | draft |
| walls | OK | thinnest ~10.50 mm (p2), median 39.37 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 0.0 cm2, overhang 0.2 cm2, contact 28.1 cm2, h 60 mm [next: +Y down 0.5; top down 88.0] |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 52m, 44.4 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~44 g, 52 min, ~EUR 0.89; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `cable-tie-dispenser.stl`
- **step**: `cable-tie-dispenser.step`
- **print**: `cable-tie-dispenser.3mf`
- **preview**: `preview.png`
