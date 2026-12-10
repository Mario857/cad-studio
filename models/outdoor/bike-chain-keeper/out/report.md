# bike-chain-keeper — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 30.5 cm3, bbox 123.8x46x24.8 mm, 4 body, 7768 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 8.25 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 4 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 1.9 cm2, contact 24.2 cm2, h 25 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 36m, 16.3 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~16 g, 36 min, ~EUR 0.36; first print risk: MEDIUM |
| sweep | OK | 10 variants of BORE_CLEAR, SPINDLE_CLEAR, BOSS_CLEAR, END_GAP, GAP at +-0.1 mm, none worse than nominal (mesh OK: 30.5 cm3, bbox 123.8x46x24.8 mm, 4 body, 7768 tris) |

## Files

- **stl**: `bike-chain-keeper.stl`
- **step**: `bike-chain-keeper.step`
- **print**: `bike-chain-keeper.3mf`
- **preview**: `preview.png`
