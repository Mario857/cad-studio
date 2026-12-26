# music/kalimba-17 — PASS (6 warn)

ready to print: no — spec, probe, assembled, strength (audit v6)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 224.72 cm3, bbox 287.8x188x30 mm, 3 body, 10956 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.50 mm (p2), median 3.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 3 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| assembled | WARN | 3 parts and no use pose: add assembled() (docs/kits.md), or loose_set=True if they are never joined |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, 0, 0): support 0.6 cm2, overhang 2.6 cm2, contact 498.6 cm2, h 30 mm |
| support | WARN | supports off, brim off; 0.6 cm2 left unsupported: 8 mm bridges over the nut traps |
| strength | WARN | ~578.3 MPa peak vs 18 MPa Z (across layers), safety factor ~0.0 near [4.8, -83.6, 2.7] [rough beam estimate, solid section] — a guess at where it breaks: declare root= on the load, or justify by hand calculation |
| slice | OK | 6h13m, 181.7 g (Guitar Core ABS+ 0.20mm @BBL H2C + AzureFilm ABS PLUS @BBL H2C 0.4 nozzle) |
| cost | WARN | cost: ~182 g, 373 min, ~EUR 4.00; first print risk: HIGH; offer a test piece of the critical feature first |

## Files

- **stl**: `kalimba-17.stl`
- **step**: `kalimba-17.step`
- **print**: `kalimba-17.3mf`
- **preview**: `preview.png`
