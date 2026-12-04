# caulk-finishing-tool — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 17.79 cm3, bbox 72x72x4 mm, 1 body, 9532 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.18 mm (p2), median 4.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.7 cm2, contact 45.3 cm2, h 4 mm |
| support | OK | supports off, brim off |
| strength | OK | ~1.7 MPa peak vs 45 MPa XY (along layers), safety factor ~26.9 near [-32.7, -32.7, 1.7] [rough beam estimate, solid section] |
| slice | OK | 19m, 12.7 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~13 g, 19 min, ~EUR 0.28; first print risk: MEDIUM |

## Files

- **stl**: `caulk-finishing-tool.stl`
- **step**: `caulk-finishing-tool.step`
- **print**: `caulk-finishing-tool.3mf`
- **preview**: `preview.png`
