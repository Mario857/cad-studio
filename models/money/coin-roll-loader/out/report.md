# money/coin-roll-loader — PASS (5 warn)

ready to print: no — spec, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 335.51 cm3, bbox 204x204x105.2 mm, 9 body, 33682 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 5.27 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 9 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 9 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | OK | tips at 65.0 deg toward -Y (COM margin 89.5 mm) |
| orient | OK | fixed rot (0, 0, 0): support 1.2 cm2, overhang 3.6 cm2, contact 70.2 cm2, h 105 mm |
| support | WARN | supports off, brim off; 1.2 cm2 left unsupported: engraved letters, bridges up to 1.7 mm |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 5h49m, 163.0 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~163 g, 349 min, ~EUR 3.59; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `coin-roll-loader.stl`
- **step**: `coin-roll-loader.step`
- **print**: `coin-roll-loader.3mf`
- **preview**: `preview.png`
