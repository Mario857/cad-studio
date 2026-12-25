# phone-card-holder — PASS (1 warn)

ready to print: yes (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 7.39 cm3, bbox 89.3x60.8x3.9 mm, 1 body, 4514 tris |
| status | OK | draft |
| walls | WARN | thinnest ~0.68 mm (p2), median 2.93 mm; 79.0% of surface < 1.2 mm near [-13.8, 8.8, 1.0] |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 6 passed: card edge, whole length, card edge, whole length, card edge, closed end, card stack, wall reaches over the card, wall reaches over the card |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 2.2 cm2, contact 53.0 cm2, h 4 mm |
| support | OK | supports off, brim on |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 27m, 8.1 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~8 g, 27 min, ~EUR 0.18; first print risk: MEDIUM |

## Files

- **stl**: `phone-card-holder.stl`
- **step**: `phone-card-holder.step`
- **print**: `phone-card-holder.3mf`
- **preview**: `preview.png`
