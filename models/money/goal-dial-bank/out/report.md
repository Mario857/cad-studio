# money/goal-dial-bank — PASS (5 warn)

ready to print: no — spec, probe, assembled (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 147.71 cm3, bbox 165x161.5x140 mm, 3 body, 15492 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.69 mm (p2), median 2.4 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 3 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| assembled | WARN | 3 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | OK | tips at 58.6 deg toward +Y incl. 800 g load (COM margin 41.4 mm) |
| orient | OK | as modeled: support 0.5 cm2, overhang 117.9 cm2, contact 87.2 cm2, h 140 mm [next: stable face 10363.4; stable face 100363.9] |
| support | WARN | supports off, brim off; 0.5 cm2 left unsupported: undersides of raised letters, 0.6 mm |
| strength | OK | ~0.0 MPa peak vs 18 MPa Z (across layers), safety factor ~977.9 near [0.0, -0.0, 137.6] [rough beam estimate, solid section] — too high to mean much: declare root= on the load to check the section that carries it |
| slice | OK | 4h02m, 128.5 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~128 g, 242 min, ~EUR 2.83; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `goal-dial-bank.stl`
- **step**: `goal-dial-bank.step`
- **print**: `goal-dial-bank.3mf`
- **preview**: `preview.png`
