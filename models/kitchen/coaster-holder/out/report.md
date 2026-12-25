# coaster-holder — PASS (1 warn)

ready to print: yes, but it is a big first print: offer a test piece (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 134.72 cm3, bbox 193.9x269x94 mm, 5 body, 7040 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.80 mm (p2), median 4.0 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| fit | OK | 5 parts print separately, closest pair 2.84 mm |
| probe | OK | 10 passed: post joined to foot, post hole 1, post hole 2, post hole 3, post hole 4, collar 1, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.2 cm2, contact 345.8 cm2, h 94 mm |
| support | OK | supports off, brim off |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 2h40m, 103.5 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~104 g, 160 min, ~EUR 2.07; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `coaster-holder.stl`
- **step**: `coaster-holder.step`
- **print**: `coaster-holder.3mf`
- **preview**: `preview.png`
