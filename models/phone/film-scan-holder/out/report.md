# phone/film-scan-holder — PASS (2 warn)

ready to print: no — assembled (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 24.63 cm3, bbox 88x116x20 mm, 2 body, 2112 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.00 mm (p2), median 3.12 mm |
| spec | OK | no UNVERIFIED dims, assumptions+risks stated |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 2 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 3.2 cm2, overhang 4.9 cm2, contact 56.2 cm2, h 20 mm |
| support | WARN | supports off, brim off; 3.2 cm2 left unsupported: 2.1 mm wide rib grooves |
| strength | SKIP | unloaded: see `Loads:` in the docstring |
| slice | OK | 38m, 28.1 g (0.20mm Standard @BBL H2C + Bambu PLA Matte @BBL H2C) |
| cost | OK | cost: ~28 g, 38 min, ~EUR 0.62; first print risk: MEDIUM |

## Files

- **stl**: `film-scan-holder.stl`
- **step**: `film-scan-holder.step`
- **print**: `film-scan-holder.3mf`
- **preview**: `preview.png`
