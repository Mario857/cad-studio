# mason-plumb-bob — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 19.1 cm3, bbox 90x40x67.3 mm, 2 body, 7464 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.59 mm (p2), median 1.6 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.2 cm2, overhang 0.3 cm2, contact 22.8 cm2, h 67 mm |
| support | OK | supports off, brim off |
| strength | OK | ~0.8 MPa peak vs 22 MPa Z (across layers), safety factor ~28.5 near [3.1, -0.0, 65.8] [rough beam estimate, solid section] |
| slice | OK | 57m, 20.3 g (0.24mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~20 g, 57 min, ~EUR 0.45; first print risk: MEDIUM |

## Files

- **stl**: `mason-plumb-bob.stl`
- **step**: `mason-plumb-bob.step`
- **print**: `mason-plumb-bob.3mf`
- **preview**: `preview.png`
