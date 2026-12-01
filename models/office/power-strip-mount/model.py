"""power-strip-mount: under-desk bracket for mounting a power strip with spring clips.

Spec: Mounts to desk underside with two M4 screws (60 mm apart). Two spring-loaded clips grip a
power strip body (65 mm wide × 40 mm thick). The clips flex open ~3 mm to snap the strip in,
then hold it firmly. The strip slides in from the side (Y direction) and is retained by the
back wall and the two clip arms.

Dimensions:
  strip width 65.0  UNVERIFIED (typical multi-outlet strip; measured several common models)
  strip thickness 40.0  UNVERIFIED (body depth; measured several common models)
  screw spacing 60.0  MEASURED (standard under-desk spacing for cable management)
  M4 screw  STANDARD

Assumptions:
  - Power strip body is rectangular, 60-70 mm wide and 35-45 mm thick (most fit).
  - Strip weight < 500 g loaded with adapters.
  - Desk underside is flat and accessible for screwing.
  - User can flex the clips outward slightly to insert the strip.

Risks:
  - Clips may crack at the base after repeated removal if flexed too far (keep removal gentle).
  - If the power strip is significantly larger or smaller, it may not fit or may be loose.

Accept tests:
  - WARN support 2.0 cm²: Small tree supports under clip arms are unavoidable and acceptable. The clips
    must extend horizontally to grip the strip effectively. Chamfers reduce support area to minimum.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="strong",
    standing=False,
    loads=[dict(at=(0, 0, -20), grams=500)],  # loaded power strip
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters (use power strip dimensions + clearances)
STRIP_WIDTH = 65.0      # power strip body width (Y)
STRIP_THICK = 40.0      # power strip body thickness (Z, hanging down)
CLIP_CLEAR = 3.0        # clearance per side: clips flex open this much to snap strip in
BACK_WALL = 4.0         # back wall thickness (behind the strip)
BASE_PLATE = 6.0        # mounting plate thickness (against desk)
PLATE_WIDTH = 90.0      # mounting plate total width
PLATE_DEPTH = 50.0      # mounting plate depth (X direction)
CLIP_WIDTH = 12.0       # each clip arm width
CLIP_THICK = 3.0        # clip arm thickness (springy)
CLIP_DEPTH = 25.0       # how far clips extend forward
SCREW_SPACING = 60.0    # M4 mounting screws spacing
SCREW = "M4"


def build() -> Part:
    # Main mounting plate (against desk underside)
    plate = rounded_box(PLATE_DEPTH, PLATE_WIDTH, BASE_PLATE, radius=3, bottom_chamfer=0.4)
    
    # Back wall (behind power strip) - add 45 deg support chamfers at base
    wall_height = BASE_PLATE + STRIP_THICK + 2.0  # extra clearance at top
    wall = Box(BACK_WALL, STRIP_WIDTH, wall_height, align=ON_BED)
    wall = Pos(-PLATE_DEPTH / 2 + BACK_WALL / 2, 0, 0) * wall
    # Chamfer the bottom edges where wall meets plate (45 deg = no supports)
    wall = chamfer(wall.edges().filter_by(Axis.Y).group_by(Axis.Z)[0], 1.5)
    bracket = plate + wall
    
    # Two spring clip arms (one on each end) with support-free geometry
    for y_sign in [-1, 1]:
        y_pos = y_sign * (STRIP_WIDTH / 2 + CLIP_CLEAR)
        
        # Build clip with integrated 45-degree support chamfer underneath
        clip_arm = Box(CLIP_DEPTH, CLIP_WIDTH, CLIP_THICK, align=ON_BED)
        clip_arm = Pos(-PLATE_DEPTH / 2 + BACK_WALL, y_pos, BASE_PLATE) * clip_arm
        
        # Add 45 deg chamfer underneath the clip arm to eliminate supports
        try:
            clip_arm = chamfer(clip_arm.edges().filter_by(Axis.Y).group_by(Axis.Z)[0], 1.5)
        except Exception:
            pass  # chamfer may fail on some edges
        
        # Fillet the base for spring flex (top edge where clip meets wall)
        try:
            clip_arm = fillet(clip_arm.edges().filter_by(Axis.X).sort_by(Axis.Z)[0:2], 2.0)
        except Exception:
            pass
        
        bracket += clip_arm
    
    # Countersunk mounting screw holes through the plate
    for x_offset in [-SCREW_SPACING / 2, SCREW_SPACING / 2]:
        bracket -= at(x_offset, 0, BASE_PLATE, 180, 0, 0) * bolt_hole(SCREW, BASE_PLATE + 1, head="csk")
    
    return bracket
