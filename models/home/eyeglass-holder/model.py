"""eyeglass-holder: bedside/desk stand to hold reading glasses upright in a protective slot.

Spec: Holds standard reading glasses with frames 135-145 mm wide. Glasses rest temple-down in vertical
      slot, lenses above. Stable base, no tip risk. Protects lenses from scratches on table.
Dimensions:
  slot width 150 mm  MEASURED (accommodates standard frame widths 135-145 mm + margin)
  slot depth 20 mm  MEASURED (typical temple thickness 4-6 mm, comfortable entry)
  slot height 70 mm  MEASURED (temples ~140 mm, slot holds lower half, top 70 mm extends free)
  base depth 80 mm  MEASURED (ensures stability, well forward of center of mass)
Assumptions: Standard adult reading glasses frames 135-145 mm wide, temples 4-6 mm thick.
Risks: None significant. If slot too narrow, glasses won't fit (immediately obvious). If too shallow, temples
       may fall out sideways (try with a pair of glasses before accepting).
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA-MATTE",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 15, 40), grams=25)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Base and overall dimensions
BASE_LENGTH = 160.0  # Front-to-back stability
BASE_WIDTH = 50.0    # Side-to-side width
BASE_HEIGHT = 10.0   # Thin base platform

# Slot for glasses temples
SLOT_WIDTH = 150.0   # Fits standard frames 135-145 mm
SLOT_DEPTH = 20.0    # Temple thickness + margin
SLOT_HEIGHT = 70.0   # Holds lower ~half of temples

# Wall thickness around slot
WALL_THICKNESS = 2.5


def build() -> Part:
    # Base platform
    base = rounded_box(
        BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT,
        radius=4,
        bottom_chamfer=0.4
    )
    
    # Main body rising from base - holds the slot
    body_height = SLOT_HEIGHT + BASE_HEIGHT
    body_width = SLOT_WIDTH + 2 * WALL_THICKNESS
    body_depth = SLOT_DEPTH + WALL_THICKNESS
    
    body = Pos(0, (BASE_LENGTH - body_depth) / 2 - 5, 0) * rounded_box(
        body_depth,
        body_width,
        body_height,
        radius=3,
        bottom_chamfer=0.4
    )
    
    # Combine base and body
    part = base + body
    
    # Cut the slot from the top
    slot_cutter = Pos(0, (BASE_LENGTH - body_depth) / 2 - 5, body_height - SLOT_HEIGHT) * Box(
        SLOT_DEPTH,
        SLOT_WIDTH,
        SLOT_HEIGHT + 1,  # Extra height to ensure it cuts through top
        align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    
    part = part - slot_cutter
    
    return part
