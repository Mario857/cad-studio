# tick-remover — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 1.57 cm3, bbox 60x16x3 mm, 1 body, 4040 tris |
| status | OK | draft |
| walls | WARN | thinnest ~0.59 mm (p2), median 3.0 mm; 24.1% of surface < 1.2 mm near [-25.6, 4.0, 0.0] |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| probe | OK | 13 passed: fine 0.5 slot, narrow end, fine 0.5 slot, way in from the edge, fine 0.5 prong, fine 0.5 prong, fine 0.5: room for the tick's body, mouth, fine 0.5: room for the tick's body, narrow end, ... |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.0 cm2, contact 8.5 cm2, h 3 mm |
| support | OK | supports off, brim off |
| strength | SKIP | see `Loads:` in the docstring |
| slice | OK | 9m, 1.6 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~2 g, 9 min, ~EUR 0.04; first print risk: MEDIUM |

## Files

- **stl**: `tick-remover.stl`
- **step**: `tick-remover.step`
- **print**: `tick-remover.3mf`
- **preview**: `preview.png`
