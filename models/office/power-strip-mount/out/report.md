# office/power-strip-mount — PASS (4 warn)

ready to print: no — spec, assembled (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 49.77 cm3, bbox 30x166x53 mm, 2 body, 5128 tris |
| status | OK | draft |
| walls | OK | thinnest ~4.00 mm (p2), median 6.0 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | OK | 30 passed: screw 1, screw 1 head, screw 1 driver, screw 2, screw 2 head, screw 2 driver, ... |
| assembled | WARN | 2 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.8 cm2, overhang 3.0 cm2, contact 14.7 cm2, h 30 mm |
| support | WARN | supports off, brim off; 0.8 cm2 left unsupported: screw-hole and tie-slot roofs, bridges under 3 mm |
| strength | OK | ~2.7 MPa peak vs 45 MPa XY (along layers), safety factor ~16.9 near [-0.0, -36.0, -27.5] [beam at declared root, solid section] |
| slice | OK | 1h13m, 52.3 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~52 g, 73 min, ~EUR 1.15; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `power-strip-mount.stl`
- **step**: `power-strip-mount.step`
- **print**: `power-strip-mount.3mf`
- **preview**: `preview.png`
