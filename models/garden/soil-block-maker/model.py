"""soil-block-maker: hand press that forms 32 mm seed-starting soil blocks (sleeve + captive ejector).

Function: push the open sleeve into a 4-5 cm deep layer of wet seed compost (the mix lifts the plunger
  until its cone seats under the top lip), twist, lift, then hook two fingers under the flanges and
  push the thumb bar: the plunger ejects one free-standing 32 x 32 x 30 mm block with a seed dimple on
  top. Seedlings grow in the bare block (roots air-prune), so no pots or cell trays are needed.
  Why print: passes (b) + (c) - a hand soil blocker retails at roughly EUR 20-35 (estimate, not looked
  up) against about EUR 0.5 of filament, and the one tool then makes an unlimited number of blocks
  that replace bought seed trays / pots.
Environment: garden shed / potting bench, wet compost, cold water rinse, no heat, little UV, no food
  contact -> PETG (docs/materials.md "Outdoors / UV / rain": PETG; PLA embrittles when kept damp).
Loads: static hand forces only. Pressing in: up to ~150 N with both thumbs on the two flanges (or the
  hand wrapped round the sleeve under them), reacted by the plunger cone on the 45 deg lip seat.
  Ejecting: <= ~30 N thumb on the bar against <= ~15 N per finger flange. A few hundred cycles per
  season. Parts are placed in PRINT pose, so force= is not declared (see Assumptions); hand-calc:
  flange 75 N x 7 mm over 36 x 3.0 mm = 10 MPa, lip seat 75 N x 6 mm over 26 x 3.0 mm = 12 MPa
  (PETG ~50, both along the layers).
Mechanism: plain sliding piston, square so it cannot rotate in the sleeve, loose fit (grit tolerant),
  no springs. Captive by a bayonet: the thumb bar (24.6 x 18.6) passes the lip slot (20 x 26) only when
  the plunger is turned 90 deg, and that is only possible at full down-stroke, where the plate hangs
  8 mm below the rim, outside the square bore. In working orientation the bar spans the slot and is
  the down-stop, so the plunger stays in the tool between blocks.

Dimensions (no external mating object: every fit is between the two parts of this model):
  block width BLOCK 32.0 / height BLOCK_H 30.0        MEASURED (free design choice, mates with nothing)
  sleeve wall WALL 2.0, inner corner radius 3.0        MEASURED (design choice, CLAUDE.md structural min)
  plate-to-sleeve gap PLATE_CLEAR 0.4 per side         MEASURED (cadlib FIT["loose"], own parts only)
  lip slot SLOT_W 20.0 x SLOT_L 26.0                   MEASURED (design choice)
  thumb bar PAD_L 24.6 x PAD_W 18.6                    MEASURED (slot - 0.7 per side; holds 2.3 per side)
  stem STEM 12.0 square in the slot                    MEASURED (design choice, >= 4.0 per side free)
  down-stroke past the rim OVERTRAVEL 8.0              MEASURED (design choice, frees the plate to turn)
  seed dimple 10 -> 4 dia, 6 deep                      MEASURED (design choice)
  Nothing here is guessed from a product, photo or memory.
Assumptions: 32 x 30 mm block chosen (not 40-50 mm) to keep the first print under 60 min / 40 g; BLOCK
  and BLOCK_H are one-line edits. The two parts are returned in PRINT pose (both upside down relative
  to use: flange plate and thumb bar on the bed, zero supports, brim on for the tall plunger) because
  a list is sliced as placed; the in-use stack-up is checked by the asserts under the parameters
  instead of mates=. Assembly: feed the plunger in from the rim with the bar ALONG the slot, push the
  bar through, turn 90 deg, pull up. Rinse the same way in reverse.
Risks: (1) mix too dry or too coarse -> blocks crumble on ejection (process, not part: use sieved
  compost wetter than feels right; found on the first block). (2) grit wedges in the 0.4 mm gap and
  the plunger sticks -> rinse; if it happens every few blocks raise PLATE_CLEAR to 0.6. (3) the bore
  has no draft and the layer lines run across the ejection direction, the plate face is a printed top
  surface: wet mix may cling -> dip the tool in water between blocks. (4) the plate is thin and the
  stem runs free in the slot, so the plunger can cock a few degrees mid-stroke (slanted top, dimple
  off centre); it is squared only at both ends of the stroke (cone seat / bar on the lip). (5) the
  45 deg cone underside prints rough and compost can drop through the slot onto the seat: block
  height varies by ~0.5 mm, and after hard pressing the cone may stick in the seat (45 deg is not
  self-locking, a tap on the bar frees it). (6) pushed past flush the plate leaves the bore and must
  find it again on the next press (the cone leads it in); turned 90 deg there it drops out by design.
  (7) the plunger is a 56 mm tall print on a 25 x 19 mm foot: brim is on; if it still wobbles loose,
  print it alone. (8) sleeve rim chips if pushed onto stones.
Accept: (a) the bar passes the slot only with the plunger turned 90 deg at full down-stroke; turned
  back, the tool can be shaken upside down and by the sleeve without the plunger coming out.
  (b) clean and dry, the plunger slides its full travel under its own weight and re-enters the bore
  from the down-stop without help. (c) in wet seed compost it ejects 10 blocks in a row, each standing
  on its own with a dimple, without taking the tool apart. (d) no cracks or whitening at the flange
  roots or the lip after 50 blocks pressed in with both thumbs.
"""

