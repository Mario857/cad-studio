# frame-shim-set — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 28.89 cm3, bbox 106x146x5 mm, 8 body, 7324 tris |
| status | OK | draft |
| walls | WARN | thinnest ~1.00 mm (p2), median 5.0 mm; 20.7% of surface < 1.2 mm near [-27.8, -44.8, 1.0] |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 8 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 2.6 cm2, contact 99.5 cm2, h 5 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 41m, 24.4 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~24 g, 41 min, ~EUR 0.54; first print risk: MEDIUM |

## Files

- **stl**: `frame-shim-set.stl`
- **step**: `frame-shim-set.step`
- **print**: `frame-shim-set.3mf`
- **preview**: `preview.png`
