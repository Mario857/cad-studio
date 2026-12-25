# macbook-travel-stand — PASS (2 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v4)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 258.73 cm3, bbox 262.4x212x60 mm, 10 body, 20348 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.40 mm (p2), median 10.0 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| fit | OK | 10 parts print separately, all > 0.2 mm apart |
| probe | OK | 20 passed: rail 1 pivot, rail 1 lock 1, rail 1 lock 2, rail 1 lock 3, rail 1 spreader, rail 1 lip root, ... |
| assembled | OK | 3 settings; setting 3, 10 parts, 10 probes, tips at 38.9 deg toward -Y incl. 1830 g load (COM margin 84.2 mm) |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 21.1 cm2, overhang 28.2 cm2, contact 139.9 cm2, h 60 mm |
| support | WARN | supports ON (tree), brim on for 21.1 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~0.9 MPa peak vs 45 MPa XY (along layers), safety factor ~47.9 near [-122.2, -53.0, 5.0] [beam at declared root, solid section] |
| slice | OK | 3h17m, 120.4 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~120 g, 197 min, ~EUR 2.65; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `macbook-travel-stand.stl`
- **step**: `macbook-travel-stand.step`
- **print**: `macbook-travel-stand.3mf`
- **preview**: `preview.png`
