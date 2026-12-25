# curtain-rod-hook-snap — PASS (2 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 3.31 cm3, bbox 14x23.1x37.3 mm, 1 body, 2108 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.40 mm (p2), median 4.0 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 0.1 cm2, overhang 0.3 cm2, contact 1.8 cm2, h 14 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 21m, 6.8 g (0.20mm Standard @BBL H2C + Bambu ASA @BBL H2C) |
| cost | OK | cost: ~7 g, 21 min, ~EUR 0.19; first print risk: MEDIUM |

## Files

- **stl**: `curtain-rod-hook-snap.stl`
- **step**: `curtain-rod-hook-snap.step`
- **print**: `curtain-rod-hook-snap.3mf`
- **preview**: `preview.png`
