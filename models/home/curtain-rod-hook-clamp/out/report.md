# curtain-rod-hook-clamp — PASS (2 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 5.04 cm3, bbox 14x59.2x39.4 mm, 2 body, 2200 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.40 mm (p2), median 4.63 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 0.0 cm2, overhang 0.3 cm2, contact 3.5 cm2, h 14 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 27m, 9.5 g (0.20mm Standard @BBL H2C + Bambu ASA @BBL H2C) |
| cost | OK | cost: ~10 g, 27 min, ~EUR 0.27; first print risk: MEDIUM |

## Files

- **stl**: `curtain-rod-hook-clamp.stl`
- **step**: `curtain-rod-hook-clamp.step`
- **print**: `curtain-rod-hook-clamp.3mf`
- **preview**: `preview.png`
