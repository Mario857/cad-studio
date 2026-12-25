# trolley-token — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 0.95 cm3, bbox 33.2x23.2x2.3 mm, 1 body, 2456 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.94 mm (p2), median 2.3 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.0 cm2, contact 4.6 cm2, h 2 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 18m, 4.0 g (0.12mm High Quality @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~4 g, 18 min, ~EUR 0.09; first print risk: MEDIUM |

## Files

- **stl**: `trolley-token.stl`
- **step**: `trolley-token.step`
- **print**: `trolley-token.3mf`
- **preview**: `preview.png`
