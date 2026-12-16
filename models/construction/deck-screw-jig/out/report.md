# deck-screw-jig — PASS

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 24.46 cm3, bbox 80x44x21.4 mm, 1 body, 8318 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.77 mm (p2), median 6.4 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 0.0 cm2, overhang 0.2 cm2, contact 33.4 cm2, h 21 mm |
| support | OK | supports off, brim off |
| strength | OK | ~6.7 MPa peak vs 22 MPa Z (across layers), safety factor ~3.3 near [-37.9, -0.5, 21.1] [rough beam estimate, solid section] |
| slice | OK | 39m, 21.8 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~22 g, 39 min, ~EUR 0.48; first print risk: MEDIUM |

## Files

- **stl**: `deck-screw-jig.stl`
- **step**: `deck-screw-jig.step`
- **print**: `deck-screw-jig.3mf`
- **preview**: `preview.png`
