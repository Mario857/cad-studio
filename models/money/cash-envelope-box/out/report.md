# money/cash-envelope-box — PASS (4 warn)

ready to print: no — spec, assembled (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 220.92 cm3, bbox 176.8x168.5x70.4 mm, 12 body, 21282 tris |
| status | OK | draft |
| walls | OK | thinnest ~0.79 mm (p2), median 2.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 12 parts print separately, all > 0.2 mm apart |
| probe | SKIP | no META probes declared |
| assembled | WARN | 12 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | OK | tips at 68.1 deg toward -Y incl. 150 g load (COM margin 76.6 mm) |
| orient | OK | as modeled: support 1.4 cm2, overhang 3.3 cm2, contact 215.4 cm2, h 70 mm [next: stable face 100291.6; top down 102028.0] |
| support | WARN | supports off, brim on; 1.4 cm2 left unsupported: 0.6 mm deep engraved letters |
| strength | OK | ~0.0 MPa peak vs 18 MPa Z (across layers), safety factor ~17449.6 near [0.0, 0.2, 27.8] [rough beam estimate, solid section] — too high to mean much: declare root= on the load to check the section that carries it |
| slice | OK | 5h32m, 184.4 g (0.20mm Standard @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~184 g, 332 min, ~EUR 4.06; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `cash-envelope-box.stl`
- **step**: `cash-envelope-box.step`
- **print**: `cash-envelope-box.3mf`
- **preview**: `preview.png`
