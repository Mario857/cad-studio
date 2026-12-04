# interlock-brick-mold-mini — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 25.41 cm3, bbox 100.8x100.2x27.6 mm, 2 body, 9120 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.07 mm (p2), median 2.0 mm |
| spec | WARN | 1 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 12.1 cm2, contact 63.5 cm2, h 28 mm |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 51m, 29.0 g (0.20mm Standard @BBL H2C + Bambu PETG HF @BBL H2C) |
| cost | OK | cost: ~29 g, 51 min, ~EUR 0.64; first print risk: MEDIUM |
| sweep | OK | 6 variants of SOCKET_CLEAR, LID_CLEAR, PART_GAP at +-0.1 mm, none worse than nominal (mesh OK: 25.41 cm3, bbox 100.8x100.2x27.6 mm, 2 body, 9120 tris) |

## Files

- **stl**: `interlock-brick-mold-mini.stl`
- **step**: `interlock-brick-mold-mini.step`
- **print**: `interlock-brick-mold-mini.3mf`
- **preview**: `preview.png`
