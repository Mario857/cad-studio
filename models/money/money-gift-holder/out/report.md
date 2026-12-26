# money/money-gift-holder — PASS (3 warn)

ready to print: no — spec (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 223.43 cm3, bbox 150x60x32 mm, 1 body, 4622 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.80 mm (p2), median 14.4 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | OK | tips at 44.8 deg toward +Y incl. 15 g load (COM margin 22.8 mm) |
| orient | OK | as modeled: support 0.8 cm2, overhang 2.0 cm2, contact 88.3 cm2, h 32 mm [next: +Y down 17.3; top down 51.6] |
| support | WARN | supports off, brim off; 0.8 cm2 left unsupported: 1.4 mm ledge along the top edge |
| strength | OK | ~0.2 MPa peak vs 18 MPa Z (across layers), safety factor ~77.8 near [-73.6, 27.0, 31.4] [rough beam estimate, solid section] — too high to mean much: declare root= on the load to check the section that carries it |
| slice | OK | 1h48m, 62.8 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~63 g, 108 min, ~EUR 1.38; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `money-gift-holder.stl`
- **step**: `money-gift-holder.step`
- **print**: `money-gift-holder.3mf`
- **preview**: `preview.png`
