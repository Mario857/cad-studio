# outdoor/emergency-info-tag — PASS (4 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 9.19 cm3, bbox 70x40x4.2 mm, 1 body, 16446 tris |
| status | OK | draft |
| walls | WARN | thinnest ~0.83 mm (p2), median 3.2 mm; 3.2% of surface < 1.2 mm near [8.6, -6.8, 3.8] |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (90, 0, 0): support 1.1 cm2, overhang 1.4 cm2, contact 2.0 cm2, h 40 mm |
| support | WARN | supports off, brim on; 1.1 cm2 left unsupported: undersides of raised letters, 0.6 mm; wobbly on bed (tips at 4 deg) |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 46m, 6.7 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~7 g, 46 min, ~EUR 0.15; first print risk: MEDIUM |

## Files

- **stl**: `emergency-info-tag.stl`
- **step**: `emergency-info-tag.step`
- **print**: `emergency-info-tag.3mf`
- **preview**: `preview.png`
