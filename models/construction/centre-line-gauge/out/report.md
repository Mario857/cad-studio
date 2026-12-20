# centre-line-gauge — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 55.44 cm3, bbox 160x46x26 mm, 2 body, 13654 tris |
| status | OK | draft |
| walls | OK | thinnest ~6.76 mm (p2), median 12.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 0.5 cm2, overhang 0.7 cm2, contact 38.5 cm2, h 26 mm |
| support | OK | supports off, brim off |
| strength | OK | ~10.7 MPa peak vs 45 MPa XY (along layers), safety factor ~4.2 near [-78.3, 1.2, 20.9] [rough beam estimate, solid section] |
| slice | OK | 44m, 25.1 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~25 g, 44 min, ~EUR 0.55; first print risk: MEDIUM |

## Files

- **stl**: `centre-line-gauge.stl`
- **step**: `centre-line-gauge.step`
- **print**: `centre-line-gauge.3mf`
- **preview**: `preview.png`
