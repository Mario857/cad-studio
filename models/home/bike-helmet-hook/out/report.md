# bike-helmet-hook — PASS

ready to print: yes (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 37.13 cm3, bbox 24x95x84 mm, 1 body, 2596 tris |
| status | OK | draft |
| walls | OK | thinnest ~5.91 mm (p2), median 9.92 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 9 passed: lower screw, lower screw head, lower screw driver, upper screw, upper screw head, upper screw driver, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.2 cm2, overhang 1.1 cm2, contact 10.3 cm2, h 24 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.9 MPa peak vs 45 MPa XY (along layers), safety factor ~50.0 near [0.0, 17.0, 35.0] [beam at declared root, solid section] |
| slice | OK | 33m, 17.2 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~17 g, 33 min, ~EUR 0.38; first print risk: MEDIUM |

## Files

- **stl**: `bike-helmet-hook.stl`
- **step**: `bike-helmet-hook.step`
- **print**: `bike-helmet-hook.3mf`
- **preview**: `preview.png`
