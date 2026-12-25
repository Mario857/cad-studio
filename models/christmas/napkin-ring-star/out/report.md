# napkin-ring-star — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 9.87 cm3, bbox 51x51x25 mm, 1 body, 2400 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.99 mm (p2), median 3.87 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 1.6 cm2, contact 3.3 cm2, h 25 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 2h19m, 47.1 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~47 g, 139 min, ~EUR 1.04; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `napkin-ring-star.stl`
- **step**: `napkin-ring-star.step`
- **print**: `napkin-ring-star.3mf`
- **preview**: `preview.png`
