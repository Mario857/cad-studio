# guyline-tensioner — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 2.7 cm3, bbox 46x20x3.5 mm, 1 body, 17236 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.50 mm (p2), median 4.48 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 12 passed: cord window, tent loop slot, wedge, narrow end, wedge, way in from the edge, 2 mm cord reaches its grip, 3 mm cord reaches its grip, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.1 cm2, contact 7.1 cm2, h 4 mm |
| support | OK | supports off, brim off |
| strength | OK | ~12.1 MPa peak vs 38 MPa XY (along layers), safety factor ~3.1 near [16.0, -6.6, 1.7] [beam at declared root, solid section] |
| slice | OK | 40m, 14.9 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~15 g, 40 min, ~EUR 0.33; first print risk: MEDIUM |

## Files

- **stl**: `guyline-tensioner.stl`
- **step**: `guyline-tensioner.step`
- **print**: `guyline-tensioner.3mf`
- **preview**: `preview.png`
