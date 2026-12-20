# taper-gap-gauge — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 30.64 cm3, bbox 220x20x12 mm, 1 body, 23116 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.70 mm (p2), median 11.4 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.0 cm2, contact 23.8 cm2, h 12 mm |
| support | OK | supports off, brim on |
| strength | SKIP | no META force/loads declared |
| slice | OK | 31m, 16.0 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~16 g, 31 min, ~EUR 0.35; first print risk: MEDIUM |

## Files

- **stl**: `taper-gap-gauge.stl`
- **step**: `taper-gap-gauge.step`
- **print**: `taper-gap-gauge.3mf`
- **preview**: `preview.png`
