# guitar-wall-hanger — PASS (3 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 196.74 cm3, bbox 80.1x91.5x130 mm, 1 body, 22082 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 17.17 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 11 passed: upper left screw, upper left screw head, upper left screw driver, upper right screw, upper right screw head, upper right screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 11.3 cm2, overhang 13.8 cm2, contact 27.2 cm2, h 80 mm |
| support | WARN | supports ON (tree), brim off for 11.3 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~0.4 MPa peak vs 38 MPa XY (along layers), safety factor ~93.0 near [-0.0, 31.0, 75.2] [beam at declared root, solid section] |
| slice | OK | 4h07m, 108.6 g (Guitar Core ABS+ 0.20mm @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~109 g, 247 min, ~EUR 2.39; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `guitar-wall-hanger.stl`
- **step**: `guitar-wall-hanger.step`
- **print**: `guitar-wall-hanger.3mf`
- **preview**: `preview.png`
