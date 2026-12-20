# wall-mixer-jig — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 22.66 cm3, bbox 190x9x40 mm, 1 body, 6220 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.27 mm (p2), median 4.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (-90, 0, 0): support 0.0 cm2, overhang 0.8 cm2, contact 63.5 cm2, h 9 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 33m, 21.2 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~21 g, 33 min, ~EUR 0.47; first print risk: MEDIUM |

## Files

- **stl**: `wall-mixer-jig.stl`
- **step**: `wall-mixer-jig.step`
- **print**: `wall-mixer-jig.3mf`
- **preview**: `preview.png`
