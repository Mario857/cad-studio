# leash-bag-carrier — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 10.92 cm3, bbox 54x4x64 mm, 1 body, 4760 tris |
| status | OK | draft |
| walls | OK | thinnest ~4.00 mm (p2), median 5.03 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 2.0 cm2, contact 24.4 cm2, h 4 mm |
| support | OK | supports off, brim off |
| strength | OK | ~6.9 MPa peak vs 45 MPa XY (along layers), safety factor ~6.6 near [20.3, -0.0, 62.2] [rough beam estimate, solid section] |
| slice | OK | 14m, 7.9 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~8 g, 14 min, ~EUR 0.17; first print risk: MEDIUM |

## Files

- **stl**: `leash-bag-carrier.stl`
- **step**: `leash-bag-carrier.step`
- **print**: `leash-bag-carrier.3mf`
- **preview**: `preview.png`
