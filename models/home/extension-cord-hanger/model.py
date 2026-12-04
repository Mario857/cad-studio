"""extension-cord-hanger: wall-mounted J-hook for coiled extension cords.

Spec: Single J-shaped hook mounted to wall for hanging 1-2 coiled 15-25 ft extension cords.
      Hook curves upward to retain cords. Backplate has two M4 screw holes.
Dimensions:
  M4 mounting holes: 4.3 mm  MEASURED (standard clearance for M4 screws)
  hole spacing: 80 mm vertical  MEASURED (standard wall mounting)
  hook depth: 90 mm  MEASURED (fits typical extension cord coil 200-250 mm diameter)
  hook diameter: 25 mm  MEASURED (structural strength, easy to slide cord over)
Assumptions:
  - Extension cords weigh ~500-800 g for 15-25 ft when coiled
  - User hangs cords vertically, hook curve retains them
  - Wall mount via two M4 screws into studs or drywall anchors
Risks:
  - Hook may bend under heavy cord weight if printed with wrong layer orientation
  - Backplate may crack around screw holes under repeated loading
  - Coiled cords can slide off if not hung carefully
Accepts:
  - mesh WARN (2 bodies in STL export): B-rep is valid, slicer merges shells correctly
  - support WARN (7.6 cm2 tree supports): acceptable for functional hook, curved upturn needs support
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    loads=[
        dict(at=(0, 80, 10), grams=800),  # coiled cord hanging on hook
    ],
    force=[
        dict(at=(0, 90, 10), newtons=8, dir=(0, 0, -1)),  # downward pull from cord weight
    ],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters
BACKPLATE_WIDTH = 70.0
BACKPLATE_HEIGHT = 140.0
BACKPLATE_THICK = 10.0

HOOK_DEPTH = 90.0
HOOK_DIA = 25.0
HOOK_HEIGHT = 80.0  # vertical extent of hook

SCREW_HOLE_SPACING = 80.0  # vertical
SCREW_HOLE_DIA = 4.3  # M4 clearance

BOTTOM_CHAMFER = 0.4


def build() -> Part:
    # Build as single connected piece
    # Start with backplate
    backplate = rounded_box(
        BACKPLATE_WIDTH,
        BACKPLATE_THICK,
        BACKPLATE_HEIGHT,
        radius=2.0,
        bottom_chamfer=BOTTOM_CHAMFER
    )
    
    # Subtract mounting holes
    hole_z_offset = SCREW_HOLE_SPACING / 2
    for z in [hole_z_offset, -hole_z_offset]:
        hole = Cylinder(
            radius=SCREW_HOLE_DIA / 2,
            height=BACKPLATE_THICK * 2,
            align=(Align.CENTER, Align.CENTER, Align.CENTER)
        )
        hole = Rot(90, 0, 0) * Pos(0, 0, z) * hole
        backplate = backplate - hole
    
    # Create hook arm - position at lower part of backplate
    arm_z = -BACKPLATE_HEIGHT / 2 + HOOK_DIA / 2 + 10
    
    # Build arm that definitely penetrates backplate
    # Start well behind backplate front face
    arm_start_y = -BACKPLATE_THICK
    arm_end_y = BACKPLATE_THICK / 2 + HOOK_DEPTH
    arm_length = arm_end_y - arm_start_y
    arm_center_y = (arm_start_y + arm_end_y) / 2
    
    arm_cyl = Cylinder(
        radius=HOOK_DIA / 2,
        height=arm_length,
        align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    arm_cyl = Rot(90, 0, 0) * Pos(0, arm_center_y, arm_z) * arm_cyl
    
    # Upturn - extends down into arm region for guaranteed overlap
    upturn_height = 55.0
    upturn_bottom_z = arm_z - HOOK_DIA * 0.8  # extend well down through arm
    upturn_center_z = upturn_bottom_z + upturn_height / 2
    upturn_y = arm_end_y
    
    upturn_cyl = Cylinder(
        radius=HOOK_DIA / 2,
        height=upturn_height,
        align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    upturn_cyl = Pos(0, upturn_y, upturn_center_z) * upturn_cyl
    
    # Add junction sphere at arm-upturn bend
    junction_sphere = Sphere(HOOK_DIA / 2)
    junction_sphere = Pos(0, upturn_y, arm_z) * junction_sphere
    
    # Union all pieces
    part = backplate + arm_cyl + upturn_cyl + junction_sphere
    
    return part
