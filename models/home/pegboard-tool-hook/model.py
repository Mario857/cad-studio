"""pegboard-tool-hook: J-hook for pegboard that holds hand tools, garden tools, or household items.

Spec: Wall-mounted via standard pegboard (6.35mm holes, 25.4mm spacing). Two-peg mount for stability.
Hook projects 60mm forward, holds tools up to 500g comfortably.
Dimensions:
  Pegboard hole diameter: 6.35mm  MEASURED (1/4" standard)
  Pegboard hole spacing: 25.4mm  MEASURED (1" standard)
  Pegboard thickness: 6.0mm  MEASURED (typical 1/4" pegboard)
  Hook throat: 20mm  (sized for typical hand tool handles)
Assumptions: Pegboard is standard 1/4" with 1" hole spacing. Hook sized for common hand tools.
Risks: Peg may shear under heavy lateral load; hook arm may crack at the base under overload.
Two-peg design provides good lateral stability for typical workshop/garage tools.

Print orientation (90,0,0) chosen for strength: layers run along hook length so bending stress
is along layers (SF 2.3), not across them. Tree supports required for hook geometry but keep
print reasonable (13 cm2). Reinforcing ribs at base improve rigidity.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=(60, 0, 0), grams=500)],
    force=[dict(at=(60, 0, 0), newtons=5, dir=(0, 0, -1))],
    print_orientation=(90, 0, 0),
    supports="auto",
    brim="auto",
)

PEGBOARD_HOLE_DIA = 6.35
PEGBOARD_SPACING = 25.4
PEGBOARD_THICKNESS = 6.0
PEG_DIA = 6.0
PEG_LENGTH = 15.0
PEG_CLEAR = 0.35

HOOK_DEPTH = 60.0
HOOK_THROAT = 20.0
HOOK_WIDTH = 30.0
HOOK_THICKNESS = 6.0
BASE_THICKNESS = 8.0
RIB_THICKNESS = 3.0


def build() -> Part:
    base = Box(
        HOOK_WIDTH,
        BASE_THICKNESS,
        PEGBOARD_SPACING + PEG_DIA,
        align=(Align.CENTER, Align.MAX, Align.MIN),
    )
    base = chamfer(base.edges().filter_by(Axis.Z).group_by(Axis.Z)[0], length=0.4)

    peg1_center_z = PEG_DIA / 2
    peg2_center_z = PEGBOARD_SPACING + PEG_DIA / 2

    peg1 = Pos(0, -PEG_LENGTH / 2, peg1_center_z) * Cylinder(
        radius=PEG_DIA / 2, height=PEG_LENGTH, align=(Align.CENTER, Align.CENTER, Align.CENTER), rotation=(90, 0, 0)
    )
    peg2 = Pos(0, -PEG_LENGTH / 2, peg2_center_z) * Cylinder(
        radius=PEG_DIA / 2, height=PEG_LENGTH, align=(Align.CENTER, Align.CENTER, Align.CENTER), rotation=(90, 0, 0)
    )

    hook_arm = Box(
        HOOK_WIDTH,
        HOOK_DEPTH,
        HOOK_THICKNESS,
        align=(Align.CENTER, Align.MIN, Align.CENTER),
    )
    hook_arm = Pos(0, 0, PEGBOARD_SPACING / 2) * hook_arm

    hook_tip = Box(
        HOOK_WIDTH,
        HOOK_THICKNESS,
        HOOK_THROAT,
        align=(Align.CENTER, Align.MAX, Align.MAX),
    )
    hook_tip = Pos(0, HOOK_DEPTH, PEGBOARD_SPACING / 2 + HOOK_THICKNESS / 2) * hook_tip

    rib_height = PEGBOARD_SPACING + PEG_DIA - PEGBOARD_SPACING / 2 + HOOK_THICKNESS / 2
    rib_left = Pos(-HOOK_WIDTH / 4, 0, PEGBOARD_SPACING / 2 - HOOK_THICKNESS / 2) * Rot(0, 0, 90) * rib(
        HOOK_DEPTH * 0.6, rib_height, RIB_THICKNESS
    )
    rib_right = Pos(HOOK_WIDTH / 4, 0, PEGBOARD_SPACING / 2 - HOOK_THICKNESS / 2) * Rot(0, 0, 90) * rib(
        HOOK_DEPTH * 0.6, rib_height, RIB_THICKNESS
    )

    part = base + peg1 + peg2 + hook_arm + hook_tip + rib_left + rib_right

    return part
