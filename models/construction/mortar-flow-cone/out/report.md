# mortar-flow-cone — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 35.22 cm3, bbox 110x108x60 mm, 1 body, 3424 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.34 mm (p2), median 2.94 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | OK | tips at 64.3 deg toward -Y (COM margin 53.6 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 2.4 cm2, contact 10.4 cm2, h 60 mm |
| support | OK | supports off, brim off |
| strength | OK | ~13.4 MPa peak vs 45 MPa XY (along layers), safety factor ~3.4 near [52.1, -0.0, 2.1] [rough beam estimate, solid section] |
| slice | OK | 1h12m, 36.0 g (0.24mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~36 g, 72 min, ~EUR 0.79; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `mortar-flow-cone.stl`
- **step**: `mortar-flow-cone.step`
- **print**: `mortar-flow-cone.3mf`
- **preview**: `preview.png`
