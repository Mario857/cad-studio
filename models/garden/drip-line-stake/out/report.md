# drip-line-stake — PASS (2 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 14.24 cm3, bbox 66x8x148.7 mm, 2 body, 2556 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.79 mm (p2), median 5.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 1.3 cm2, contact 25.4 cm2, h 8 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 4h31m, 119.0 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~119 g, 271 min, ~EUR 2.62; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `drip-line-stake.stl`
- **step**: `drip-line-stake.step`
- **print**: `drip-line-stake.3mf`
- **preview**: `preview.png`
