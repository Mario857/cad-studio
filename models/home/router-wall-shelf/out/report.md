# router-wall-shelf — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 160.79 cm3, bbox 180x156x70 mm, 1 body, 3304 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.02 mm (p2), median 5.0 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 19 passed: left screw, left screw head, left screw driver, right screw, right screw head, right screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.1 cm2, overhang 1.6 cm2, contact 230.6 cm2, h 70 mm |
| support | OK | supports off, brim off |
| strength | OK | ~14.0 MPa peak vs 45 MPa XY (along layers), safety factor ~3.2 near [-0.0, 13.0, 2.0] [beam at declared root, 2 loads together, solid section] |
| slice | OK | 2h31m, 104.3 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~104 g, 151 min, ~EUR 2.29; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `router-wall-shelf.stl`
- **step**: `router-wall-shelf.step`
- **print**: `router-wall-shelf.3mf`
- **preview**: `preview.png`
