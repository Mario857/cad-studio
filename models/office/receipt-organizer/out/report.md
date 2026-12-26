# office/receipt-organizer — PASS (3 warn)

ready to print: no — spec (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 715.43 cm3, bbox 175x188.1x111 mm, 1 body, 16148 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.62 mm (p2), median 22.75 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | OK | tips at 57.4 deg toward -Y incl. 400 g load (COM margin 67.4 mm) |
| orient | OK | as modeled: support 0.7 cm2, overhang 2.2 cm2, contact 326.8 cm2, h 111 mm [next: +X down 1053.5; -X down 12314.3] |
| support | WARN | supports off, brim on; 0.7 cm2 left unsupported: undersides of raised letters, 0.6 mm |
| strength | OK | ~8.2 MPa peak vs 38 MPa XY (along layers), safety factor ~4.6 near [-89.7, 179.1, 3.8] [rough beam estimate, solid section] |
| slice | OK | 12h19m, 426.3 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~426 g, 739 min, ~EUR 9.38; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `receipt-organizer.stl`
- **step**: `receipt-organizer.step`
- **print**: `receipt-organizer.3mf`
- **preview**: `preview.png`
