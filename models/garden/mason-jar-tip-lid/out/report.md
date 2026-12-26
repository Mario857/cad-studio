# garden/mason-jar-tip-lid — PASS (4 warn)

ready to print: no — spec, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 20.87 cm3, bbox 159.6x77x14 mm, 2 body, 6406 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.56 mm (p2), median 2.6 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 2 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | as modeled: support 1.3 cm2, overhang 5.9 cm2, contact 48.9 cm2, h 14 mm [next: stable face 10555.7; +X down 110160.6] |
| support | WARN | supports off, brim off; 1.3 cm2 left unsupported: thread-start ledges under 1 mm wide |
| strength | WARN | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 43m, 16.9 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | OK | cost: ~17 g, 43 min, ~EUR 0.37; first print risk: MEDIUM |

## Files

- **stl**: `mason-jar-tip-lid.stl`
- **step**: `mason-jar-tip-lid.step`
- **print**: `mason-jar-tip-lid.3mf`
- **preview**: `preview.png`
