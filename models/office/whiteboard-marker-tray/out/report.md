# whiteboard-marker-tray — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 110.52 cm3, bbox 180x70x45 mm, 1 body, 2000 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 4.05 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 14 passed: left wall screw, left wall screw head, left wall screw driver, right wall screw, right wall screw head, right wall screw driver, ... |
| use | OK | tips at 55.2 deg toward +Y incl. 250 g load (COM margin 33.2 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.1 cm2, overhang 1.5 cm2, contact 123.9 cm2, h 45 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.0 MPa peak vs 45 MPa XY (along layers), safety factor ~2620.0 near [-10.2, 30.5, 10.8] [beam at declared root, 2 loads together, solid section] |
| slice | OK | 2h02m, 96.6 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~97 g, 122 min, ~EUR 2.13; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `whiteboard-marker-tray.stl`
- **step**: `whiteboard-marker-tray.step`
- **print**: `whiteboard-marker-tray.3mf`
- **preview**: `preview.png`
