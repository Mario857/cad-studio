"""rebar-spacer-mold: bottomless gang mold that casts 4 mortar cover spacers ("dobies") + saddle stamp.

Function: casts the small mortar blocks that hold rebar / mesh off the formwork so the steel gets its
  concrete cover in small precast and in-situ elements (wall caps, lintels, sills, small slabs).
  Use: stand the frame wide side down on an oiled board or plastic sheet, fill with stiff plastic 1:3
  mortar (not pourable), strike off flush with the rim. Press the stamp into each cavity until its plate
  sits on the rim (squeezed-up mortar rises in the open strips beside the plate), strike off again.
  Push a tie-wire hairpin into the two shoulders beside the groove, legs max 15 mm deep (so the wire
  never reaches the formwork face). Next day lift the frame and thumb the blocks out through the wide side.
  Block = truncated pyramid, wide face on the formwork, bar on the small face.
  Two covers per block: bar ALONG the saddle groove = COVER - SADDLE (20), bar ACROSS the groove on the
  shoulders, or unstamped flat top = COVER (25). Other covers: edit COVER, valid 20-35 only (TOP is fixed:
  taller blocks get tippy, lower ones leave too little mortar under the saddle); lug undersides are
  engraved with both values.
Why print: passes (c), a mold printed once that turns leftover mortar into any number of spacers in the
  same material as the element (no plastic left in the concrete). Output is 4 blocks per frame per day,
  so cast a few days ahead or print two frames (N_CAV = 5 is a one-line edit: est. 32 g / 60 min). Bought alternative: fibre-concrete spacers in trade bags
  of 100-250 (est. 15-30 EUR, not looked up) or plastic chairs (est. 5-10 EUR / 100, not looked up).
Environment: outdoors/garage, wet alkaline mortar, abrasion from sand, release oil, rinsed with water.
Material: PETG (docs/materials.md: tougher, wet/outdoor OK, flexes instead of cracking when blocks are
  pushed out; PLA would embrittle). Standard quality.
Loads: static only. Hand lift-off ~15 N per lug (declared in META force). Wet mortar head is 25 mm:
  negligible. Cycles: tens to hundreds of casts.
Mechanism: none (no moving parts). Release = 6 deg draft + open both ends + release oil.

Dimensions (no dimension mates with a bought object; all are design values or standards):
  COVER 25.0 frame height = block height = cover with the bar on the flat    MEASURED (design value; nominal
        covers are specified in 5 mm steps)
  SADDLE 5.0 groove depth pressed by the stamp -> cover 20 with bar seated   MEASURED (design value)
  SADDLE_R 6.5 groove radius: seats rebar 6/8/10/12 mm on its bottom          MEASURED (EN 10080 bar sizes)
  TOP 22.0 cavity at the rim (small face of block), DRAFT_DEG 6 -> 27.3 at the board   MEASURED (design value)
  The two cavity walls at the groove ends are vertical over the top SADDLE mm (23.05 apart), so the stamp
        ridge wipes them over the full groove depth and the groove runs out clean at both ends.
  WALL 1.6 side walls (4 perimeters), END_WALL 3.0 under the lugs, dividers 1.6 at the board -> 6.9 at the
        rim                                                                  MEASURED (design value)
  STAMP_CLEAR 0.3 per end: stamp ridge 22.45 long between the 23.05 vertical walls   MEASURED (printed-to-
        printed, both parts in this model; loose by intent, the ridge only has to drop in)
  Stamp plate 14 wide over the 22 wide opening: 4 mm open strip each side for displaced mortar.
  Lugs 16 x 26.3 x 6.6 with two gussets each; undersides engraved "25" and "S20" (S = bar in saddle).
  Cavity rim edges are left sharp on purpose (a bed chamfer there would cast a lip that locks the block);
        elephant foot only narrows the rim, which is the harmless direction.

Assumptions: mortar is mixed stiff-plastic; the frame is used on a flat board. Tie wire (1.2-1.6 mm
  annealed) is the user's. One frame = one COVER value. Not for footings cast against soil (40+ mm cover).
Print: flipped (rim and lugs on the bed), no supports. The stamp is modelled beside the frame at print
  height (its plate top level with the rim), not at its in-use height.
Risks:
  - Blocks stick if the frame is not oiled or the mix is too wet: layer lines key into the mortar. Found on
    the first demould; fix = oil / stiffer mix / leave 24 h and push the blocks through from the rim side.
  - A frame glued down by slurry needs far more than 15 N: do NOT haul on the lugs or lever a block out
    sideways (lug root / 1.6 mm side wall cracks across layers). Twist the frame flat on the board to break
    the seal, then push each block through. Review asked for a 50 N lug case: not met, stated here instead.
  - Slurry creeps under the frame on an uneven board -> thin flash on the wide face (cosmetic, rub off).
  - Lifting the frame off fresh mortar (same-day demould) drags blocks up with it: not supported.
  - Sand grains can jam the stamp's 0.3 mm end gap: rinse the stamp between cavities.
  - Tie wire pushed deeper than 15 mm reaches the formwork face and rusts through on the visible side.
  - Cover accuracy depends on striking off flush; a proud block gives more cover, never less.
Accept:
  1. Frame sits flat on a board without rocking; the stamp ridge drops into every cavity and its plate
     seats on the rim; same again in a filled cavity after re-striking.
  2. Frame height measures 25.0 +- 0.3 mm with calipers.
  3. After 24 h, all 4 blocks push out by thumb with no cracked wall and no broken block corners.
  4. A cast block measures 25 +- 1 mm high; the groove is open at both ends; an 8 or 10 mm bar lies in it
     without rolling off and its underside is 20 +- 1 mm above the table.
  5. Frame survives 10 casts with no crack at the lug roots.
"""

