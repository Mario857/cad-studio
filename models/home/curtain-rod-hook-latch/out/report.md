# curtain-rod-hook-latch — PASS (2 warn)

ready to print: no — spec, probe (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 5.01 cm3, bbox 14x53.5x39 mm, 2 body, 3510 tris |
| status | OK | draft |
| walls | OK | thinnest ~1.57 mm (p2), median 4.37 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| fit | OK | 2 parts print separately, all > 0.2 mm apart |
| probe | WARN | has screw/pin holes but no META probes: nothing proves they are open; add one `hole` (insert: `blind`, keyhole: `slot`) probe per screw |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 0.1 cm2, overhang 0.2 cm2, contact 3.2 cm2, h 14 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 27m, 9.2 g (0.20mm Standard @BBL H2C + Bambu ASA @BBL H2C) |
| cost | OK | cost: ~9 g, 27 min, ~EUR 0.26; first print risk: MEDIUM |

## Files

- **stl**: `curtain-rod-hook-latch.stl`
- **step**: `curtain-rod-hook-latch.step`
- **print**: `curtain-rod-hook-latch.3mf`
- **preview**: `preview.png`
