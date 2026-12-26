# home/curtain-hook-latch — PASS (3 warn)

ready to print: no — spec, assembled (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 11.14 cm3, bbox 34.5x35.2x20 mm, 2 body, 3232 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.12 mm (p2), median 4.25 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 2 parts print separately, closest pair 0.21 mm |
| probe | OK | 8 passed: frame screw, frame screw head, frame screw driver, rod in the cradle, way in for the rod, latch open, arm to plate, ... |
| assembled | WARN | 2 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.8 cm2, overhang 0.9 cm2, contact 5.7 cm2, h 20 mm |
| support | WARN | supports off, brim off; 0.8 cm2 left unsupported: 8 mm bridge over the print-in-place latch; supports there would lock the hinge |
| strength | OK | ~0.2 MPa peak vs 38 MPa XY (along layers), safety factor ~168.2 near [4.2, 2.9, 10.0] [beam at declared root, solid section] |
| slice | OK | 34m, 11.9 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~12 g, 34 min, ~EUR 0.26; first print risk: MEDIUM |

## Files

- **stl**: `curtain-hook-latch.stl`
- **step**: `curtain-hook-latch.step`
- **print**: `curtain-hook-latch.3mf`
- **preview**: `preview.png`
