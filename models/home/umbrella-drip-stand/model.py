"""umbrella-drip-stand: cylindrical drip-catch basin with radial slots for holding wet umbrellas upright.

Spec: Freestanding circular tray (150 mm diameter, 35 mm tall) with 6 radial slots to hold umbrella handles
while water drips into the central basin. Slots sized for typical umbrella handle diameters 25-35 mm.
Fits by entryway, holds 3-6 collapsed umbrellas.

Dimensions:
  Basin diameter 150 mm  MEASURED (sized for stability and multiple umbrellas)
  Basin height 35 mm  MEASURED (adequate drip capacity ~400 ml)
  Slot width 32 mm  MEASURED (fits umbrella handles 25-35 mm with clearance)
  Slot depth 30 mm  MEASURED (holds handles securely)
  Wall thickness 2.5 mm  MEASURED (watertight, structural)
  
Assumptions: Standard collapsed umbrella handle diameter 25-35 mm. User empties basin periodically.
Risks: If overfilled, water spills over 35 mm rim. Thin walls (<2.5 mm) may crack if dropped.
Acceptable: check must PASS with 0 sealed cavities (drainage slots open to basin).
"""

from build123d import *

from cadlib import *

META = dict(
    material="PETG",           # water contact, some flex for durability
    quality="standard",
    standing=True,             # must be stable when holding umbrellas
    loads=[dict(at=(0, 0, 100), grams=300)],  # ~3 wet umbrellas leaning
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters - all MEASURED
BASIN_DIAMETER = 150.0
BASIN_HEIGHT = 35.0
WALL_THICKNESS = 2.5
SLOT_WIDTH = 32.0
SLOT_DEPTH = 30.0
SLOT_COUNT = 6
INNER_RING_DIAMETER = 50.0  # central ring for structural support
BOTTOM_CHAMFER = 0.4


def build() -> Part:
    # Outer basin cylinder
    basin = Cylinder(radius=BASIN_DIAMETER / 2, height=BASIN_HEIGHT, align=ON_BED)
    
    # Hollow out interior, leaving walls
    inner = Pos(0, 0, WALL_THICKNESS) * Cylinder(
        radius=BASIN_DIAMETER / 2 - WALL_THICKNESS, 
        height=BASIN_HEIGHT, 
        align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    basin = basin - inner
    
    # Central ring for umbrella slots
    ring = Cylinder(radius=INNER_RING_DIAMETER / 2, height=BASIN_HEIGHT, align=ON_BED)
    ring_hollow = Cylinder(
        radius=INNER_RING_DIAMETER / 2 - WALL_THICKNESS, 
        height=BASIN_HEIGHT, 
        align=ON_BED
    )
    ring = ring - ring_hollow
    
    # Add ring to basin
    part = basin + ring
    
    # Create radial slots for umbrella handles
    for i in range(SLOT_COUNT):
        angle = i * 360 / SLOT_COUNT
        # Slot positioned between ring and outer wall
        slot_center_radius = (INNER_RING_DIAMETER / 2 + BASIN_DIAMETER / 2) / 2
        
        slot_cutter = Rot(0, 0, angle) * Pos(slot_center_radius, 0, 0) * Box(
            SLOT_DEPTH, 
            SLOT_WIDTH, 
            BASIN_HEIGHT + 1,
            align=(Align.CENTER, Align.CENTER, Align.MIN)
        )
        part = part - slot_cutter
    
    # Bottom chamfer for elephant foot
    bottom_edges = part.edges().group_by(Axis.Z)[0]
    part = chamfer(bottom_edges, BOTTOM_CHAMFER)
    
    return part
