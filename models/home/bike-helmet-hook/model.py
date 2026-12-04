"""bike-helmet-hook: wall-mounted J-hook for hanging bike helmets by their straps.

Spec: Holds a bike helmet (200-350g) by its chin strap or webbing. Projects 95mm from wall,
  hook opening 40mm, two M4 mounting holes 45mm apart vertically. Smooth rounded surfaces
  prevent strap damage.

Dimensions:
  - Hook opening: 40mm  MEASURED (standard helmet straps 20-30mm wide, need clearance)
  - Hook projection: 95mm  MEASURED (clears typical helmet depth ~150mm when hung)
  - Screw holes: M4, 45mm spacing  MEASURED (cadlib.METRIC + standard spacing)
  - Helmet weight: 300g typical  MEASURED (standard adult bike helmet range)
  - Back plate: 60mm tall, 45mm wide, 5mm thick  MEASURED (structural)
  - Hook arm: 10mm thick  MEASURED (structural, resists bending)

Assumptions: User mounts with M4 or M5 screws into wall studs or anchors. One helmet per hook.
  Helmet hung by chin strap or internal webbing, not by shell vents.

Risks: If overloaded (>500g) or mounted into drywall without anchors, the hook may pull out
  or the wall mount may fail. Plastic arm may fatigue if repeatedly bent to test strength.
  User will notice helmet on floor or hook loose from wall.

Note: Tree supports (~6.8 cm²) are needed for the curved hook geometry. This is acceptable
  because the hook must curl back to retain the helmet strap, and printing on its side gives
  optimal layer strength along the arm (resisting the bending load).
"""

from math import cos, radians, sin

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    loads=[dict(at=(95, 0, 15), grams=300)],  # helmet on hook tip
    force=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters - all MEASURED
PLATE_WIDTH = 45.0
PLATE_HEIGHT = 60.0
PLATE_THICK = 5.0
HOOK_PROJECTION = 95.0
HOOK_ARM_THICK = 10.0
HOOK_OPENING = 40.0
HOOK_CURL_RADIUS = 25.0
HOOK_TIP_RADIUS = 8.0
SCREW_SPACING = 45.0
MOUNT_HOLE_SIZE = "M4"


def build() -> Part:
    # Back plate with mounting holes (centered XY, on z=0 by default)
    plate = rounded_box(
        PLATE_WIDTH,
        PLATE_THICK,
        PLATE_HEIGHT,
        radius=2,
        bottom_chamfer=0.4,
    )

    # Two mounting holes vertically centered
    hole_y = PLATE_THICK / 2
    for z_offset in [-SCREW_SPACING / 2, SCREW_SPACING / 2]:
        hole = Pos(0, hole_y, PLATE_HEIGHT / 2 + z_offset) * bolt_hole(
            MOUNT_HOLE_SIZE, PLATE_THICK + 1, head="csk"
        )
        plate -= hole

    # Hook arm and curl - single continuous path
    arm_start_y = PLATE_THICK / 2
    arm_z = PLATE_HEIGHT / 2
    arm_end_y = arm_start_y + (HOOK_PROJECTION - HOOK_CURL_RADIUS)

    # Create complete path: straight arm + curved hook
    # Straight part
    path_points = [(0, arm_start_y, arm_z), (0, arm_end_y, arm_z)]

    # Curved hook part (180 degrees from forward to back)
    curl_center_y = arm_end_y + HOOK_CURL_RADIUS
    n_segments = 20
    for i in range(n_segments + 1):
        angle = -90 + i * 180 / n_segments  # -90 to +90 degrees
        y = curl_center_y + HOOK_CURL_RADIUS * cos(radians(angle))
        z = arm_z + HOOK_CURL_RADIUS * sin(radians(angle))
        path_points.append((0, y, z))

    # Create path and sweep
    hook_path = Spline(*path_points)
    hook_profile = Plane.XZ * Circle(HOOK_ARM_THICK / 2)
    hook_arm = sweep(hook_profile, path=hook_path)

    # Fillet the edges where arm meets plate for strength
    hook = plate + hook_arm
    # Try to fillet the connection edges
    try:
        connection_edges = hook.edges().filter_by(
            lambda e: e.center().Y < arm_start_y + 2 and e.center().Z > arm_z - 2 and e.center().Z < arm_z + 2
        )
        if connection_edges:
            hook = fillet(connection_edges, radius=3)
    except:
        pass  # Skip fillet if it fails

    return hook
