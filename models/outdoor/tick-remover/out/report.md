# tick-remover — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 2.28 cm3, bbox 60x16x3 mm, 1 body, 3978 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.77 mm (p2), median 3.0 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 9 passed: fine 0.5 slot, narrow end, fine 0.5 slot, way in from the edge, fine 0.5 prong, fine 0.5 prong, wide 1.2 slot, narrow end, wide 1.2 slot, way in from the edge, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.3 cm2, contact 8.2 cm2, h 3 mm |
| support | OK | supports off, brim off |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 12m, 2.2 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~2 g, 12 min, ~EUR 0.05; first print risk: MEDIUM |

## Files

- **stl**: `tick-remover.stl`
- **step**: `tick-remover.step`
- **print**: `tick-remover.3mf`
- **preview**: `preview.png`
