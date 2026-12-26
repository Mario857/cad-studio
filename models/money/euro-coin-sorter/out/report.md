# money/euro-coin-sorter — PASS (5 warn)

ready to print: no — spec, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 102.98 cm3, bbox 150x304x24 mm, 2 body, 26830 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 2.86 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 2 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | OK | tips at 83.2 deg toward +X (COM margin 72.2 mm) |
| orient | OK | fixed rot (0, 0, 0): support 0.6 cm2, overhang 0.8 cm2, contact 151.8 cm2, h 24 mm |
| support | WARN | supports off, brim on; 0.6 cm2 left unsupported: engraved letters, 1-2 mm |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 2h50m, 77.5 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~78 g, 170 min, ~EUR 1.71; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `euro-coin-sorter.stl`
- **step**: `euro-coin-sorter.step`
- **print**: `euro-coin-sorter.3mf`
- **preview**: `preview.png`