from build123d import *

from cadlib import *

# Coordinates: PRINT pose (see Assumptions). In use both parts are flipped 180 deg about X.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,             # hand tool
    loads=[],
    force=[],                   # parts are in print pose; hand-calc in the docstring
    print_orientation=(0, 0, 0),  # already placed bed-side down: flange plate / thumb bar on the bed
    supports="off",
    brim="on",                  # tall plunger on a small foot
)

# Parameters
BLOCK = 32.0          # soil block width = sleeve inner width
BLOCK_H = 30.0        # soil block height = working travel
WALL = 2.0            # sleeve wall
CORNER_R = 3.0        # sleeve inner corner radius
RIM_CHAMFER = 1.0     # outer chamfer on the cutting rim (leaves WALL - RIM_CHAMFER land)

PLATE_CLEAR = 0.4     # plunger plate to sleeve, per side
PLATE_T = 2.4         # plunger plate thickness
STEM = 12.0           # square stem
STEM_R = 2.0          # stem corner radius
OVERTRAVEL = 8.0      # plate face below the rim at the down-stop (plate must leave the bore to turn)

LIP_T = 3.0           # top lip / finger flange thickness
SLOT_W = 20.0         # lip slot, narrow side (X, towards the flanges): cone seats on these edges
SLOT_L = 26.0         # lip slot, long side (Y)
SLOT_R = 1.0
SEAT_CHAMFER = 2.0    # 45 deg seat on the inside of the lip
FLANGE_W = 13.0       # finger flange overhang per side
ROOT = 2.5            # 45 deg root strip under each flange
BED_CHAMFER = 0.4     # elephant-foot chamfer on bed edges

PAD_SLOT_CLEAR = 0.7  # thumb bar to slot, per side, when passing
PAD_T = 3.0
PAD_R = 5.0

DIMPLE_D = 10.0       # seed dimple former, base diameter
DIMPLE_TIP_D = 4.0
DIMPLE_H = 6.0

PRINT_GAP = 10.0      # gap between the two parts on the bed (room for both brims)

# Derived (in-use stack-up, z=0 at the sleeve rim)
PLATE = BLOCK - 2 * PLATE_CLEAR                             # 31.2
CONE_H = (PLATE - STEM) / 2                                 # 45 deg flare, 9.6
SEAT_RISE = (PLATE - SLOT_W - 2 * SEAT_CHAMFER) / 2         # plate top to lip underside when seated, 3.6
BODY_H = BLOCK_H + PLATE_T + SEAT_RISE + LIP_T              # 39.0
OUTER = BLOCK + 2 * WALL                                    # 36.0
PLUNGER_L = BODY_H + OVERTRAVEL                             # plate face to bar underside, 47.0
PAD_L = SLOT_L - 2 * PAD_SLOT_CLEAR                         # 24.6
PAD_W = SLOT_W - 2 * PAD_SLOT_CLEAR                         # 18.6

