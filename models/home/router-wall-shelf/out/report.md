# router-wall-shelf — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 115.27 cm3, bbox 180x153x70 mm, 1 body, 228 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.97 mm (p2), median 3.63 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 0.3 cm2, overhang 0.3 cm2, contact 227.4 cm2, h 70 mm [next: -Y down 225.6; +X down 274.9] |
| support | OK | supports off, brim off |
| strength | OK | ~2.0 MPa peak vs 22 MPa Z (across layers), safety factor ~10.8 near [0.0, 151.8, 14.3] [rough beam estimate, solid section] |
| slice | OK | 2h28m, 95.9 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~96 g, 148 min, ~EUR 2.11; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `router-wall-shelf.stl`
- **step**: `router-wall-shelf.step`
- **print**: `router-wall-shelf.3mf`
- **preview**: `preview.png`
