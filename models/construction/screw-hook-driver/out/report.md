# screw-hook-driver — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 25.98 cm3, bbox 52.6x27x24 mm, 1 body, 936 tris |
| status | OK | draft |
| walls | OK | thinnest ~5.07 mm (p2), median 12.0 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.9 cm2, overhang 6.5 cm2, contact 6.1 cm2, h 24 mm |
| support | WARN | supports off, brim off; 0.9 cm2 needs support but supports=off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 35m, 21.4 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~21 g, 35 min, ~EUR 0.47; first print risk: MEDIUM |

## Files

- **stl**: `screw-hook-driver.stl`
- **step**: `screw-hook-driver.step`
- **print**: `screw-hook-driver.3mf`
- **preview**: `preview.png`
