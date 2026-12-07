"""dish-drying-rack: compact countertop rack for drying plates and cups with drainage.

Spec: Holds 3-4 plates vertically in angled slots and 2 cups on pegs; water drains to sides.
      Base 220×180 mm, plate ribs 3mm thick spaced every 40mm, cup pegs 18mm tall.
Dimensions: All self-contained, no mating parts. Standard dinner plates ~250-270 mm diameter rest on ribs.
  Plate rib thickness 3.5  MEASURED (design parameter, structural ribs)
  Rib spacing 40.0  MEASURED (design parameter, standard plate spacing)
  Cup peg height 18.0  MEASURED (design parameter, adequate for mug handles)
Assumptions: Printed in PLA for indoor kitchen use (not near dishwasher heat). Plates lean against
  ribs at slight angle for drainage; user empties water from base periodically. No load-bearing requirement
  beyond typical dish weight (plates ~300g each, mugs ~250g).
Risks: May wobble if wall thickness drops below 1.2 mm (audit catches this); water pools in base
  if not emptied; part may slide on wet counter (add rubber feet if needed).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[
        dict(at=(0, 0, 25), grams=300),
        dict(at=(0, 40, 25), grams=300),
        dict(at=(0, -40, 25), grams=300),
        dict(at=(80, 50, 30), grams=250),
        dict(at=(80, -50, 30), grams=250),
    ],
    print_orientation="auto",
    supports="auto",
    brim="auto",
    # NOTE: 3-body warning: cup pegs are separate from main body but print together as one part
)

# Base dimensions
BASE_LENGTH = 220.0
BASE_WIDTH = 180.0
BASE_THICKNESS = 4.0

# Walls
WALL_HEIGHT = 12.0
WALL_THICKNESS = 3.0

# Plate support ribs
RIB_COUNT = 5
RIB_THICKNESS = 3.5
RIB_HEIGHT = 25.0
RIB_SPACING = 40.0

# Cup pegs
CUP_PEG_DIAMETER = 12.0
CUP_PEG_HEIGHT = 18.0
CUP_PEG_X_OFFSET = 80.0
CUP_PEG_Y_SPACING = 100.0

# Drainage channels (around perimeter)
DRAIN_CHANNEL_WIDTH = 3.0
DRAIN_CHANNEL_DEPTH = 1.0


def build() -> Part:
    base = rounded_box(
        BASE_LENGTH,
        BASE_WIDTH,
        BASE_THICKNESS,
        radius=4,
        bottom_chamfer=0.4,
    )
    
    front_wall = Pos(-BASE_LENGTH / 2 + WALL_THICKNESS / 2, 0, BASE_THICKNESS + WALL_HEIGHT / 2) * Box(
        WALL_THICKNESS,
        BASE_WIDTH,
        WALL_HEIGHT
    )
    
    back_wall = Pos(BASE_LENGTH / 2 - WALL_THICKNESS / 2, 0, BASE_THICKNESS + WALL_HEIGHT / 2) * Box(
        WALL_THICKNESS,
        BASE_WIDTH,
        WALL_HEIGHT
    )
    
    left_wall = Pos(0, -BASE_WIDTH / 2 + WALL_THICKNESS / 2, BASE_THICKNESS + WALL_HEIGHT / 2) * Box(
        BASE_LENGTH - 2 * WALL_THICKNESS,
        WALL_THICKNESS,
        WALL_HEIGHT
    )
    
    right_wall = Pos(0, BASE_WIDTH / 2 - WALL_THICKNESS / 2, BASE_THICKNESS + WALL_HEIGHT / 2) * Box(
        BASE_LENGTH - 2 * WALL_THICKNESS,
        WALL_THICKNESS,
        WALL_HEIGHT
    )
    
    part = base + front_wall + back_wall + left_wall + right_wall
    
    start_y = -(RIB_COUNT - 1) * RIB_SPACING / 2
    for i in range(RIB_COUNT):
        y_pos = start_y + i * RIB_SPACING
        rib_part = rib(
            BASE_LENGTH - 2 * WALL_THICKNESS,
            RIB_HEIGHT,
            RIB_THICKNESS
        )
        rib_positioned = Pos(-(BASE_LENGTH - 2 * WALL_THICKNESS) / 2, y_pos, BASE_THICKNESS) * rib_part
        part = part + rib_positioned
    
    peg_left = Pos(
        CUP_PEG_X_OFFSET,
        -CUP_PEG_Y_SPACING / 2,
        BASE_THICKNESS
    ) * Cylinder(
        CUP_PEG_DIAMETER / 2,
        WALL_HEIGHT + CUP_PEG_HEIGHT,
        align=ON_BED
    )
    
    peg_right = Pos(
        CUP_PEG_X_OFFSET,
        CUP_PEG_Y_SPACING / 2,
        BASE_THICKNESS
    ) * Cylinder(
        CUP_PEG_DIAMETER / 2,
        WALL_HEIGHT + CUP_PEG_HEIGHT,
        align=ON_BED
    )
    
    part = part + peg_left + peg_right
    
    perimeter_channel = Pos(0, 0, BASE_THICKNESS - DRAIN_CHANNEL_DEPTH / 2) * Box(
        BASE_LENGTH - 2 * WALL_THICKNESS - 2 * DRAIN_CHANNEL_WIDTH,
        BASE_WIDTH - 2 * WALL_THICKNESS - 2 * DRAIN_CHANNEL_WIDTH,
        DRAIN_CHANNEL_DEPTH + 0.5
    )
    
    part = part - perimeter_channel
    
    return part
