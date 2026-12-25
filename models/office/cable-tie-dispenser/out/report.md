# cable-tie-dispenser — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 53.49 cm3, bbox 83x36x84 mm, 1 body, 2294 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.79 mm (p2), median 4.0 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 15 passed: left screw, left screw head, left screw driver, right screw, right screw head, right screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.1 cm2, overhang 0.7 cm2, contact 25.3 cm2, h 84 mm |
| support | OK | supports off, brim off |
| strength | OK | ~3.3 MPa peak vs 22 MPa Z (across layers), safety factor ~6.7 near [-0.0, -2.0, 61.0] [beam at declared root, 2 loads together, solid section] |
| slice | OK | 1h37m, 50.4 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~50 g, 97 min, ~EUR 1.11; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `cable-tie-dispenser.stl`
- **step**: `cable-tie-dispenser.step`
- **print**: `cable-tie-dispenser.3mf`
- **preview**: `preview.png`
