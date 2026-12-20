# component-lead-former — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 11.42 cm3, bbox 87.6x24.8x10 mm, 1 body, 25276 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.96 mm (p2), median 6.4 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.7 cm2, overhang 1.3 cm2, contact 12.0 cm2, h 10 mm |
| support | WARN | supports off, brim off; 0.7 cm2 needs support but supports=off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 19m, 7.6 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | OK | cost: ~8 g, 19 min, ~EUR 0.15; first print risk: MEDIUM |

## Files

- **stl**: `component-lead-former.stl`
- **step**: `component-lead-former.step`
- **print**: `component-lead-former.3mf`
- **preview**: `preview.png`
