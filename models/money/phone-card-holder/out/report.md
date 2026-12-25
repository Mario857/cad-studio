# phone-card-holder — PASS (1 warn)

ready to print: yes (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 7.72 cm3, bbox 92x60.8x3.9 mm, 1 body, 4602 tris |
| status | OK | draft |
| walls | WARN | thinnest ~0.52 mm (p2), median 3.0 mm; 77.7% of surface < 1.2 mm near [-23.5, -9.2, 1.0] |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| probe | OK | 12 passed: card edge, whole length, card edge, whole length, card edge, closed end, card stack, wall reaches over the card, wall reaches over the card, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 3.1 cm2, contact 54.7 cm2, h 4 mm |
| support | OK | supports off, brim on |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 28m, 8.4 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~8 g, 28 min, ~EUR 0.18; first print risk: MEDIUM |

## Files

- **stl**: `phone-card-holder.stl`
- **step**: `phone-card-holder.step`
- **print**: `phone-card-holder.3mf`
- **preview**: `preview.png`
