# kitchen-funnel — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 23.55 cm3, bbox 113x109.9x80 mm, 1 body, 1794 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.65 mm (p2), median 1.44 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | top down: support 0.1 cm2, overhang 0.1 cm2, contact 7.0 cm2, h 80 mm [next: as modeled 17.5; +X down 108.7] |
| support | OK | supports off, brim off |
| strength | OK | ~4.6 MPa peak vs 22 MPa Z (across layers), safety factor ~4.7 near [8.8, 0.0, 0.5] [rough beam estimate, solid section] |
| slice | OK | 1h20m, 28.0 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | WARN | cost: ~28 g, 80 min, ~EUR 0.62; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `kitchen-funnel.stl`
- **step**: `kitchen-funnel.step`
- **print**: `kitchen-funnel.3mf`
- **preview**: `preview.png`
