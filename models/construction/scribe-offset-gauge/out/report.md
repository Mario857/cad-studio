# scribe-offset-gauge — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 6.91 cm3, bbox 64x24x12 mm, 1 body, 21212 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.12 mm (p2), median 5.0 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 1.1 cm2, overhang 1.2 cm2, contact 10.6 cm2, h 12 mm |
| support | WARN | supports off, brim off; 1.1 cm2 needs support but supports=off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 25m, 7.4 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~7 g, 25 min, ~EUR 0.16; first print risk: MEDIUM |

## Files

- **stl**: `scribe-offset-gauge.stl`
- **step**: `scribe-offset-gauge.step`
- **print**: `scribe-offset-gauge.3mf`
- **preview**: `preview.png`
