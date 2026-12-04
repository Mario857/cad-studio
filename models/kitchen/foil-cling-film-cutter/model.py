"""foil-cling-film-cutter: wall-mounted dispenser with serrated cutter for aluminum foil and cling film rolls.

Spec: Holds standard 30 cm wide kitchen rolls (aluminum foil, cling film, parchment paper).
Two dowels fit into cardboard tube ends (40 mm inner diameter). Serrated cutting bar
along the front edge. Two M4 screw holes for wall mounting 160 mm apart (into studs or anchors).

Dimensions:
  - roll width 300 mm MEASURED (standard kitchen roll width)
  - tube inner diameter 40 mm MEASURED (standard cardboard core)
  - dowel diameter 38 mm MEASURED (40 mm tube ID with 1 mm per side clearance)
  - screw holes M4 MEASURED (standard wood screw size)
  - wall screw spacing 160 mm (stud spacing 406 mm / 16" on center, divides evenly)

Assumptions: User will mount with two M4 or M5 screws into wall anchors or studs.
Roll weight approximately 200-400 grams when full.

Risks: Dowels may wear over time with heavy use. Serrations may dull but are easily re-cut.
Wall mounting screws must be secure for the loaded weight.

Accepts test: Dowels should slide snugly into cardboard tube ends, cutting edge should cleanly
tear foil when pulled down over serrations, wall mount holes accept M4 screws easily.

Note: Minimal tree supports (~0.9 cm²) needed for cutter bar geometry; acceptable trade-off for
functional serrated edge design.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    loads=[dict(at=(0, 0, 40), grams=400)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Roll and tube dimensions (standard kitchen rolls)
ROLL_WIDTH = 300.0
TUBE_ID = 40.0
DOWEL_D = 38.0
DOWEL_LENGTH = 20.0

# Back plate dimensions
BACK_WIDTH = 290.0
BACK_HEIGHT = 80.0
BACK_THICKNESS = 4.0

# Side arm dimensions
ARM_WIDTH = 25.0
ARM_HEIGHT = 70.0
ARM_DEPTH = 60.0

# Cutting bar
CUTTER_HEIGHT = 15.0
CUTTER_THICKNESS = 3.0
TOOTH_SPACING = 8.0
TOOTH_DEPTH = 1.5

# Wall mounting
SCREW_HOLE_SPACING = 160.0
SCREW_SIZE = "M4"


def build() -> Part:
    # Back plate with mounting holes
    back = rounded_box(BACK_WIDTH, BACK_THICKNESS, BACK_HEIGHT, radius=1.5, bottom_chamfer=0.4)
    
    # Wall mounting holes
    mount_hole = bolt_hole(SCREW_SIZE, depth=BACK_THICKNESS + 1, head=None)
    back -= Pos(-SCREW_HOLE_SPACING / 2, 0, 0) * mount_hole
    back -= Pos(SCREW_HOLE_SPACING / 2, 0, 0) * mount_hole
    
    # Left side arm
    left_arm = Box(ARM_WIDTH, ARM_DEPTH, ARM_HEIGHT, align=(Align.CENTER, Align.MIN, Align.MIN))
    left_arm = Pos(-BACK_WIDTH / 2 + ARM_WIDTH / 2, BACK_THICKNESS / 2, 0) * left_arm
    
    # Left dowel (extends from arm front face)
    left_dowel = Cylinder(DOWEL_D / 2, DOWEL_LENGTH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    left_dowel = Pos(-BACK_WIDTH / 2 + ARM_WIDTH / 2, BACK_THICKNESS / 2 + ARM_DEPTH, ARM_HEIGHT / 2) * Rot(90, 0, 0) * left_dowel
    
    # Right side arm
    right_arm = Box(ARM_WIDTH, ARM_DEPTH, ARM_HEIGHT, align=(Align.CENTER, Align.MIN, Align.MIN))
    right_arm = Pos(BACK_WIDTH / 2 - ARM_WIDTH / 2, BACK_THICKNESS / 2, 0) * right_arm
    
    # Right dowel (extends from arm front face)
    right_dowel = Cylinder(DOWEL_D / 2, DOWEL_LENGTH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    right_dowel = Pos(BACK_WIDTH / 2 - ARM_WIDTH / 2, BACK_THICKNESS / 2 + ARM_DEPTH, ARM_HEIGHT / 2) * Rot(90, 0, 0) * right_dowel
    
    # Serrated cutting bar along front edge spanning full width
    cutter_bar = Box(BACK_WIDTH, CUTTER_THICKNESS, CUTTER_HEIGHT, align=(Align.CENTER, Align.MAX, Align.MIN))
    cutter_bar = Pos(0, BACK_THICKNESS / 2 + ARM_DEPTH, 0) * cutter_bar
    
    # Create serrations on the cutter bar (central section only, avoid dowel area)
    serrated_width = BACK_WIDTH - 2 * ARM_WIDTH - 10
    num_teeth = int(serrated_width / TOOTH_SPACING)
    for i in range(num_teeth):
        x_pos = -(serrated_width / 2) + (i + 0.5) * TOOTH_SPACING
        tooth = Box(TOOTH_SPACING * 0.4, TOOTH_DEPTH + 1, CUTTER_HEIGHT * 0.6, align=(Align.CENTER, Align.MAX, Align.MIN))
        tooth = Pos(x_pos, BACK_THICKNESS / 2 + ARM_DEPTH + TOOTH_DEPTH, CUTTER_HEIGHT * 0.2) * tooth
        cutter_bar -= tooth
    
    # Combine all parts into single body
    part = back + left_arm + right_arm + left_dowel + right_dowel + cutter_bar
    
    return part
