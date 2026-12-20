# picture-hanging-marker — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 27.36 cm3, bbox 16x16.1x292 mm, 1 body, 822 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.46 mm (p2), median 9.15 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 0.0 cm2, overhang 1.6 cm2, contact 14.8 cm2, h 16 mm |
| support | OK | supports off, brim off |
| strength | OK | ~3.3 MPa peak vs 45 MPa XY (along layers), safety factor ~13.6 near [8.0, 2.2, 86.1] [rough beam estimate, solid section] |
| slice | OK | 26m, 16.3 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~16 g, 26 min, ~EUR 0.36; first print risk: MEDIUM |

## Files

- **stl**: `picture-hanging-marker.stl`
- **step**: `picture-hanging-marker.step`
- **print**: `picture-hanging-marker.3mf`
- **preview**: `preview.png`
