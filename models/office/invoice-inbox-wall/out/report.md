# invoice-inbox-wall — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 539.81 cm3, bbox 241x87.6x239.8 mm, 1 body, 3530 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.13 mm (p2), median 2.5 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 12 passed: left opening for the head, left screw seat, left slide path, left head room, left lip behind the head, left lip behind the head, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.3 cm2, overhang 0.5 cm2, contact 20.9 cm2, h 240 mm |
| support | OK | supports off, brim on |
| strength | OK | ~0.0 MPa peak vs 38 MPa XY (along layers), safety factor ~2042.4 near [0.0, -5.5, 113.6] [beam at declared root, 3 loads together, solid section] |
| slice | OK | 11h14m, 372.8 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~373 g, 674 min, ~EUR 8.20; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `invoice-inbox-wall.stl`
- **step**: `invoice-inbox-wall.step`
- **print**: `invoice-inbox-wall.3mf`
- **preview**: `preview.png`
