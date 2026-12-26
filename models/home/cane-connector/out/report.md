# home/cane-connector — PASS (4 warn)

ready to print: no — spec, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 176.32 cm3, bbox 269.6x194x70.7 mm, 6 body, 24896 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.58 mm (p2), median 3.85 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 6 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | SKIP | loose_set: 6 parts declared as used on their own |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 1.4 cm2, overhang 68.9 cm2, contact 58.9 cm2, h 71 mm |
| support | WARN | supports off, brim off; 1.4 cm2 left unsupported: grip ribs and slits, ledges under 1 mm; 12 region(s) start in mid-air with supports off, first at bed (208, -9, 40) |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 12h27m, 296.5 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~296 g, 747 min, ~EUR 6.52; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `cane-connector.stl`
- **step**: `cane-connector.step`
- **print**: `cane-connector.3mf`
- **preview**: `preview.png`
