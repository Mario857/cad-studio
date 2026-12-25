# curtain-hook-peg — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 5.83 cm3, bbox 44.4x20x30.1 mm, 1 body, 980 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.60 mm (p2), median 20.0 mm |
| spec | WARN | docstring lacks Assumptions + Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.0 cm2, contact 2.9 cm2, h 20 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 32m, 9.1 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~9 g, 32 min, ~EUR 0.20; first print risk: MEDIUM |

## Files

- **stl**: `curtain-hook-peg.stl`
- **step**: `curtain-hook-peg.step`
- **print**: `curtain-hook-peg.3mf`
- **preview**: `preview.png`
