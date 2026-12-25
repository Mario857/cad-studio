# gear-clip — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 4.98 cm3, bbox 32x60x7 mm, 1 body, 1074 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.04 mm (p2), median 7.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.1 cm2, contact 6.0 cm2, h 7 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 35m, 17.3 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~17 g, 35 min, ~EUR 0.38; first print risk: MEDIUM |

## Files

- **stl**: `gear-clip.stl`
- **step**: `gear-clip.step`
- **print**: `gear-clip.3mf`
- **preview**: `preview.png`
