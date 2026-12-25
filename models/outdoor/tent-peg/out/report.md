# tent-peg — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 19.77 cm3, bbox 18.9x21.9x180 mm, 1 body, 560 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.41 mm (p2), median 9.1 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.1 cm2, overhang 0.1 cm2, contact 11.2 cm2, h 22 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 3h38m, 118.0 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~118 g, 218 min, ~EUR 2.60; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `tent-peg.stl`
- **step**: `tent-peg.step`
- **print**: `tent-peg.3mf`
- **preview**: `preview.png`