assert (PAD_L - SLOT_W) / 2 >= 2.0, "thumb bar must overlap the lip by >= 2 mm per side"
assert SEAT_RISE >= 0.8 and SEAT_CHAMFER <= LIP_T - 0.8, "cone must seat on the lip chamfer"
assert SLOT_L + 2 * SEAT_CHAMFER <= BLOCK and SLOT_W + 6 <= BLOCK, "lip land too small"
assert STEM * 1.4143 + 1.0 <= SLOT_W, "stem must turn in the slot"
assert (PLATE - 2 * (OVERTRAVEL - PLATE_T)) * 1.4143 <= BLOCK - 1.0, "cone must turn in the bore at the down-stop"
assert PLUNGER_L - PLATE_T - CONE_H >= 10, "stem too short"


def _rr(size_x, size_y, r, z):
    return Plane.XY.offset(z) * RectangleRounded(size_x, size_y, r)


def body_in_use() -> Part:
    """Sleeve, rim on z=0, slotted lip + finger flanges (+-X) on top."""
    r_out = CORNER_R + WALL
    z_lip = BODY_H - LIP_T
    flange_l = OUTER + 2 * FLANGE_W
    sleeve = loft([_rr(OUTER - 2 * RIM_CHAMFER, OUTER - 2 * RIM_CHAMFER, r_out - RIM_CHAMFER, 0),
                   _rr(OUTER, OUTER, r_out, RIM_CHAMFER)])
    sleeve += extrude(_rr(OUTER, OUTER, r_out, RIM_CHAMFER), BODY_H - RIM_CHAMFER)
    flange = extrude(_rr(flange_l, OUTER, r_out, z_lip), LIP_T - BED_CHAMFER)
    flange += loft([_rr(flange_l, OUTER, r_out, BODY_H - BED_CHAMFER),
                    _rr(flange_l - 2 * BED_CHAMFER, OUTER - 2 * BED_CHAMFER, r_out - BED_CHAMFER, BODY_H)])
    o = OUTER / 2
    root = extrude(Plane.XZ * Polygon((o - 0.5, z_lip - ROOT), (o, z_lip - ROOT), (o + ROOT, z_lip),
                                      (o + ROOT, z_lip + 0.5), (o - 0.5, z_lip + 0.5), align=None),
                   OUTER / 2 - r_out, both=True)
    roots = root + mirror(root, about=Plane.YZ)
    cavity = extrude(_rr(BLOCK, BLOCK, CORNER_R, 0), z_lip)
    slot_cut = extrude(_rr(SLOT_W, SLOT_L, SLOT_R, z_lip - 1), LIP_T + 2)
    seat = loft([_rr(SLOT_W + 2 * SEAT_CHAMFER, SLOT_L + 2 * SEAT_CHAMFER, SLOT_R + SEAT_CHAMFER, z_lip),
                 _rr(SLOT_W, SLOT_L, SLOT_R, z_lip + SEAT_CHAMFER)])
    return sleeve + flange + roots - cavity - slot_cut - seat


def plunger_in_use() -> Part:
    """Ejector in working orientation: plate face on z=0 (dimple former below), thumb bar (long in X) on top."""
    plate_r = CORNER_R - PLATE_CLEAR
    plate = extrude(_rr(PLATE, PLATE, plate_r, 0), PLATE_T)
    cone = loft([_rr(PLATE, PLATE, plate_r, PLATE_T), _rr(STEM, STEM, STEM_R, PLATE_T + CONE_H)])
    stem = extrude(_rr(STEM, STEM, STEM_R, PLATE_T), PLUNGER_L - PLATE_T)
    pad = extrude(_rr(PAD_L, PAD_W, PAD_R, PLUNGER_L), PAD_T)
    pad = chamfer(pad.edges().group_by(Axis.Z)[-1], BED_CHAMFER)
    dimple = Cone(DIMPLE_TIP_D / 2, DIMPLE_D / 2, DIMPLE_H,
                  align=(Align.CENTER, Align.CENTER, Align.MAX))
    return plate + cone + stem + pad + dimple


def build() -> list:
    body = Pos(0, 0, BODY_H) * Rot(180, 0, 0) * body_in_use()
    plunger_x = OUTER / 2 + FLANGE_W + PRINT_GAP + PLATE / 2
    plunger = Pos(plunger_x, 0, PLUNGER_L + PAD_T) * Rot(180, 0, 0) * plunger_in_use()
    return [body, plunger]
