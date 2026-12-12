# cabinet-handle-jig — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 33.0 cm3, bbox 216x86.1x6.5 mm, 2 body, 56138 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.20 mm (p2), median 4.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 0.0 cm2, overhang 1.4 cm2, contact 73.7 cm2, h 7 mm [next: +X down 151.6; -X down 151.9] |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 58m, 26.3 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~26 g, 58 min, ~EUR 0.58; first print risk: MEDIUM |
| sweep | OK | 6 variants of PILOT_CLEAR, SLOT_CLEAR, SLOT_END_CLEAR at +-0.1 mm, none worse than nominal (mesh OK: 33.0 cm3, bbox 216x86.1x6.5 mm, 2 body, 56138 tris) |

## Files

- **stl**: `cabinet-handle-jig.stl`
- **step**: `cabinet-handle-jig.step`
- **print**: `cabinet-handle-jig.3mf`
- **preview**: `preview.png`
