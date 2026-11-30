# pet-fed-indicator — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 24.09 cm3, bbox 112x52x7.5 mm, 3 body, 5388 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.67 mm (p2), median 5.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | no overlaps; gaps 0-1: 0.37, 0-2: 0.37 |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.8 cm2, contact 43.5 cm2, h 8 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 30m, 17.0 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | OK | cost: ~17 g, 30 min, ~EUR 0.34; first print risk: MEDIUM |
| sweep | OK | 4 variants of GAP, END_GAP at +-0.1 mm, none worse than nominal (mesh OK: 24.09 cm3, bbox 112x52x7.5 mm, 3 body, 5388 tris) |

## Files

- **stl**: `pet-fed-indicator.stl`
- **step**: `pet-fed-indicator.step`
- **print**: `pet-fed-indicator.3mf`
- **preview**: `preview.png`
