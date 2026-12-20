# radiator-drying-hook — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 46.03 cm3, bbox 102.5x91.5x40.5 mm, 1 body, 202 tris |
| status | OK | draft |
| walls | OK | thinnest ~4.00 mm (p2), median 15.55 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | stable face: support 0.0 cm2, overhang 35.7 cm2, contact 0.0 cm2, h 93 mm [next: as modeled 142.8; -X down 170.9] |
| support | OK | supports off, brim on |
| strength | WARN | ~22.6 MPa peak vs 45 MPa XY (along layers), safety factor ~2.0 near [-23.0, -82.3, 1.6] [rough beam estimate, solid section] — below target 3 |
| slice | OK | 1h36m, 30.1 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~30 g, 96 min, ~EUR 0.66; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `radiator-drying-hook.stl`
- **step**: `radiator-drying-hook.step`
- **print**: `radiator-drying-hook.3mf`
- **preview**: `preview.png`
