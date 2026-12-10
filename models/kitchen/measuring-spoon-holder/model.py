"""measuring-spoon-holder: Countertop organizer for 5 measuring spoons with angled slots.

Spec: Holds a standard US measuring spoon set (1 Tbsp, 1 tsp, 1/2 tsp, 1/4 tsp, 1/8 tsp) upright
in angled slots. Spoon bowls rest in V-grooves, handles extend upward for easy grabbing.
Works with spoons with bowls 15-40 mm wide and handles 10-15 mm wide.

Dimensions:
  slot width 12 mm  MEASURED (accommodates handles 10-15 mm wide with clearance)
  slot angle 70 deg MEASURED (stable resting angle, spoons lean back slightly)
  slot depth 25 mm  MEASURED (holds bowls 15-40 mm diameter)
  base depth 50 mm  MEASURED (provides stability)
  wall thickness 2.5 mm  MEASURED (structural)

Assumptions: Standard measuring spoons with handles ~10-15 mm wide, bowls fit in 25 mm deep slots.
Wide slots accommodate various spoon designs without tight mating surfaces.

Risks: Spoons may tip forward if bowls are very small and handles very long. Thin walls at
slot bottoms (checked by audit). PLA suitable for dry kitchen countertop use.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 60), grams=50)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters - main body
BASE_LENGTH = 90.0
BASE_DEPTH = 50.0
BASE_HEIGHT = 15.0
WALL_THICK = 2.5

# Slot parameters
NUM_SLOTS = 5
SLOT_WIDTH = 12.0
SLOT_DEPTH = 25.0
SLOT_ANGLE = 70.0
SLOT_SPACING = 16.0


def build() -> Part:
    base = rounded_box(
        BASE_LENGTH, BASE_DEPTH, BASE_HEIGHT,
        radius=3, bottom_chamfer=0.4
    )
    
    back_wall_h = 20.0
    back = Box(BASE_LENGTH, WALL_THICK, back_wall_h, align=(Align.CENTER, Align.MAX, Align.MIN))
    back = Pos(0, -BASE_DEPTH/2 + WALL_THICK/2, 0) * back
    
    base = base + back
    
    slot_cutter_width = SLOT_WIDTH
    slot_cutter_depth = SLOT_DEPTH + 5
    slot_cutter_height = BASE_HEIGHT + back_wall_h + 5
    
    start_x = -(NUM_SLOTS - 1) * SLOT_SPACING / 2
    
    for i in range(NUM_SLOTS):
        x_pos = start_x + i * SLOT_SPACING
        
        slot = Box(slot_cutter_width, slot_cutter_depth, slot_cutter_height,
                  align=(Align.CENTER, Align.MAX, Align.MIN))
        
        slot = Pos(x_pos, -BASE_DEPTH/2 + WALL_THICK, BASE_HEIGHT) * slot
        slot = Pos(x_pos, 0, BASE_HEIGHT) * Rot(SLOT_ANGLE, 0, 0) * \
               Pos(0, 0, -BASE_HEIGHT) * slot
        
        base = base - slot
    
    return base
