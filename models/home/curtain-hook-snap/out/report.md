# curtain-hook-snap — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 4.51 cm3, bbox 32.2x12x31 mm, 1 body, 952 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.50 mm (p2), median 4.25 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 7 passed: frame screw, frame screw head, frame screw driver, rod in the cradle, way in for the rod from above (finger flexes for the last 1 mm), arm to plate, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.1 cm2, contact 3.8 cm2, h 12 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.3 MPa peak vs 38 MPa XY (along layers), safety factor ~118.4 near [4.2, 0.0, 8.9] [beam at declared root, solid section] |
| slice | OK | 14m, 2.6 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~3 g, 14 min, ~EUR 0.06; first print risk: MEDIUM |

## Files

- **stl**: `curtain-hook-snap.stl`
- **step**: `curtain-hook-snap.step`
- **print**: `curtain-hook-snap.3mf`
- **preview**: `preview.png`
