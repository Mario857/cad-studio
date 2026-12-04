# plant-label-stakes — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 3.94 cm3, bbox 60x3.8x107 mm, 1 body, 996 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.41 mm (p2), median 2.36 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (-90, 0, 0): support 0.0 cm2, overhang 0.8 cm2, contact 18.1 cm2, h 4 mm |
| support | OK | supports off, brim off |
| strength | OK | ~6.0 MPa peak vs 45 MPa XY (along layers), safety factor ~7.6 near [-0.0, -0.9, 2.1] [rough beam estimate, solid section] |
| slice | OK | 39m, 23.6 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~24 g, 39 min, ~EUR 0.52; first print risk: MEDIUM |

## Files

- **stl**: `plant-label-stakes.stl`
- **step**: `plant-label-stakes.step`
- **print**: `plant-label-stakes.3mf`
- **preview**: `preview.png`
