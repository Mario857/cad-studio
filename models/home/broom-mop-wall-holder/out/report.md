# broom-mop-wall-holder — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 53.67 cm3, bbox 55x70x85 mm, 1 body, 1972 tris |
| status | OK | draft |
| walls | OK | thinnest ~4.49 mm (p2), median 6.38 mm |
| spec | WARN | 3 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 16 passed: lower screw, lower screw head, lower screw driver, upper screw, upper screw head, upper screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.3 cm2, contact 45.1 cm2, h 70 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.5 MPa peak vs 22 MPa Z (across layers), safety factor ~42.6 near [21.5, 6.0, 41.3] [beam at declared root, solid section] |
| slice | OK | 1h17m, 26.1 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~26 g, 77 min, ~EUR 0.57; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `broom-mop-wall-holder.stl`
- **step**: `broom-mop-wall-holder.step`
- **print**: `broom-mop-wall-holder.3mf`
- **preview**: `preview.png`
