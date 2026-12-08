"""kitchen-scissors-wall-mount: wall-mounted holder for kitchen scissors with blade slot and mounting holes.

Spec: Mounts to wall with two M4 screws (60 mm vertical spacing). Scissors insert blade-first into
a vertical slot (25 mm wide, 5 mm thick, 40 mm deep). Backplate 80×100 mm with 10 mm standoff.
Dimensions:
  M4 mounting holes, 60 mm spacing  MEASURED (ISO 4762)
  Scissor blade tip width ~20-25 mm, thickness ~2-3 mm  UNVERIFIED (typical kitchen scissors)
  Slot sized 25 mm wide × 5 mm thick with slide clearance  UNVERIFIED
Assumptions: Kitchen scissors have blade tips that fit 25×5 mm slot. User will test fit with their scissors.
  Designed for blades 2-3 mm thick, slot allows ~1-2 mm clearance per side.
Risks: If scissors are too wide (>24 mm) or thick (>4 mm), they won't fit. Thin plastic may crack
  if overtightened on wall or if scissors forced in. User finds out by test-fitting scissors before mounting.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Backplate dimensions
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 100.0
PLATE_THICKNESS = 4.0
WALL_STANDOFF = 10.0

# Mounting holes (M4)
MOUNT_HOLE_SPACING = 60.0
MOUNT_SCREW_SIZE = "M4"

# Scissors slot dimensions
SLOT_WIDTH = 25.0
SLOT_THICKNESS = 5.0
SLOT_DEPTH = 40.0
SLOT_TAPER = 2.0

# Slot opening chamfer for easy insertion
SLOT_ENTRY_CHAMFER = 2.0


def build() -> Part:
    # Backplate with mounting holes - simple box with chamfered bottom
    backplate = Box(PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT, align=ON_BED)
    
    # Chamfer bottom edges (elephant foot)
    bottom_edges = backplate.edges().filter_by(Axis.Z).sort_by(Axis.Z)[0:4]
    backplate = chamfer(bottom_edges, 0.4)
    
    # M4 mounting holes, vertically spaced
    mounting_holes = (
        Pos(0, 0, PLATE_HEIGHT/2 - 15) * 
        bolt_hole(MOUNT_SCREW_SIZE, PLATE_THICKNESS * 2, head="csk")
        +
        Pos(0, 0, PLATE_HEIGHT/2 - 15 - MOUNT_HOLE_SPACING) * 
        bolt_hole(MOUNT_SCREW_SIZE, PLATE_THICKNESS * 2, head="csk")
    )
    backplate = backplate - mounting_holes
    
    # Front holder body - simple box
    holder_depth = WALL_STANDOFF + PLATE_THICKNESS
    holder_body = Box(PLATE_WIDTH, holder_depth, PLATE_HEIGHT, align=ON_BED)
    
    # Chamfer bottom edges
    bottom_edges = holder_body.edges().filter_by(Axis.Z).sort_by(Axis.Z)[0:4]
    holder_body = chamfer(bottom_edges, 0.4)
    
    # Position it in front of backplate
    holder_body = Pos(0, (WALL_STANDOFF + PLATE_THICKNESS)/2, 0) * holder_body
    
    # Scissors slot - tapered for easy insertion
    slot_bottom = -PLATE_HEIGHT/2 + 5
    slot_top = slot_bottom + SLOT_DEPTH
    
    # Create tapered slot (wider at top for easy entry)
    slot_profile = Rectangle(SLOT_WIDTH + SLOT_TAPER, SLOT_THICKNESS + SLOT_TAPER)
    slot_bottom_profile = Rectangle(SLOT_WIDTH, SLOT_THICKNESS)
    
    slot_cutter = loft([
        Plane.XY.offset(slot_bottom) * slot_bottom_profile,
        Plane.XY.offset(slot_top) * slot_profile
    ])
    
    # Position slot to cut through front of holder
    slot_cutter = Pos(0, WALL_STANDOFF/2 + PLATE_THICKNESS/2, 0) * slot_cutter
    
    # Add entry chamfer at top of slot for easier scissors insertion
    entry_chamfer = Box(
        SLOT_WIDTH + SLOT_TAPER + 4,
        WALL_STANDOFF + PLATE_THICKNESS,
        SLOT_ENTRY_CHAMFER * 2,
        align=(Align.CENTER, Align.CENTER, Align.MAX)
    )
    entry_chamfer = Pos(0, (WALL_STANDOFF + PLATE_THICKNESS)/2, slot_top + SLOT_ENTRY_CHAMFER) * entry_chamfer
    
    # Combine: backplate + holder - slot
    part = backplate + holder_body - slot_cutter - entry_chamfer
    
    # Add drainage hole at bottom of slot in case scissors are wet
    drain_hole = Cylinder(2, WALL_STANDOFF + PLATE_THICKNESS * 2, align=ON_BED)
    drain_hole = Rot(0, 90, 0) * drain_hole
    drain_hole = Pos(0, (WALL_STANDOFF + PLATE_THICKNESS)/2, slot_bottom + 2) * drain_hole
    part = part - drain_hole
    
    return part
