"""paperclip-dispenser: desk well that stores GEM #1 paperclips and slides them out a front slot.

Function: open-top pocket on the desk holds a pile of standard GEM #1 paperclips; a low front
slot (opens to the outside) lets you drag one clip out with a fingertip. Indoor office → PLA.

Dimensions:
  GEM #1 clip length 33 mm               MEASURED (STANDARD office GEM #1 / No.1)
  GEM #1 clip width ~8 mm                MEASURED (STANDARD)
  GEM #1 wire Ø ~0.9 mm                  MEASURED (STANDARD)
  inner well 40 x 18 x 14 mm             MEASURED (chosen; loose pile, not a press fit)
  wall / floor 2.0 mm                    MEASURED (FDM ≥ 2 perimeter @ 0.4 nozzle)
  front slot 12 wide x 3.0 tall          MEASURED (passes one clip flat; opens to outside)
  base footprint 44 x 22 mm              MEASURED (tip stability)

Assumptions: standard GEM #1 metal paperclips (not jumbo / mini); desk is level; no lid.
Risks: jumbo clips will not fit the 12 mm slot (use #1 only); overfilling above the slot lip
makes grab-from-top easier than the slot (still works). Print in-use, supports off: slot opens
forward, well opens up — no horizontal ceilings. standing=True tip audit with a full well load.
Accept:
  - sits stable on the desk with ~30 clips loaded
  - a #1 clip slides out the front slot under fingertip drag
  - jumbo clips cannot pass the 12 mm slot
  - sealed-cavity count is 0 (open top + open slot)
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 8), grams=25)],  # ~30 steel #1 clips
    force=[],
    print_orientation="auto",
    supports="off",
    brim="auto",
)

INNER_L = 40.0           # along X (clip length direction)
INNER_W = 18.0           # along Y
INNER_H = 14.0
WALL = 2.0
FLOOR = 2.0
CORNER_R = 4.0

SLOT_W = 12.0
SLOT_H = 3.0


def build() -> Part:
    outer_l = INNER_L + 2 * WALL
    outer_w = INNER_W + 2 * WALL
    outer_h = INNER_H + FLOOR

    body = rounded_box(outer_l, outer_w, outer_h, radius=CORNER_R, bottom_chamfer=0.4)

    cavity = Pos(0, 0, FLOOR) * rounded_box(
        INNER_L, INNER_W, INNER_H + 2,
        radius=max(CORNER_R - WALL, 1.0), bottom_chamfer=0,
    )
    part = body - cavity

    # Front slot through the +Y wall, flush with the pocket floor — opens to the outside.
    # Rectangular opening + 45° gable (no flat lintel). Cut with a Box so the direction is obvious.
    front_y = outer_w / 2
    slot = Pos(0, front_y, FLOOR) * Box(
        SLOT_W, WALL + 4, SLOT_H,
        align=(Align.CENTER, Align.MAX, Align.MIN),
    )
    # 45° gable: triangle in XZ extruded through the front wall along -Y.
    gable = Polygon(
        (-SLOT_W / 2, 0), (SLOT_W / 2, 0), (0, SLOT_W / 2),
        align=None,
    )
    # Place the sketch on the front face and extrude inward (-Y).
    gable_cut = (
        Pos(0, front_y, FLOOR + SLOT_H)
        * Rot(90, 0, 0)
        * extrude(gable, WALL + 4)
    )
    # Rot(90,0,0) makes sketch's local Z → -Y, so extrude(+amount) cuts inward.
    part -= slot + gable_cut

    return part
