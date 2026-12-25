# kitchen-funnel — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 25.72 cm3, bbox 130x110x80 mm, 1 body, 3690 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.89 mm (p2), median 1.78 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 8 passed: hanging hole, tab joined to rim, bore, cone empty inside, rib +X, rib +Y, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 0.0 cm2, overhang 0.0 cm2, contact 11.6 cm2, h 80 mm |
| support | OK | supports off, brim off |
| strength | OK | ~2.6 MPa peak vs 45 MPa XY (along layers), safety factor ~17.1 near [56.0, 0.0, 78.0] [beam at declared root, solid section] |
| slice | OK | 1h23m, 30.6 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~31 g, 83 min, ~EUR 0.67; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `kitchen-funnel.stl`
- **step**: `kitchen-funnel.step`
- **print**: `kitchen-funnel.3mf`
- **preview**: `preview.png`
