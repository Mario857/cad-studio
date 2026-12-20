# band-clamp-corners — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 23.28 cm3, bbox 35x35x36 mm, 1 body, 2046 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.90 mm (p2), median 16.64 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | OK | tips at 36.3 deg toward +X (COM margin 12.9 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.2 cm2, contact 8.2 cm2, h 36 mm |
| support | OK | supports off, brim off |
| strength | WARN | ~29.0 MPa peak vs 45 MPa XY (along layers), safety factor ~1.6 near [9.3, 9.3, 8.7] [rough beam estimate, solid section] — below target 3 |
| slice | OK | 53m, 31.6 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~32 g, 53 min, ~EUR 0.70; first print risk: MEDIUM |

## Files

- **stl**: `band-clamp-corners.stl`
- **step**: `band-clamp-corners.step`
- **print**: `band-clamp-corners.3mf`
- **preview**: `preview.png`
