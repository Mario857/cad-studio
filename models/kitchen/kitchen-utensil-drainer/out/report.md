# kitchen-utensil-drainer — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 165.87 cm3, bbox 180x105x105 mm, 1 body, 1396 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 3.32 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 17 passed: slot 1, slot 2, slot 3, slot 4, slot 5, slot 6, ... |
| use | OK | tips at 14.6 deg toward +Y incl. 480 g load (COM margin 41.2 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 1.5 cm2, contact 186.6 cm2, h 105 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.6 MPa peak vs 22 MPa Z (across layers), safety factor ~35.6 near [-0.0, -32.2, 12.0] [beam at declared root, 6 loads together, solid section] |
| slice | OK | 3h39m, 125.1 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~125 g, 219 min, ~EUR 2.75; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `kitchen-utensil-drainer.stl`
- **step**: `kitchen-utensil-drainer.step`
- **print**: `kitchen-utensil-drainer.3mf`
- **preview**: `preview.png`
