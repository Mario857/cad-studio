# cup-hinge-jig — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 23.6 cm3, bbox 124x42.5x15.2 mm, 1 body, 30538 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.01 mm (p2), median 3.2 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 1.5 cm2, overhang 2.6 cm2, contact 17.7 cm2, h 42 mm |
| support | WARN | supports off, brim on; 1.5 cm2 needs support but supports=off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 55m, 19.9 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~20 g, 55 min, ~EUR 0.44; first print risk: MEDIUM |

## Files

- **stl**: `cup-hinge-jig.stl`
- **step**: `cup-hinge-jig.step`
- **print**: `cup-hinge-jig.3mf`
- **preview**: `preview.png`
