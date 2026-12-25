# spoon-rest — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 69.55 cm3, bbox 200x99.9x10 mm, 1 body, 1346 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.40 mm (p2), median 7.62 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 10 passed: channel 0 deg, channel 120 deg, channel 240 deg, rim closed 0 deg, rim closed 120 deg, rim closed 240 deg, ... |
| use | OK | tips at 82.7 deg toward -Y incl. 100 g load (COM margin 49.5 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.0 cm2, contact 155.0 cm2, h 10 mm |
| support | OK | supports off, brim off |
| strength | OK | ~2.2 MPa peak vs 22 MPa Z (across layers), safety factor ~10.0 near [-97.2, 0.7, 0.1] [rough beam estimate, solid section] |
| slice | OK | 1h04m, 49.7 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~50 g, 64 min, ~EUR 1.09; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `spoon-rest.stl`
- **step**: `spoon-rest.step`
- **print**: `spoon-rest.3mf`
- **preview**: `preview.png`
