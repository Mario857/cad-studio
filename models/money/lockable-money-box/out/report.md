# money/lockable-money-box — PASS (6 warn)

ready to print: no — spec, probe, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 379.71 cm3, bbox 295x308x65 mm, 4 body, 7680 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.60 mm (p2), median 3.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 4 parts print separately, closest pair 1.00 mm |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| assembled | WARN | 4 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | OK | tips at 77.6 deg toward +X incl. 1000 g load (COM margin 83.2 mm) |
| orient | OK | as modeled: support 3.3 cm2, overhang 9.0 cm2, contact 670.2 cm2, h 65 mm [next: -Y down 101778.4; +X down 102223.3] |
| support | WARN | supports off, brim on; 3.3 cm2 left unsupported: 9 mm bridges of the lock ears between their ribs |
| strength | WARN | ~23.9 MPa peak vs 38 MPa XY (along layers), safety factor ~1.6 near [-79.1, 73.6, 60.9] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 9h24m, 363.6 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~364 g, 564 min, ~EUR 8.00; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `lockable-money-box.stl`
- **step**: `lockable-money-box.step`
- **print**: `lockable-money-box.3mf`
- **preview**: `preview.png`
