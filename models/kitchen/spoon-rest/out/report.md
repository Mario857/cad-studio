# spoon-rest — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 59.57 cm3, bbox 200x100x10 mm, 1 body, 1054 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.50 mm (p2), median 5.98 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | OK | tips at 88.9 deg toward -Y incl. 100 g load (COM margin 49.5 mm) |
| orient | OK | as modeled: support 0.0 cm2, overhang 0.0 cm2, contact 155.0 cm2, h 10 mm [next: -X down 106.6; +X down 106.6] |
| support | OK | supports off, brim off |
| strength | OK | ~0.0 MPa peak vs 22 MPa Z (across layers), safety factor ~6135.5 near [-51.3, 13.8, 14.9] [rough beam estimate, solid section] |
| slice | OK | 58m, 47.4 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~47 g, 58 min, ~EUR 1.04; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `spoon-rest.stl`
- **step**: `spoon-rest.step`
- **print**: `spoon-rest.3mf`
- **preview**: `preview.png`
