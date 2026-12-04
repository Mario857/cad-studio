# soil-block-maker — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 27.78 cm3, bbox 103.2x36x56 mm, 2 body, 4474 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.86 mm (p2), median 6.93 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 6.6 cm2, contact 20.5 cm2, h 56 mm |
| support | OK | supports off, brim on |
| strength | SKIP | no META force/loads declared |
| slice | OK | 57m, 23.0 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~23 g, 57 min, ~EUR 0.51; first print risk: MEDIUM |

## Files

- **stl**: `soil-block-maker.stl`
- **step**: `soil-block-maker.step`
- **print**: `soil-block-maker.3mf`
- **preview**: `preview.png`
