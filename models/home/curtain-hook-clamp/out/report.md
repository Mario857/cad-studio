# home/curtain-hook-clamp — PASS (5 warn)

ready to print: no — spec, probe, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 10.52 cm3, bbox 12x50.8x63 mm, 4 body, 6640 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.22 mm (p2), median 4.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 4 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| assembled | WARN | 4 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 90, 0): support 0.7 cm2, overhang 1.1 cm2, contact 9.0 cm2, h 12 mm |
| support | WARN | supports off, brim off; 0.7 cm2 left unsupported: roofs of 2-4 mm screw holes |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 21m, 6.7 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~7 g, 21 min, ~EUR 0.15; first print risk: MEDIUM |

## Files

- **stl**: `curtain-hook-clamp.stl`
- **step**: `curtain-hook-clamp.step`
- **print**: `curtain-hook-clamp.3mf`
- **preview**: `preview.png`
