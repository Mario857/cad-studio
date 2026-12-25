# ornament-hooks — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 0.29 cm3, bbox 27x2x40 mm, 1 body, 2668 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 2.4 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 0.0 cm2, overhang 0.0 cm2, contact 1.0 cm2, h 2 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 27m, 8.2 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~8 g, 27 min, ~EUR 0.18; first print risk: MEDIUM |

## Files

- **stl**: `ornament-hooks.stl`
- **step**: `ornament-hooks.step`
- **print**: `ornament-hooks.3mf`
- **preview**: `preview.png`
