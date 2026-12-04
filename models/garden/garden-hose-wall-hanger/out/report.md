# garden-hose-wall-hanger — PASS (4 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 270.19 cm3, bbox 94x197x110 mm, 1 body, 582 tris |
| status | OK | draft |
| walls | OK | thinnest ~9.61 mm (p2), median 13.96 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | +Y down: support 12.2 cm2, overhang 12.4 cm2, contact 25.1 cm2, h 197 mm [next: stable face 169.5; stable face 169.7] |
| support | WARN | supports ON (tree), brim off for 12.2 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | WARN | ~20.5 MPa peak vs 45 MPa XY (along layers), safety factor ~2.2 near [-0.0, -67.8, 8.3] [rough beam estimate, solid section] — below target 3 |
| slice | OK | 4h29m, 202.3 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~202 g, 269 min, ~EUR 4.45; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `garden-hose-wall-hanger.stl`
- **step**: `garden-hose-wall-hanger.step`
- **print**: `garden-hose-wall-hanger.3mf`
- **preview**: `preview.png`
