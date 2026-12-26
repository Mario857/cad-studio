# home/wall-clock — PASS (4 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 214.14 cm3, bbox 250x7.5x250 mm, 1 body, 2170 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 7.5 mm |
| spec | WARN | docstring lacks Assumptions + Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (-90, 0, 0): support 2.0 cm2, overhang 2.0 cm2, contact 485.6 cm2, h 8 mm |
| support | WARN | supports off, brim on; 2.0 cm2 left unsupported: 10 mm bridge over the keyhole channel |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 3h10m, 113.8 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~114 g, 190 min, ~EUR 2.50; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `wall-clock.stl`
- **step**: `wall-clock.step`
- **print**: `wall-clock.3mf`
- **preview**: `preview.png`
