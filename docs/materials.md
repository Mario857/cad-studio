# Material choice by environment (pick before designing; user's own presets: `./cad materials`)

Rules of thumb for FDM; temperatures are approximate softening points. When in doubt choose the more heat/UV-tolerant one.

| Need | Use | Avoid / why |
|---|---|---|
| Indoor, light duty, looks | PLA / PLA-MATTE | softens ~55-60 °C: not in cars, windowsills in sun, near heaters/kettles |
| Indoor, tougher, mild heat | PETG, PLA-TOUGH | PETG strings; PLA-TOUGH still ~60 °C |
| Heat, bathroom steam, near hot air (hair dryer) | ABS to ~75 °C, ASA to ~85 °C, PC above | softens near 87 / 100 / 117 °C under load; warps on big flat bases: corner brim, round corners, enclosure closed |
| Outdoors / UV / rain | ASA (best), PETG | PLA embrittles and softens; ABS yellows and cracks in UV |
| Load that stays on for months (wall hooks, shelves, tensioned clips) | ASA, ABS, PC, thick section; PETG only at low stress | PLA and PETG creep: strong on day one, sag later, faster when warm |
| High strength + heat | PC | needs dry filament, warps strongly |
| Flexible, grips, gaskets, snap bumpers | TPU | not for rigid precision fits; print slow, no supports inside |
| Food contact | avoid FDM for repeated use | layer lines hold bacteria; if unavoidable: smooth, PETG, single-use |
| Snap-fits / thin flexing arms | PETG, ABS, PC, PLA-TOUGH | plain PLA: brittle, cracks after few cycles |

The `strength` check is short-term. For a permanent load keep the hand-calculated root stress under about a fifth of the
material's MPa in `config/printer.toml` (rule of thumb, not yet confirmed by prints). PETG and TPU grip textured PEI well; TPU, PETG, PC and
nylon print badly when damp: dry them first if there is stringing, popping or a rough surface.

Always state the environment and why the material was chosen in the docstring.
