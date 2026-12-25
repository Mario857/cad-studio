# tea-bag-squeezer — PASS

ready to print: yes (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 22.54 cm3, bbox 50x140x8 mm, 1 body, 8068 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 3.82 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 7 passed: drain hole -12/12, drain hole 12/12, drain hole -12/-12, drain hole 12/-12, handle joined to paddle, gusset left, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.2 cm2, contact 39.2 cm2, h 8 mm |
| support | OK | supports off, brim off |
| strength | OK | ~3.8 MPa peak vs 45 MPa XY (along layers), safety factor ~11.8 near [0.0, -8.2, 1.5] [beam at declared root, solid section] |
| slice | OK | 31m, 20.6 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~21 g, 31 min, ~EUR 0.45; first print risk: MEDIUM |

## Files

- **stl**: `tea-bag-squeezer.stl`
- **step**: `tea-bag-squeezer.step`
- **print**: `tea-bag-squeezer.3mf`
- **preview**: `preview.png`
