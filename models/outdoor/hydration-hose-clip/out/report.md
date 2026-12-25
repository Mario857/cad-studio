# hydration-hose-clip — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 4.7 cm3, bbox 32x18.5x20 mm, 1 body, 1444 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 2.64 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.3 cm2, contact 1.5 cm2, h 20 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 30m, 8.8 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~9 g, 30 min, ~EUR 0.19; first print risk: MEDIUM |

## Files

- **stl**: `hydration-hose-clip.stl`
- **step**: `hydration-hose-clip.step`
- **print**: `hydration-hose-clip.3mf`
- **preview**: `preview.png`
