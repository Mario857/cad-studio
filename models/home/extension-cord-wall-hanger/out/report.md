# extension-cord-wall-hanger — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 107.5 cm3, bbox 90x55x120 mm, 1 body, 1972 tris |
| status | OK | draft |
| walls | OK | thinnest ~4.49 mm (p2), median 6.38 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 12 passed: left screw, left screw head, left screw driver, right screw, right screw head, right screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.8 cm2, contact 105.7 cm2, h 55 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.4 MPa peak vs 22 MPa Z (across layers), safety factor ~61.4 near [0.0, 6.0, 27.2] [beam at declared root, solid section] |
| slice | OK | 1h25m, 50.8 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~51 g, 85 min, ~EUR 1.12; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `extension-cord-wall-hanger.stl`
- **step**: `extension-cord-wall-hanger.step`
- **print**: `extension-cord-wall-hanger.3mf`
- **preview**: `preview.png`
