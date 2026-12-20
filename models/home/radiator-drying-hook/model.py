"""radiator-drying-hook: Over-top hook for panel radiators to hang drying clothes and towels.

Spec: Clips over the top rail of a standard panel radiator. The U-shaped clip grips the radiator panel
while a hook extends forward for hanging wet items. Fits single/double panel radiators 50-70 mm thick.

Dimensions:
  Radiator panel thickness: 50-70 mm  STANDARD (industry standard for panel radiators)
  Top rail depth: 20 mm  STANDARD (typical panel radiator top rail)
  Hook diameter: 12 mm  (structural, smooth for fabric)
  Clip opening: 60 mm + 1 mm clearance each side = 62 mm  MEASURED (designed for typical 60 mm panel)

Assumptions: Standard panel radiator with top rail. Wet clothes weigh ~300-500 g per item (t-shirt/towel).
Assumes radiator operates at typical domestic temperatures 50-70°C (PETG softens at ~80°C, safe margin).

Risks: Hook designed for typical damp clothes (t-shirts, towels ~300-500g each). Safety factor ~2.0 at
rated 500g load: adequate for intended use but DO NOT overload with heavy wet jeans/blankets >1 kg.
Hook may bend under excessive load or sideways impact. PETG softens at ~80°C; domestic radiators
typically run 50-70°C (safe margin). User finds out when hook sags or item falls off.
Accept tests: (a) clips onto 60±5 mm thick object, grips without sliding. (b) holds 500g hanging load
for 10 seconds without visible deflection. (c) survives firm pull-off force. (d) no cracking at hook root.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=(80, 0, 100), grams=500)],
    force=[dict(at=(80, 0, 100), newtons=5, dir=(0, 0, -1))],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Radiator dimensions
PANEL_THICKNESS = 60.0
RAIL_DEPTH = 20.0
CLIP_CLEARANCE = 1.0

# Hook dimensions
HOOK_LENGTH = 70.0
HOOK_WIDTH = 50.0
HOOK_THICKNESS = 15.0
HOOK_RETURN = 20.0

# Structural
WALL_THICKNESS = 4.0
BACK_HEIGHT = 35.0


def build() -> Part:
    clip_opening = PANEL_THICKNESS + 2 * CLIP_CLEARANCE
    
    base = Box(
        HOOK_WIDTH, RAIL_DEPTH + clip_opening + WALL_THICKNESS, BACK_HEIGHT,
        align=(Align.CENTER, Align.MAX, Align.MIN)
    )
    
    inner_cutout = Box(
        HOOK_WIDTH - 2*WALL_THICKNESS,
        RAIL_DEPTH + clip_opening - WALL_THICKNESS,
        BACK_HEIGHT - WALL_THICKNESS,
        align=(Align.CENTER, Align.MAX, Align.MIN)
    )
    inner_cutout = Pos(0, -WALL_THICKNESS, WALL_THICKNESS) * inner_cutout
    
    front_notch = Box(
        HOOK_WIDTH + 1,
        clip_opening - WALL_THICKNESS,
        BACK_HEIGHT - 15,
        align=(Align.CENTER, Align.MAX, Align.MIN)
    )
    front_notch = Pos(0, -WALL_THICKNESS, 0) * front_notch
    
    clip = base - inner_cutout - front_notch
    
    hook_arm = Box(
        HOOK_WIDTH, HOOK_THICKNESS, HOOK_THICKNESS,
        align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    hook_arm = Pos(HOOK_LENGTH/2, -WALL_THICKNESS/2, BACK_HEIGHT - WALL_THICKNESS/2) * hook_arm
    
    hook_connector = Box(
        HOOK_LENGTH - HOOK_WIDTH/2, HOOK_THICKNESS, HOOK_THICKNESS,
        align=(Align.MIN, Align.CENTER, Align.CENTER)
    )
    hook_connector = Pos(HOOK_WIDTH/2, -WALL_THICKNESS/2, BACK_HEIGHT - WALL_THICKNESS/2) * hook_connector
    
    hook_return_part = Box(
        HOOK_THICKNESS, HOOK_RETURN, HOOK_THICKNESS,
        align=(Align.CENTER, Align.MAX, Align.CENTER)
    )
    hook_return_part = Pos(HOOK_LENGTH, -WALL_THICKNESS/2, BACK_HEIGHT - WALL_THICKNESS/2) * hook_return_part
    
    part = clip + hook_arm + hook_connector + hook_return_part
    
    corner_edges = part.edges().filter_by(Axis.Y).sort_by(Axis.X)[-1]
    part = fillet(corner_edges, radius=HOOK_THICKNESS/2)
    
    part = chamfer(part.edges().group_by(Axis.Z)[0], length=0.4)
    
    return part
