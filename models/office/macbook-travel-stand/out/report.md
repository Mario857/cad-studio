# macbook-travel-stand — PASS (2 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v3)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 244.28 cm3, bbox 244.2x182x60 mm, 8 body, 16700 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.40 mm (p2), median 10.0 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| fit | OK | 8 parts print separately, all > 0.2 mm apart |
| probe | OK | 16 passed: rail 1 pivot, rail 1 lock 1, rail 1 lock 2, rail 1 lock 3, rail 1 lip root, rail 1 laptop seat, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 3.1 cm2, overhang 6.7 cm2, contact 143.9 cm2, h 60 mm |
| support | WARN | supports ON (tree), brim on for 3.1 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~0.9 MPa peak vs 45 MPa XY (along layers), safety factor ~47.9 near [-113.1, 36.0, 5.0] [beam at declared root, solid section] |
| slice | OK | 2h46m, 106.2 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~106 g, 166 min, ~EUR 2.34; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `macbook-travel-stand.stl`
- **step**: `macbook-travel-stand.step`
- **print**: `macbook-travel-stand.3mf`
- **preview**: `preview.png`
