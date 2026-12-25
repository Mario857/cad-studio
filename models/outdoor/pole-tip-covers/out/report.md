# pole-tip-covers — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 5.69 cm3, bbox 17x17x39 mm, 1 body, 6712 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.63 mm (p2), median 3.3 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.3 cm2, contact 2.1 cm2, h 39 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 46m, 7.6 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~8 g, 46 min, ~EUR 0.17; first print risk: MEDIUM |

## Files

- **stl**: `pole-tip-covers.stl`
- **step**: `pole-tip-covers.step`
- **print**: `pole-tip-covers.3mf`
- **preview**: `preview.png`
