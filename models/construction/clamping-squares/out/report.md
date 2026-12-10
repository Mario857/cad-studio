# clamping-squares — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 76.74 cm3, bbox 111.5x111.5x12 mm, 2 body, 3184 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.69 mm (p2), median 12.0 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 2 parts print separately, closest pair 5.00 mm |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 1.5 cm2, contact 59.5 cm2, h 12 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 53m, 37.8 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~38 g, 53 min, ~EUR 0.83; first print risk: MEDIUM |

## Files

- **stl**: `clamping-squares.stl`
- **step**: `clamping-squares.step`
- **print**: `clamping-squares.3mf`
- **preview**: `preview.png`
