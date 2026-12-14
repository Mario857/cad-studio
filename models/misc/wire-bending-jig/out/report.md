# wire-bending-jig — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 41.2 cm3, bbox 120x87x8.6 mm, 7 body, 16136 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.75 mm (p2), median 8.6 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 7 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 0.0 cm2, overhang 0.4 cm2, contact 50.0 cm2, h 9 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 56m, 25.8 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~26 g, 56 min, ~EUR 0.57; first print risk: MEDIUM |

## Files

- **stl**: `wire-bending-jig.stl`
- **step**: `wire-bending-jig.step`
- **print**: `wire-bending-jig.3mf`
- **preview**: `preview.png`
