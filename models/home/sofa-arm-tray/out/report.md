# home/sofa-arm-tray — PASS (4 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 734.48 cm3, bbox 112x180x129 mm, 1 body, 65966 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.20 mm (p2), median 15.38 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 3.9 cm2, overhang 220.5 cm2, contact 11.5 cm2, h 129 mm |
| support | WARN | supports off, brim on; 3.9 cm2 left unsupported: 2.4 mm wide apex of the 45 deg gable |
| strength | WARN | ~15.6 MPa peak vs 18 MPa Z (across layers), safety factor ~1.2 near [-0.0, 87.6, 2.2] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 6h28m, 218.8 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~219 g, 388 min, ~EUR 4.81; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `sofa-arm-tray.stl`
- **step**: `sofa-arm-tray.step`
- **print**: `sofa-arm-tray.3mf`
- **preview**: `preview.png`
