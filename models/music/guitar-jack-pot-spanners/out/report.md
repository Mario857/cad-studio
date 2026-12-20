# guitar-jack-pot-spanners — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 28.4 cm3, bbox 96.6x26x42.5 mm, 3 body, 22164 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.46 mm (p2), median 5.05 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 3 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.5 cm2, overhang 3.1 cm2, contact 2.4 cm2, h 42 mm |
| support | OK | supports off, brim on |
| strength | SKIP | no META force/loads declared |
| slice | OK | 57m, 20.9 g (0.24mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~21 g, 57 min, ~EUR 0.46; first print risk: MEDIUM |
| sweep | OK | 2 variants of HEX_CLEAR at +-0.1 mm, none worse than nominal (mesh OK: 28.4 cm3, bbox 96.6x26x42.5 mm, 3 body, 22164 tris) |

## Files

- **stl**: `guitar-jack-pot-spanners.stl`
- **step**: `guitar-jack-pot-spanners.step`
- **print**: `guitar-jack-pot-spanners.3mf`
- **preview**: `preview.png`