import math

from build123d import *

from cadlib import *

# Parameters
COVER = 25.0        # frame height = block height = cover with the bar on the flat (valid 20..35)
SADDLE = 5.0        # saddle depth pressed by the stamp (cover with bar in saddle = COVER - SADDLE)
SADDLE_R = 6.5      # saddle radius: 6..12 mm bars sit on the groove bottom
N_CAV = 4           # cavities in a row along X (4 keeps the first print well under 60 min)
TOP = 22.0          # cavity at the rim along X (small face of the block)
DRAFT_DEG = 6.0     # per side
WALL = 1.6          # side walls, and divider thickness at the board
END_WALL = 3.0      # end walls (carry the lugs)
R_CAV = 3.0         # cavity corner radius
LUG_L = 16.0        # lifting lug length beyond the end wall
LUG_T = 6.6         # thick enough that one lug alone can lever the whole frame (strength SF >= 3)
GUSSET_T = 2.4
GUSSET_H = 14.0
GUSSET_Y = 9.5      # gusset offset each side of the centreline (labels sit between them)
STAMP_W = 14.0      # stamp plate, across the ridge (narrower than TOP: mortar escapes beside it)
STAMP_L = 38.0      # stamp plate, along the ridge (overhangs the rim both sides for grip)
STAMP_T = 3.0
STAMP_CLEAR = 0.3   # per end, ridge between the vertical groove-end walls
PART_GAP = 6.0      # frame to stamp on the bed
TEXT_H = 7.0
EDGE_CH = 0.4       # elephant-foot chamfer on the outer bed-side edges (not on the cavity rims)

_T = math.tan(math.radians(DRAFT_DEG))
BOT = TOP + 2 * COVER * _T              # cavity at the board
SAD_Y = TOP + 2 * SADDLE * _T           # cavity along Y over the top SADDLE mm (vertical groove-end walls)
PITCH = BOT + WALL
SPAN = (N_CAV - 1) * PITCH
LEN_TOP, WID_TOP = SPAN + TOP + 2 * END_WALL, SAD_Y + 2 * WALL
LEN_BOT, WID_BOT = SPAN + BOT + 2 * END_WALL, BOT + 2 * WALL
LUG_X = LEN_TOP / 2 + LUG_L / 2

