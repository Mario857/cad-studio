# garden-hose-wall-hanger — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 123.48 cm3, bbox 50x92x140 mm, 1 body, 2660 tris |
| status | OK | draft |
| walls | OK | thinnest ~6.70 mm (p2), median 12.48 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 9 passed: lower screw, lower screw head, lower screw driver, upper screw, upper screw head, upper screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.3 cm2, overhang 2.2 cm2, contact 13.4 cm2, h 50 mm |
| support | OK | supports off, brim off |
| strength | OK | ~1.4 MPa peak vs 45 MPa XY (along layers), safety factor ~31.5 near [0.0, 24.0, 66.1] [beam at declared root, solid section] |
| slice | OK | 1h52m, 94.9 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~95 g, 112 min, ~EUR 2.09; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `garden-hose-wall-hanger.stl`
- **step**: `garden-hose-wall-hanger.step`
- **print**: `garden-hose-wall-hanger.3mf`
- **preview**: `preview.png`
