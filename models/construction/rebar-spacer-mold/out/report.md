# rebar-spacer-mold — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 31.18 cm3, bbox 146.6x50.5x25 mm, 2 body, 17534 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.73 mm (p2), median 3.96 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 0.0 cm2, overhang 0.8 cm2, contact 21.8 cm2, h 25 mm |
| support | OK | supports off, brim off |
| strength | OK | ~13.2 MPa peak vs 45 MPa XY (along layers), safety factor ~3.4 near [68.4, -0.1, 21.2] [rough beam estimate, solid section] |
| slice | OK | 48m, 26.1 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~26 g, 48 min, ~EUR 0.57; first print risk: MEDIUM |

## Files

- **stl**: `rebar-spacer-mold.stl`
- **step**: `rebar-spacer-mold.step`
- **print**: `rebar-spacer-mold.3mf`
- **preview**: `preview.png`
