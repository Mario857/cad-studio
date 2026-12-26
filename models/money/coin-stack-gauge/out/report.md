# money/coin-stack-gauge — PASS (4 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 158.43 cm3, bbox 198x66x135 mm, 1 body, 140398 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.62 mm (p2), median 4.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | OK | tips at 30.0 deg toward +Y (COM margin 26.5 mm) |
| orient | OK | fixed rot (0, 0, 0): support 3.3 cm2, overhang 7.2 cm2, contact 128.6 cm2, h 135 mm |
| support | WARN | supports off, brim off; 3.3 cm2 left unsupported: engraved letters, under 1 mm |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 3h32m, 86.2 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~86 g, 212 min, ~EUR 1.90; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `coin-stack-gauge.stl`
- **step**: `coin-stack-gauge.step`
- **print**: `coin-stack-gauge.3mf`
- **preview**: `preview.png`