# Coordinates = in-use orientation: board at z=0, rim at z=COVER. Printed flipped (rim on the bed).
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    # hand lift-off: 15 N up on each lug. The check's beam estimate treats each force as a cantilever over
    # the whole part (conservative: really the two lifts are balanced by block friction in between).
    force=[
        dict(at=(LUG_X, 0, COVER), newtons=15, dir=(0, 0, 1)),
        dict(at=(-LUG_X, 0, COVER), newtons=15, dir=(0, 0, 1)),
    ],
    print_orientation=(180, 0, 0),
    supports="off",
    brim="auto",
)


def _frustum(l0, w0, l1, w1, r, z0, z1):
    return loft([
        Plane.XY.offset(z0) * RectangleRounded(l0, w0, r),
        Plane.XY.offset(z1) * RectangleRounded(l1, w1, r),
    ])


def _gusset():
    zl = COVER - LUG_T
    xw = LEN_TOP / 2 + (LUG_T + GUSSET_H) * _T   # outer wall face at the gusset toe
    pts = [
        (LEN_TOP / 2 - 0.8, zl + 1),
        (LEN_TOP / 2 + LUG_L - 3, zl + 1),
        (LEN_TOP / 2 + LUG_L - 3, zl),
        (xw + 0.3, zl - GUSSET_H),
        (xw - 0.8, zl - GUSSET_H),
    ]
    return extrude(Plane.XZ * Polygon(*pts, align=None), GUSSET_T / 2, both=True)


def _frame():
    body = _frustum(LEN_BOT, WID_BOT, LEN_TOP, WID_TOP, R_CAV + WALL, 0, COVER)
    lug_len = LUG_L + END_WALL
    for s in (-1, 1):
        lug = extrude(RectangleRounded(lug_len, WID_TOP, 4), LUG_T)
        body += Pos(s * (LEN_TOP / 2 + LUG_L - lug_len / 2), 0, COVER - LUG_T) * lug
    g = _gusset()
    for y in (-GUSSET_Y, GUSSET_Y):
        body += Pos(0, y, 0) * g
        body += Pos(0, y, 0) * mirror(g, about=Plane.YZ)
    # outer rim edges only: the cavity rims stay sharp (a chamfer there would cast a locking lip)
    body = chamfer(body.edges().group_by(Axis.Z)[-1], EDGE_CH)
    for i in range(N_CAV):
        x = -SPAN / 2 + i * PITCH
        # drafted cavity, open top and bottom (cutter overshoots 1 mm each end)
        cav = _frustum(BOT + 2 * _T, BOT + 2 * _T, TOP - 2 * _T, TOP - 2 * _T, R_CAV, -1, COVER + 1)
        body -= Pos(x, 0, 0) * cav
        # groove-end (Y) walls vertical over the top SADDLE mm so the stamp wipes them clean
        relief = extrude(RectangleRounded(TOP - 0.2, SAD_Y, R_CAV), SADDLE + 1)
        body -= Pos(x, 0, COVER - SADDLE) * relief
    # labels on the lug undersides (print-top face: no engraved ceilings on the bed), readable from below
    for s, txt in ((1, f"{COVER:g}"), (-1, f"S{COVER - SADDLE:g}")):
        lab = Rot(0, 0, 90) * (Rot(180, 0, 0) * label(txt, size=TEXT_H))
        body -= Pos(s * (LUG_X + 0.3), 0, COVER - LUG_T + 0.6) * lab
    return body


def _stamp():
    zb = COVER - STAMP_T                      # plate underside (print layout: plate top level with the rim)
    plate = Pos(0, 0, zb) * extrude(RectangleRounded(STAMP_W, STAMP_L, 3), STAMP_T)
    plate = chamfer(plate.edges().group_by(Axis.Z)[-1], EDGE_CH)
    ridge_len = SAD_Y - 2 * STAMP_CLEAR
    cyl = Pos(0, 0, zb - SADDLE + SADDLE_R) * (Rot(90, 0, 0) * Cylinder(SADDLE_R, ridge_len))
    keep = Pos(0, 0, zb - SADDLE) * Box(2 * SADDLE_R + 2, ridge_len + 2, SADDLE + 0.5, align=ON_BED)
    stamp = plate + (cyl & keep)
    y = -(WID_BOT / 2 + PART_GAP + STAMP_W / 2)
    return Pos(0, y, 0) * (Rot(0, 0, 90) * stamp)


def build():
    return [_frame(), _stamp()]
