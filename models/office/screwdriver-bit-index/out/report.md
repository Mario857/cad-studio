# screwdriver-bit-index — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 97.63 cm3, bbox 80x96x14 mm, 1 body, 1084 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 17.65 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 0.0 cm2, overhang 1.0 cm2, contact 75.3 cm2, h 14 mm [next: top down 70.3; +X down 95.2] |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 1h07m, 43.9 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~44 g, 67 min, ~EUR 0.88; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `screwdriver-bit-index.stl`
- **step**: `screwdriver-bit-index.step`
- **print**: `screwdriver-bit-index.3mf`
- **preview**: `preview.png`
