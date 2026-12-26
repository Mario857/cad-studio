# piggy-bank — PASS (5 warn)

ready to print: no — spec, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 141.47 cm3, bbox 144x156x94.1 mm, 2 body, 9154 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.50 mm (p2), median 6.34 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 2 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | OK | tips at 63.5 deg toward -Y incl. 600 g load (COM margin 42.3 mm) |
| orient | OK | as modeled: support 3.0 cm2, overhang 12.8 cm2, contact 68.3 cm2, h 94 mm [next: stable face 10386.0; stable face 10392.0] |
| support | WARN | supports ON (tree), brim off for 3.0 cm2, from the bed only — redesign (chamfers <=45 deg, teardrops) to avoid |
| strength | WARN | ~12.6 MPa peak vs 18 MPa Z (across layers), safety factor ~1.4 near [29.7, 0.0, 87.2] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 3h42m, 98.9 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~99 g, 222 min, ~EUR 2.18; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `piggy-bank.stl`
- **step**: `piggy-bank.step`
- **print**: `piggy-bank.3mf`
- **preview**: `preview.png`
