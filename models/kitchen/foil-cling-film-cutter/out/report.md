# foil-cling-film-cutter — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 184.57 cm3, bbox 310x68.4x80 mm, 1 body, 2712 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.60 mm (p2), median 4.37 mm |
| spec | WARN | 3 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 12 passed: left screw, left screw head, left screw driver, right screw, right screw head, right screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 90): support 0.1 cm2, overhang 1.0 cm2, contact 209.0 cm2, h 80 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.3 MPa peak vs 45 MPa XY (along layers), safety factor ~153.8 near [0.0, 12.0, 9.9] [beam at declared root, solid section] |
| slice | OK | 3h28m, 140.9 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~141 g, 208 min, ~EUR 3.10; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `foil-cling-film-cutter.stl`
- **step**: `foil-cling-film-cutter.step`
- **print**: `foil-cling-film-cutter.3mf`
- **preview**: `preview.png`
