# bike-pump-wall-mount — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 62.23 cm3, bbox 80x65x100 mm, 1 body, 1972 tris |
| status | OK | draft |
| walls | OK | thinnest ~4.49 mm (p2), median 6.38 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 11 passed: lower screw, lower screw head, lower screw driver, upper screw, upper screw head, upper screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.7 cm2, contact 78.0 cm2, h 65 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.8 MPa peak vs 22 MPa Z (across layers), safety factor ~28.3 near [27.0, 6.0, 58.2] [beam at declared root, solid section] |
| slice | OK | 1h21m, 33.7 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~34 g, 81 min, ~EUR 0.74; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `bike-pump-wall-mount.stl`
- **step**: `bike-pump-wall-mount.step`
- **print**: `bike-pump-wall-mount.3mf`
- **preview**: `preview.png`
