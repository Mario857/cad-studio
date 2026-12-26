# outdoor/bottle-boss-strap-mount — PASS (1 warn)

ready to print: yes (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 14.8 cm3, bbox 90x37x7.5 mm, 1 body, 3106 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.10 mm (p2), median 7.89 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 18 passed: M5 bolt, round hole, bolt head and key, round hole, plate under the head, round hole, plate under the head, round hole, M5 bolt, long hole, bolt head and key, long hole, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 2.1 cm2, overhang 2.2 cm2, contact 22.7 cm2, h 8 mm |
| support | WARN | supports off, brim off; 2.1 cm2 left unsupported: stepped-bridge counterbores: 3.5 mm wide strips, both ends anchored |
| strength | OK | ~8.4 MPa peak vs 45 MPa XY (along layers), safety factor ~5.4 near [13.0, -0.0, 5.8] [beam at declared root, 2 loads together, solid section] |
| slice | OK | 23m, 14.1 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~14 g, 23 min, ~EUR 0.31; first print risk: MEDIUM |

## Files

- **stl**: `bottle-boss-strap-mount.stl`
- **step**: `bottle-boss-strap-mount.step`
- **print**: `bottle-boss-strap-mount.3mf`
- **preview**: `preview.png`
