"""paper-pot-maker: two-piece former + crimping base that turns newspaper strips into 40 mm seedling pots.

Function: roll a newspaper strip (about 80 x 400 mm = 3 turns) around the FORMER with its upper edge
  against the stop bead, fold the ~30 mm overhang over the former's end, then press the end hard into the
  BASE (a slight wiggle helps, no real twist needed): the cone boss in the base pushes the folds into the
  matching dimple of the former and creases them into a pot floor. Slide the pot off, fill with seed
  compost. Pot: ~40 mm bore x 50 mm tall, planted out whole (paper rots away, no root disturbance, no
  plastic pots to buy or wash).
  Why print: passes (b) worth the cost and (c) tool that multiplies value - bought wooden paper-pot makers
  cost about 10-17 EUR (estimate, not looked up) against well under 1 EUR of filament, and it is printed once
  and then makes unlimited free pots from waste paper.
Environment: indoor potting bench / windowsill seed starting, dry paper, occasional damp compost; a hand
  tool that is put away after use, no heat, UV or food-contact duty -> PLA (materials.md "indoor, light
  duty"). Do NOT store it in a closed greenhouse or car in summer (PLA softens ~55-60 C); if it must live
  there, set material="PETG" (an earlier PETG slice of nearly this geometry took 69 min / 28 g, i.e. over
  the 60 min first-print budget).
Loads: hand press about 50-100 N straight down on the former rim; a few hundred cycles per season.
  Pure axial compression: 100 N / 193 mm2 tube section = 0.5 MPa -> not strength critical.
  `force` is NOT declared in META: the audit's beam estimate treats the two side-by-side pieces as one
  beam and reports a meaningless bending stress for an axial press (tried once, removed).
Mechanism: plain press former in a loose socket; no snap, thread or fit to an outside object. The crimp is
  SELF-ADJUSTING: the bare former seats cone-on-cone on the boss (same 45 deg cone), with its flat face
  still SEAT_GAP above the socket floor. Paper of any thickness is therefore always pinched in the cone
  first; a thicker stack just makes the former sit higher. No gap has to match the paper.

Dimensions (no dimension mates with a bought or measured object; the two printed pieces only mate with
each other, cone on cone, plus loose non-functional paper room):
  former outer diameter 40.0 at the bead = pot bore MEASURED (free design choice, common small-pot size)
  former draft 0.5 on radius over the 50 mm pot zone (39.0 at the face) so the pot releases  MEASURED (choice)
  former height 70.0 (50 pot + 20 grip)            MEASURED (free design choice)
  paper stop bead at 50.0 above pressing face      MEASURED (free design choice = pot height)
  tube wall 1.6, floor 2.4 (cone shell over dimple) MEASURED (design rule: 4 perimeters)
  top rim 4.1 wide (palm comfort)                  MEASURED (design choice)
  dimple dia 18 at face, 8 deep, 45 deg cone to a dia 2 tip (no bridge)     MEASURED (design choice)
  base boss = same cone raised 0.8 (SEAT_GAP), dia 19.6 -> 7 blunt top, 6.3 tall  MEASURED (design choice)
  base socket dia 43.0 = former + 2 x 1.5 radial paper room, 7 deep         MEASURED (design choice)
  base outer dia 52, height 9.4 (2.4 mm floor), 10 grip flutes              MEASURED (design choice)
  Paper thickness is deliberately NOT a dimension of this part (see Mechanism); the 1.5 radial room and
  0.8 seat gap are clearances for it, not fits. Whether 3 turns of the user's newsprint give a floor that
  stays shut is a function risk (Risks 1), checked by Accept (c) on the first pot.
Print: quality=draft (0.24 mm) on purpose - the 70 mm tube is one small loop per layer, so time scales with
  layer count, not volume. Both pieces print side by side exactly as modelled, no supports, no brim.
Assumptions: user wants small 40 mm x 50 mm pots (sowing / pricking-out size); strips cut from ordinary
  newsprint (not glossy magazine paper, which springs open).
Risks: (1) pot floor springs open when the empty pot is lifted off (paper memory; smooth cones crease but
  do not lock): user sees it on the first pot; cure = one more turn of paper, a longer overhang, or press
  harder - in use the compost holds the floor shut anyway. (2) base turns with the former if the user
  twists: hold it by the flutes or just press straight. (3) PLA softens if left in a hot greenhouse/car.
  (4) 1.6 mm draft-layer tube can split along a layer if dropped on concrete or stood on; hand loads are
  far below that. (5) roll telescopes when pulled off by its top edge: push the pot off from the bead end
  with the thumbs instead (0.5 mm draft + bed chamfer are there to make this easy).
Accept: (a) bare former seats centred on the boss, wobble-free, with ~1.5 mm play all round in the socket;
  (b) a 80 x 400 mm newsprint strip rolls on, butts against the bead, and the finished pot slides off by hand;
  (c) pot floor stays closed when the empty pot is held upside down and tapped;
  (d) pot stands and holds damp compost without unrolling for 3+ weeks;
  (e) both pieces came off the bed with no supports and no elephant-foot lip on the former's pressing face.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Both pieces rest on z=0 and print exactly as modelled.
FORMER_X = 29.0  # former centre (base sits at -BASE_X)
BASE_X = 30.0

META = dict(
    material="PLA",
    quality="draft",  # see Print: in the docstring
    standing=True,
    loads=[],
    force=[],  # axial hand press only, see Loads: in the docstring
    print_orientation=(0, 0, 0),  # pressing face / base floor on the bed: zero supports
    supports="off",
    brim="off",
)

# --- Former (the plunger the paper is rolled on) ---
FORMER_D = 40.0      # pot bore (at the stop bead)
FORMER_H = 70.0      # total height
POT_H = 50.0         # stop bead height above pressing face = pot height
DRAFT = 0.5          # radius reduction at the pressing face (release taper over POT_H)
WALL = 1.6           # tube wall (4 perimeters)
FLOOR = 2.4          # floor / cone-shell thickness (vertical)
DIMPLE_R = 9.0       # dimple radius at the pressing face
DIMPLE_DEPTH = 8.0   # 45 deg cone -> tip radius = DIMPLE_R - DIMPLE_DEPTH (1 mm: nothing to bridge)
BEAD = 1.0           # stop bead protrusion
RIM = 2.5            # top grip rim protrusion (rim 4.1 wide with the wall)
RIM_H = 5.5          # top rim band height (incl. 45 deg underside)
BED_CHAMFER = 0.4

# --- Base (crimping socket) ---
BASE_D = 52.0
BASE_H = 9.4
SOCKET_DEPTH = 7.0
PAPER_GAP = 1.5      # radial room former <-> socket wall (paper wrap allowance, not a fit)
SEAT_GAP = 0.8       # former face <-> socket floor when the bare former sits cone-on-cone on the boss
BOSS_TOP_R = 3.5     # blunt boss top so it cannot pierce the paper
LEAD_IN = 1.5        # 45 deg lead-in chamfer at the socket mouth
FLUTES = 10
FLUTE_D = 9.0
FLUTE_DEPTH = 1.2


def _former() -> Part:
    r = FORMER_D / 2
    rb = r - DRAFT                         # radius at the pressing face
    ri = r - WALL
    tip_r = DIMPLE_R - DIMPLE_DEPTH        # dimple tip radius
    h = FORMER_H
    profile = Polygon(
        # pressing face, outside going up
        (DIMPLE_R, 0),
        (rb - BED_CHAMFER, 0),
        (rb, BED_CHAMFER),
        (r, POT_H),
        (r + BEAD, POT_H + BEAD),          # stop bead, 45 deg underside
        (r + BEAD, POT_H + BEAD + 0.8),
        (r, POT_H + 2 * BEAD + 0.8),
        (r, h - RIM_H),
        (r + RIM, h - RIM_H + RIM),        # grip rim, 45 deg underside
        (r + RIM, h - 0.8),
        (r + RIM - 0.8, h),
        (ri + 0.4, h),
        (ri, h - 0.4),
        # inside going down
        (ri, POT_H),
        (ri - DRAFT, FLOOR),
        (DIMPLE_R, FLOOR),
        (tip_r, DIMPLE_DEPTH + FLOOR),     # cone shell over the dimple
        (0, DIMPLE_DEPTH + FLOOR),
        (0, DIMPLE_DEPTH),
        (tip_r, DIMPLE_DEPTH),
        align=None,
    )
    return revolve(Plane.XZ * profile, Axis.Z, 360)


def _base() -> Part:
    r = BASE_D / 2
    rs = FORMER_D / 2 + PAPER_GAP          # socket radius
    floor = BASE_H - SOCKET_DEPTH
    boss_r0 = DIMPLE_R + SEAT_GAP          # same 45 deg cone as the dimple, raised by SEAT_GAP
    boss_r1 = BOSS_TOP_R                   # blunt flat top
    boss_h = boss_r0 - boss_r1
    profile = Polygon(
        (0, 0),
        (r - BED_CHAMFER, 0),
        (r, BED_CHAMFER),
        (r, BASE_H - 0.8),
        (r - 0.8, BASE_H),
        (rs + LEAD_IN, BASE_H),
        (rs, BASE_H - LEAD_IN),            # 45 deg lead-in
        (rs, floor),
        (boss_r0, floor),
        (boss_r1, floor + boss_h),         # crimping boss, 45 deg
        (0, floor + boss_h),
        align=None,
    )
    base = revolve(Plane.XZ * profile, Axis.Z, 360)
    # vertical grip flutes so the base can be held while pressing
    flute = Pos(r + FLUTE_D / 2 - FLUTE_DEPTH, 0, 0) * Cylinder(FLUTE_D / 2, BASE_H, align=ON_BED)
    for i in range(FLUTES):
        base -= Rot(0, 0, i * 360 / FLUTES) * flute
    return base


def build() -> list:
    return [Pos(-BASE_X, 0, 0) * _base(), Pos(FORMER_X, 0, 0) * _former()]
