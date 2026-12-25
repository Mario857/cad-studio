# dish-drying-rack — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 217.07 cm3, bbox 220x216x62.4 mm, 1 body, 2560 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.40 mm (p2), median 11.99 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 22 passed: peg left on the floor, peg right on the floor, fin 1 left, fin 1 right, fin 2 left, fin 2 right, ... |
| use | OK | tips at 14.8 deg toward -Y incl. 1500 g load (COM margin 32.1 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 2.3 cm2, contact 471.2 cm2, h 62 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.6 MPa peak vs 22 MPa Z (across layers), safety factor ~39.4 near [55.0, -80.2, 3.4] [beam at declared root, solid section] |
| slice | OK | 4h08m, 177.6 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~178 g, 248 min, ~EUR 3.91; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `dish-drying-rack.stl`
- **step**: `dish-drying-rack.step`
- **print**: `dish-drying-rack.3mf`
- **preview**: `preview.png`
