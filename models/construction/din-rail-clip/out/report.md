# din-rail-clip — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 5.68 cm3, bbox 16x14.9x44.3 mm, 1 body, 1358 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.70 mm (p2), median 6.6 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 0.0 cm2, overhang 0.0 cm2, contact 3.8 cm2, h 16 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 20m, 4.7 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~5 g, 20 min, ~EUR 0.10; first print risk: MEDIUM |
| sweep | OK | 8 variants of SLOT_CLEAR, BOT_CLEAR, ARM_GAP, NUT_CLEAR at +-0.1 mm, none worse than nominal (mesh OK: 5.68 cm3, bbox 16x14.9x44.3 mm, 1 body, 1358 tris) |

## Files

- **stl**: `din-rail-clip.stl`
- **step**: `din-rail-clip.step`
- **print**: `din-rail-clip.3mf`
- **preview**: `preview.png`
