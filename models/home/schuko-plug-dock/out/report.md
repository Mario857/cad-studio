# schuko-plug-dock — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 33.58 cm3, bbox 40x33.9x46.5 mm, 1 body, 4082 tris |
| status | OK | draft |
| walls | OK | thinnest ~6.17 mm (p2), median 11.32 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | -Y down: support 0.1 cm2, overhang 0.3 cm2, contact 17.6 cm2, h 34 mm [next: top down 11.6; +X down 15.7] |
| support | OK | supports off, brim off |
| strength | WARN | ~7.9 MPa peak vs 22 MPa Z (across layers), safety factor ~2.8 near [0.0, 0.6, 0.9] [rough beam estimate, solid section] — below target 3 |
| slice | OK | 46m, 26.1 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~26 g, 46 min, ~EUR 0.57; first print risk: MEDIUM |

## Files

- **stl**: `schuko-plug-dock.stl`
- **step**: `schuko-plug-dock.step`
- **print**: `schuko-plug-dock.3mf`
- **preview**: `preview.png`
