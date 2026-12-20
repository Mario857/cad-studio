# drill-wire-twister — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 20.98 cm3, bbox 55.7x56x10 mm, 1 body, 6696 tris |
| status | OK | draft |
| walls | OK | thinnest ~4.68 mm (p2), median 12.64 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 0.0 cm2, overhang 0.2 cm2, contact 20.3 cm2, h 10 mm [next: top down 2.3; +Y down 110.3] |
| support | OK | supports off, brim off |
| strength | OK | ~0.1 MPa peak vs 22 MPa Z (across layers), safety factor ~228.1 near [0.0, -0.0, 9.8] [rough beam estimate, solid section] |
| slice | OK | 34m, 18.5 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~18 g, 34 min, ~EUR 0.41; first print risk: MEDIUM |

## Files

- **stl**: `drill-wire-twister.stl`
- **step**: `drill-wire-twister.step`
- **print**: `drill-wire-twister.3mf`
- **preview**: `preview.png`
