# ip15pm-tripod-clamp — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 66.72 cm3, bbox 91.3x54.5x140 mm, 2 body, 2446 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 18.0 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | OK | 8 passed: 1/4" tripod screw, 1/4" nut centred over the screw, 1/4" nut way in from the back, M5 nut pocket, open to the bore, M5 lock screw, wall the M5 nut pulls against, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 2.4 cm2, contact 17.7 cm2, h 140 mm |
| support | OK | supports off, brim on |
| strength | OK | ~2.2 MPa peak vs 18 MPa Z (across layers), safety factor ~8.1 near [0.0, 8.5, 24.0] [beam at declared root, solid section] |
| slice | OK | 3h00m, 47.4 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~47 g, 180 min, ~EUR 1.04; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `ip15pm-tripod-clamp.stl`
- **step**: `ip15pm-tripod-clamp.step`
- **print**: `ip15pm-tripod-clamp.3mf`
- **preview**: `preview.png`
