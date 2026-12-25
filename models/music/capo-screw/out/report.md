# capo-screw — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 51.93 cm3, bbox 96.8x16x94.5 mm, 3 body, 46318 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.48 mm (p2), median 14.0 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 3 parts print separately, closest pair 8.47 mm |
| probe | OK | 10 passed: M5 bolt through the arm, M5 nut pocket (across flats), open to the inside of the C, nut corner, nut corner, flat that stops the nut turning, flat that stops the nut turning, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.3 cm2, overhang 2.1 cm2, contact 31.6 cm2, h 16 mm |
| support | OK | supports off, brim off |
| strength | OK | ~11.8 MPa peak vs 38 MPa XY (along layers), safety factor ~3.2 near [-7.5, 0.0, 26.8] [beam at declared root, solid section] |
| slice | OK | 1h08m, 34.5 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~34 g, 68 min, ~EUR 0.76; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `capo-screw.stl`
- **step**: `capo-screw.step`
- **print**: `capo-screw.3mf`
- **preview**: `preview.png`
