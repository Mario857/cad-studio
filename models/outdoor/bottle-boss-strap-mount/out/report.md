# bottle-boss-strap-mount — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 21.27 cm3, bbox 90x37x7.5 mm, 1 body, 1468 tris |
| status | OK | draft |
| walls | OK | thinnest ~5.14 mm (p2), median 10.23 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (180, 0, 0): support 2.5 cm2, overhang 2.6 cm2, contact 25.4 cm2, h 8 mm |
| support | WARN | supports off, brim off; 2.5 cm2 needs support but supports=off |
| strength | OK | ~0.0 MPa peak vs 22 MPa Z (across layers), safety factor ~712.0 near [0.0, 0.0, -0.2] [rough beam estimate, solid section] |
| slice | OK | 20m, 17.1 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~17 g, 20 min, ~EUR 0.38; first print risk: MEDIUM |

## Files

- **stl**: `bottle-boss-strap-mount.stl`
- **step**: `bottle-boss-strap-mount.step`
- **print**: `bottle-boss-strap-mount.3mf`
- **preview**: `preview.png`
