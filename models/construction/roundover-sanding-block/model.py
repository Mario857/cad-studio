"""roundover-sanding-block: self-limiting hand block that sands R2 / R3 / R4 / R6 roundovers on board edges.

Function: a square bar with one 90-degree V-groove per face. The groove root is a concave quarter
  round lined with a strip of sandpaper; the two bare plastic flanks are depth stops. Stroke the block
  along a square board edge: the paper rounds the edge until both flanks land on the board faces, then
  it stops cutting. Result: the same radius on every edge of a cabinet door, shelf or frame without a
  router. The digit on the end face directly behind a groove = its radius in mm.
  Why print: passes (a) + (b) - radius sanding blocks with stop flanks are a specialist woodworking
  item (sold per radius, est. 8-15 EUR each, not in ordinary DIY shops); a plain cork block (the
  shop alternative) gives an uncontrolled, uneven radius. Four radii here for ~0.5 EUR of filament.
Environment: indoor workshop, dry, hand force only, no heat -> PLA (stiff, crisp profile, accurate
  walls). Not for a hot car or a sunny windowsill (PLA softens ~55 C).
Loads: hand pressure ~20 N across a 32 mm solid bar - not a structural part, no force= declared.
Mechanism: none (no moving parts, no fit between printed parts).

Dimensions (no mating dimension to a bought object; the block only touches a square wood edge):
  bar 32 x 32 x 80 mm, outer corners R2                      MEASURED (design choice, fits a hand)
  edge radii 2 / 3 / 4 / 6 mm                                 MEASURED (design choice; R8+ is router work)
  groove = 90 deg V, mouth half-widths 7.5 / 8 / 9 / 10.5     MEASURED (derived: >= 6 mm bare stop flank)
  board edge angle 90 deg                                     MEASURED (square edge is the use case)
  paper recess depth 0.5 = sandpaper + adhesive thickness     UNVERIFIED (not a mating dimension: the user
      picks the paper. Works for any paper + tape of 0.25-0.5 mm, which then sits flush to 0.25 shy and
      only makes the radius that much larger. Thicker paper stands proud: see Risks 2. One-line edit.)
  paper strip to cut = root arc + 2 mm blend up each flank: 7.5 / 9 / 10.5 / 14 mm wide (R2/R3/R4/R6) x 80
  elephant-foot relief on groove edges at the bed 0.4         MEASURED (repo rule)

Assumptions: paper-backed P120-P240 stuck with thin double-sided tape, or PSA paper (not cloth-backed);
  edges are square (90 deg) before sanding; printed standing on end so the groove profiles are drawn
  in XY (layer lines then run across the stroke, harmless on the bare flanks).
Risks: (1) the flanks are stops, not guides: until the radius exists the block rides on the board
  corner and can be tilted, so a careless start gives a lopsided radius - hold it level, light strokes;
  it self-corrects as the flanks close in (gap at start ~0.3 x R). (2) paper + tape thicker than 0.5 mm
  stands proud, the flanks never land and the block keeps cutting and scuffs the faces -> fingernail
  test across the recess step, use thinner paper/tape or raise T_PAPER. (3) stiff paper bridges the R2
  root -> a chamfer instead of a radius; roll the strip grit-out over a 4 mm drill shank first.
  (4) dust packs into the closed groove on resinous softwood -> tap out often, replace the strip.
  (5) a Z-seam line on a flank holds the block 0.1 mm off -> scrape it flat with a blade.
Accept:
  1. Bare block on a board edge that already has a chamfer or radius >= the groove's R: both flanks sit
     flat on the faces, no rocking, and the bed-side end shows no lip (elephant foot) lifting it.
  2. Your paper + tape in each recess sits flush with or up to 0.25 mm below the flanks, never proud.
  3. Light strokes on a 300 mm pine edge with the "3" groove until it stops cutting: uniform roundover
     that matches the R3 leaf of radius-gauge-set within +-0.5 mm; repeat once with the "6" groove.
  4. Once the flanks have landed, 10 more strokes remove no visible material and leave no scratches
     further than 3 mm from the edge.
  5. Digits 2 / 3 / 4 / 6 on the end face are readable and each sits behind its own groove.
"""

