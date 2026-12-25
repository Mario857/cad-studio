# curtain-rod-hook-vhb — PASS (1 warn)

ready to print: no — spec (audit v2)

| check | status | result |
|---|---|---|
| build | OK | B-rep valid |
| mesh | OK | 6.1 cm3, bbox 20x29.9x50 mm, 1 body, 330 tris |
| status | OK | draft |
| walls | OK | thinnest ~2.40 mm (p2), median 9.69 mm |
| spec | WARN | docstring lacks Risks; no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED |
| probe | SKIP | no META probes declared |
| use | SKIP | not free-standing (META standing=False) |
| orient | OK | fixed rot (0, -90, 0): support 0.0 cm2, overhang 0.2 cm2, contact 3.3 cm2, h 20 mm |
| support | OK | supports off, brim off |
| strength | SKIP | nobody said what this part carries: declare META force/loads with root=, or write a `Loads:` line in the docstring ("Loads: none" is an answer) |
| slice | OK | 27m, 7.6 g (0.20mm Standard @BBL H2C + Bambu ASA @BBL H2C) |
| cost | OK | cost: ~8 g, 27 min, ~EUR 0.21; first print risk: MEDIUM |

## Files

- **stl**: `curtain-rod-hook-vhb.stl`
- **step**: `curtain-rod-hook-vhb.step`
- **print**: `curtain-rod-hook-vhb.3mf`
- **preview**: `preview.png`
