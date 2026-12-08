# whiteboard-marker-tray — PASS (2 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 84.72 cm3, bbox 180x70x45 mm, 1 body, 2912 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.97 mm (p2), median 3.0 mm |
| spec | WARN | 2 UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 0.1 cm2, overhang 1.5 cm2, contact 111.2 cm2, h 45 mm [next: -X down 288.2; +X down 288.2] |
| support | OK | supports off, brim off |
| strength | SKIP | no META force/loads declared |
| slice | OK | 1h35m, 78.8 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | WARN | cost: ~79 g, 95 min, ~EUR 1.58; first print risk: HIGH; print a small prototype coupon of the critical features first |

## Files

- **stl**: `whiteboard-marker-tray.stl`
- **step**: `whiteboard-marker-tray.step`
- **print**: `whiteboard-marker-tray.3mf`
- **preview**: `preview.png`
