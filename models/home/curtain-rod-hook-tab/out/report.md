# curtain-rod-hook-tab — PASS (2 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 4.11 cm3, bbox 14x24.5x38.7 mm, 1 body, 1938 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.40 mm (p2), median 4.43 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 0.0 cm2, overhang 0.3 cm2, contact 2.5 cm2, h 14 mm |
| support | OK | supports off, brim on |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 23m, 7.5 g (0.20mm Standard @BBL H2C + Bambu ASA @BBL H2C) |
| cost | OK | cost: ~8 g, 23 min, ~EUR 0.21; first print risk: MEDIUM |

## Files

- **stl**: `curtain-rod-hook-tab.stl`
- **step**: `curtain-rod-hook-tab.step`
- **print**: `curtain-rod-hook-tab.3mf`
- **preview**: `preview.png`
