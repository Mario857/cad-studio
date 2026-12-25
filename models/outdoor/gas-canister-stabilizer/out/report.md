# gas-canister-stabilizer — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 6.72 cm3, bbox 86x32.2x14 mm, 1 body, 1398 tris |
| status | OK | draft |
| walls | OK | thinnest ~3.00 mm (p2), median 5.15 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.0 cm2, overhang 0.2 cm2, contact 13.1 cm2, h 14 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 38m, 13.3 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~13 g, 38 min, ~EUR 0.29; first print risk: MEDIUM |

## Files

- **stl**: `gas-canister-stabilizer.stl`
- **step**: `gas-canister-stabilizer.step`
- **print**: `gas-canister-stabilizer.3mf`
- **preview**: `preview.png`
