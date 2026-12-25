# kitchen-scissors-wall-mount — PASS (3 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 59.93 cm3, bbox 80x21x100 mm, 1 body, 6094 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.08 mm (p2), median 4.73 mm |
| spec | WARN | 3 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 13 passed: left screw, left screw head, left screw driver, right screw, right screw head, right screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.1 cm2, overhang 0.5 cm2, contact 6.7 cm2, h 100 mm |
| support | WARN | supports off, brim on; wobbly on bed (tips at 8 deg) |
| strength | OK | ~1.9 MPa peak vs 22 MPa Z (across layers), safety factor ~11.5 near [0.0, 2.0, 71.0] [beam at declared root, 2 loads together, solid section] |
| slice | OK | 1h39m, 34.2 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~34 g, 99 min, ~EUR 0.75; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `kitchen-scissors-wall-mount.stl`
- **step**: `kitchen-scissors-wall-mount.step`
- **print**: `kitchen-scissors-wall-mount.3mf`
- **preview**: `preview.png`
