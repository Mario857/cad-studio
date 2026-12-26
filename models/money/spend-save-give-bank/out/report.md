# money/spend-save-give-bank — PASS (4 warn)

ready to print: no — spec, assembled (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 283.56 cm3, bbox 192x124x122 mm, 4 body, 13698 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.31 mm (p2), median 4.57 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 4 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 4 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | OK | tips at 48.9 deg toward +Y incl. 900 g load (COM margin 33.0 mm) |
| orient | OK | as modeled: support 0.6 cm2, overhang 152.3 cm2, contact 112.0 cm2, h 122 mm [next: stable face 11467.1; +Y down 101893.8] |
| support | WARN | supports off, brim on; 0.6 cm2 left unsupported: undersides of raised letters, 0.6 mm |
| strength | OK | ~0.0 MPa peak vs 18 MPa Z (across layers), safety factor ~880.7 near [-0.6, -0.0, 120.1] [rough beam estimate, solid section] — too high to mean much: declare root= on the load to check the section that carries it |
| slice | OK | 6h50m, 205.1 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~205 g, 410 min, ~EUR 4.51; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `spend-save-give-bank.stl`
- **step**: `spend-save-give-bank.step`
- **print**: `spend-save-give-bank.3mf`
- **preview**: `preview.png`
