# star-knob-set — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 23.37 cm3, bbox 76x39.6x21 mm, 2 body, 5318 tris |
| status | OK | draft |
| walls | OK | thinnest ~6.00 mm (p2), median 11.75 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.1 cm2, contact 6.4 cm2, h 21 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 42m, 20.7 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~21 g, 42 min, ~EUR 0.46; first print risk: MEDIUM |
| sweep | OK | 4 variants of POCKET_CLEAR, RIB_CLEAR_SEAT, PLATE_GAP at +-0.1 mm, none worse than nominal (mesh OK: 23.37 cm3, bbox 76x39.6x21 mm, 2 body, 5318 tris) |

## Files

- **stl**: `star-knob-set.stl`
- **step**: `star-knob-set.step`
- **print**: `star-knob-set.3mf`
- **preview**: `preview.png`
