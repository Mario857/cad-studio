# pipe-thread-gauge — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 21.26 cm3, bbox 184.2x79.2x3 mm, 1 body, 27010 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.01 mm (p2), median 3.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.9 cm2, contact 68.5 cm2, h 3 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 40m, 19.6 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~20 g, 40 min, ~EUR 0.43; first print risk: MEDIUM |
| sweep | OK | 6 variants of HOLE_CLEAR, TAB_CLEAR, TITLE_LINE_GAP at +-0.1 mm, none worse than nominal (mesh OK: 21.26 cm3, bbox 184.2x79.2x3 mm, 1 body, 27010 tris) |

## Files

- **stl**: `pipe-thread-gauge.stl`
- **step**: `pipe-thread-gauge.step`
- **print**: `pipe-thread-gauge.3mf`
- **preview**: `preview.png`
