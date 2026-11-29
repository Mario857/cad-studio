# usb-sd-card-holder — PASS (1 warn)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 56.53 cm3, bbox 179.4x11.1x34 mm, 1 body, 728 tris, 9 sealed cavity |
| status | OK | draft |
| walls | OK | thinnest ~1.60 mm (p2), median 7.11 mm |
| spec | OK | all dims MEASURED, assumptions+risks stated |
| use | OK | tips at 13.1 deg toward -Y incl. 10 g load (COM margin 5.2 mm) |
| orient | OK | top down: support 5.1 cm2, overhang 5.1 cm2, contact 19.9 cm2, h 34 mm [next: as modeled 45.5; -X down 80.8] |
| support | WARN | supports ON (tree), brim off for 5.1 cm2 — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | OK | ~0.2 MPa peak vs 25 MPa Z (across layers), safety factor ~154.0 near [86.8, -0.0, 0.6] [rough beam estimate, solid section] |
| slice | OK | 57m, 36.8 g (0.20mm Standard @BBL H2C + Bambu PLA Basic @BBL H2C) |
| cost | OK | cost: ~37 g, 57 min, ~EUR 0.74; first print risk: MEDIUM |

## Files

- **stl**: `usb-sd-card-holder.stl`
- **step**: `usb-sd-card-holder.step`
- **print**: `usb-sd-card-holder.3mf`
- **preview**: `preview.png`
