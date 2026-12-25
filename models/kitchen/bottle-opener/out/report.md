# bottle-opener — PASS (3 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 57.43 cm3, bbox 40x53.1x100 mm, 1 body, 1808 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.84 mm (p2), median 9.52 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 11 passed: top screw, top screw head, top screw driver, bottom screw, bottom screw head, bottom screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.6 cm2, overhang 1.6 cm2, contact 13.2 cm2, h 40 mm |
| support | WARN | supports off, brim off; 0.6 cm2 needs support but supports=off |
| strength | OK | ~1.6 MPa peak vs 45 MPa XY (along layers), safety factor ~28.4 near [0.0, 46.1, 55.7] [beam at declared root, solid section] |
| slice | OK | 1h07m, 46.3 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~46 g, 67 min, ~EUR 1.02; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `bottle-opener.stl`
- **step**: `bottle-opener.step`
- **print**: `bottle-opener.3mf`
- **preview**: `preview.png`
