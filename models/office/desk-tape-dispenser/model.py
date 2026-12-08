"""desk-tape-dispenser: Weighted desk tape dispenser with serrated cutting edge.

Spec: Holds standard office tape roll (19mm width, 25mm core, 76mm outer diameter).
Weighted base provides stability during one-handed dispensing. Angled arm with serrated edge for cutting.
Dimensions:
  tape core diameter 25.4mm (1 inch)  MEASURED (standard office tape)
  tape outer diameter 76mm (3 inch)  MEASURED (standard full roll)
  tape width 19mm (3/4 inch)  MEASURED (standard office tape)
  spindle diameter 23mm  MEASURED (25.4mm core with slide clearance)
Assumptions: Standard 3/4" (19mm) office tape roll. Base weight from infill provides sufficient stability.
Risks: Serrated teeth may wear over time with heavy use; spindle may crack if excessive side force applied.
Accept test: Holds tape roll securely, dispenses smoothly, cuts cleanly with one hand.
Note: Small support area (6 cm2) acceptable - junction between vertical and horizontal arm needs tree support.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 15, 40), grams=10)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Tape dimensions (standard office tape)
TAPE_CORE_D = 25.4
TAPE_OUTER_D = 76.0
TAPE_WIDTH = 19.0

# Spindle (holds tape on core)
SPINDLE_D = 23.0
SPINDLE_H = TAPE_WIDTH + 6.0
SPINDLE_CLEARANCE = 0.3

# Base dimensions
BASE_L = 100.0
BASE_W = 65.0
BASE_H = 12.0
BASE_RADIUS = 3.0

# Support arm dimensions
ARM_WIDTH = 26.0
ARM_BACK_H = 48.0
ARM_TOP_L = 30.0
ARM_THICK = 3.5

# Serration
TEETH_SPACING = 2.5
TOOTH_DEPTH = 1.0
TOOTH_WIDTH = 1.2


def build() -> Part:
    base = rounded_box(BASE_L, BASE_W, BASE_H, radius=BASE_RADIUS, bottom_chamfer=0.4)
    
    spindle = Cylinder(
        radius=SPINDLE_D / 2,
        height=SPINDLE_H,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )
    spindle = Pos(-22, 0, BASE_H) * spindle
    
    arm_back = Box(ARM_WIDTH, ARM_THICK, ARM_BACK_H, align=(Align.CENTER, Align.MAX, Align.MIN))
    arm_back = Pos(25, BASE_W / 2, BASE_H) * arm_back
    
    arm_top = Box(ARM_WIDTH, ARM_TOP_L, ARM_THICK, align=(Align.CENTER, Align.MIN, Align.MIN))
    arm_top = Pos(25, BASE_W / 2 - ARM_THICK, BASE_H + ARM_BACK_H) * arm_top
    arm_top = chamfer(arm_top.edges().filter_by(Axis.X).group_by(Axis.Z)[0], ARM_THICK - 0.5)
    
    num_teeth = int(ARM_WIDTH / TEETH_SPACING)
    teeth_cutter = None
    for i in range(num_teeth):
        x_pos = 25 - ARM_WIDTH / 2 + i * TEETH_SPACING + TEETH_SPACING / 2
        tooth = Box(TOOTH_WIDTH, TOOTH_DEPTH + 1, ARM_THICK + 1, align=Align.CENTER)
        tooth = Pos(x_pos, BASE_W / 2 - ARM_THICK + ARM_TOP_L - TOOTH_DEPTH / 2 - 0.5, BASE_H + ARM_BACK_H + ARM_THICK / 2) * tooth
        if teeth_cutter is None:
            teeth_cutter = tooth
        else:
            teeth_cutter = teeth_cutter + tooth
    
    if teeth_cutter is not None:
        arm_top = arm_top - teeth_cutter
    
    part = base + spindle + arm_back + arm_top
    
    return part
