"""paperclip-dispenser: desk well that stores GEM #1 paperclips and slides them out a front slot.

Function: open-top pocket on the desk holds a pile of standard GEM #1 paperclips; nudge one
toward the front opening with a fingertip and slide it out. Indoor office → PLA.

Dimensions:
  GEM #1 clip length 33 mm               MEASURED (STANDARD office GEM #1 / No.1)
  GEM #1 clip width ~8 mm                MEASURED (STANDARD)
  GEM #1 wire Ø ~0.9 mm                  MEASURED (STANDARD)
  inner well 40 x 20 x 14 mm             MEASURED (chosen; loose pile, not a press fit)
  wall / floor 2.0 mm                    MEASURED (FDM ≥ 2 perimeter @ 0.4 nozzle)
  front opening 14 wide x 8 tall         MEASURED (fingertip nudge + one clip flat)
  front gable 45°                        MEASURED (support-free lintel)
  base footprint 48 x 36 mm (with feet)  MEASURED (tip stability vs yank toward slot)

Assumptions: standard GEM #1 metal paperclips (not jumbo / mini); desk is level; no lid.
Risks: GEM #1s interlock — a full pile may jam at the floor so users dig from the top (slot
still works as an exit once a clip is freed); yanking a stuck clip can slide the  light PLA
well (rubber feet / wider base mitigate); first-layer fattening can pinch a bent/coated clip
in the opening (14 mm width leaves ~6 mm spare vs an 8 mm clip). Print in-use, supports off.
Accept:
  - sits stable on the desk with ~30 clips loaded (tip ≥ 12°)
  - a fingertip can nudge a #1 clip out the front opening
  - jumbo clips cannot pass the 14 mm opening easily / are awkward
  - sealed-cavity count is 0 (open top + open front)
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 8), grams=25)],  # ~30 steel #1 clips
    force=[dict(at=(0, 12, 4), newtons=2, dir=(0, 1, 0))],  # yank toward slot
    print_orientation="auto",
    supports="off",
    brim="auto",
)

INNER_L = 40.0
INNER_W = 20.0
INNER_H = 14.0
WALL = 2.0
FLOOR = 2.0
CORNER_R = 4.0

SLOT_W = 14.0
SLOT_H = 8.0

# Wide feet under the well so a forward yank does not tip toward +Y (slot side).
FOOT_EXTRA_Y = 6.0       # each side beyond the well outer
FOOT_T = 2.0


def build() -> Part:
    outer_l = INNER_L + 2 * WALL
    outer_w = INNER_W + 2 * WALL
    outer_h = INNER_H + FLOOR

    body = rounded_box(outer_l, outer_w, outer_h, radius=CORNER_R, bottom_chamfer=0)

    # Stability feet: thin pads front (+Y, slot side) and back (−Y).
    foot_w = outer_w + 2 * FOOT_EXTRA_Y
    feet = rounded_box(outer_l, foot_w, FOOT_T, radius=CORNER_R, bottom_chamfer=0.4)
    part = body + feet

    cavity = Pos(0, 0, FLOOR) * rounded_box(
        INNER_L, INNER_W, INNER_H + 2,
        radius=max(CORNER_R - WALL, 1.0), bottom_chamfer=0,
    )
    part -= cavity

    # Front opening through the +Y wall, flush with the pocket floor — opens outside.
    front_y = outer_w / 2
    slot = Pos(0, front_y, FLOOR) * Box(
        SLOT_W, WALL + 4, SLOT_H,
        align=(Align.CENTER, Align.MAX, Align.MIN),
    )
    gable = Polygon(
        (-SLOT_W / 2, 0), (SLOT_W / 2, 0), (0, SLOT_W / 2),
        align=None,
    )
    gable_cut = (
        Pos(0, front_y, FLOOR + SLOT_H)
        * Rot(90, 0, 0)
        * extrude(gable, WALL + 4)
    )
    part -= slot + gable_cut

    return part