from math import sqrt

from build123d import *

from cadlib import *

# Coordinates: block standing on end (how it is stored and printed), Z up, mm. In use it is hand-held.
META = dict(
    material="PLA",
    quality="standard",
    standing=True,                 # stored standing on end; tip audit on the 32 x 32 foot
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),   # on end: groove profiles in XY, zero overhang
    supports="off",
    brim="auto",
)

# Parameters
SIDE = 32.0            # square bar side
LENGTH = 80.0          # block length (Z)
CORNER_R = 2.0         # outer corner radius
T_PAPER = 0.5          # recess depth for paper + adhesive
MARGIN = 2.0           # paper blend zone up each flank past the tangent point
FOOT_RELIEF = 0.4      # chamfer on groove edges at the bed (elephant foot)
LABEL_SIZE = 6.0
LABEL_DEPTH = 0.6
LABEL_WALL = 1.2       # plastic between a digit and the groove root
# (edge radius, mouth half-width, outward face angle deg)
GROOVES = [
    (6.0, 10.5, 270),
    (4.0, 9.0, 90),
    (3.0, 8.0, 180),
    (2.0, 7.5, 0),
]

RT2 = sqrt(2.0)


def groove_sketch(radius: float, half_open: float, grow: float = 0.0) -> Sketch:
    """Groove cross-section, local frame: sharp V apex at origin, +Y points out of the block face.

    grow > 0 pushes the whole profile that far into the plastic (used for the bed-side relief).
    """
    top = half_open + 2.0                                   # cut through the face
    centre = Pos(0, radius * RT2)

    def rounded_v(off: float) -> Sketch:
        """90 deg V with root radius, offset `off` into the plastic."""
        r = radius + off
        y_t = radius * RT2 - r / RT2                        # tangent points of the root arc
        x_top = top + off * RT2
        v = Polygon((-r / RT2, y_t), (r / RT2, y_t), (x_top, top), (-x_top, top), align=None)
        return v + centre * Circle(r)

    # paper zone: root arc + MARGIN up each flank, ended square to the flank (90 deg step, no feather edge)
    y_roof = (radius + MARGIN + grow) * RT2
    roof = Polygon((0, y_roof), (60, y_roof - 60), (-60, y_roof - 60), align=None)
    return rounded_v(grow) + (rounded_v(T_PAPER + grow) & roof)


def root_distance(radius: float, half_open: float) -> float:
    """Distance from the block axis to the deepest point of a groove (incl. paper recess)."""
    return SIDE / 2 - (half_open - radius * (RT2 - 1) + T_PAPER)


def build() -> Part:
    part = rounded_box(SIDE, SIDE, LENGTH, radius=CORNER_R, bottom_chamfer=0.4)

    for radius, half_open, angle in GROOVES:
        d = SIDE / 2 - half_open                            # apex distance from the axis
        nx, ny = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}[angle]
        place = Pos(nx * d, ny * d) * Rot(0, 0, angle - 90)
        sk = place * groove_sketch(radius, half_open)
        part -= Pos(0, 0, -1) * extrude(sk, amount=LENGTH + 2)
        # elephant-foot relief: groove 0.4 mm oversize for the first 0.4 mm at the bed
        part -= Pos(0, 0, -1) * extrude(place * groove_sketch(radius, half_open, FOOT_RELIEF), amount=1 + FOOT_RELIEF)

        # radius digit on the top end face, just inside the groove root
        half = LABEL_SIZE / 2 if ny else LABEL_SIZE * 0.32
        c = root_distance(radius, half_open) - LABEL_WALL - half
        digit = label(str(int(radius)), size=LABEL_SIZE, depth=LABEL_DEPTH + 0.01)
        part -= Pos(nx * c, ny * c, LENGTH - LABEL_DEPTH) * digit

    return part
