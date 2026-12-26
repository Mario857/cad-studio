# kitchen/bottle-opener — PASS (3 warn)

ready to print: no — spec (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 58.22 cm3, bbox 40x53.8x100 mm, 1 body, 1824 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.84 mm (p2), median 9.52 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 13 passed: top screw, top screw head, top screw driver, bottom screw, bottom screw head, bottom screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.6 cm2, overhang 1.5 cm2, contact 13.4 cm2, h 40 mm |
| support | WARN | supports off, brim off; 0.6 cm2 left unsupported: roofs of the 5 mm screw holes, bridges under 3 mm |
| strength | OK | ~8.0 MPa peak vs 45 MPa XY (along layers), safety factor ~5.6 near [-0.0, 47.2, 64.3] [beam at declared root, solid section] |
| slice | OK | 1h12m, 48.5 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~48 g, 72 min, ~EUR 1.07; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `bottle-opener.stl`
- **step**: `bottle-opener.step`
- **print**: `bottle-opener.3mf`
- **preview**: `preview.png`
