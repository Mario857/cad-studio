"""socket-box-jig: flat 3-gang marking template and setting jig for round flush-mount boxes (71 mm pitch).

Function:
  1) Marking template: hold the bar level on the wall, mark 1-3 box centres through the marking
     holes (or align the edge V notches to a pencil line) so the 68 mm core holes line up at the
     standard combination spacing.
  2) Setting jig: screw the bar onto 2-3 boxes with the boxes' own device screws. The bar bridges
     the holes, rests flat on the wall surface and holds the boxes level, flush with the wall and
     exactly spaced while the plaster/gypsum sets. A spirit level sits on the straight top edge.
  Positioning aid only: wiring and box installation must follow the local electrical rules and
  be done with the circuit dead.

Environment:
  Building site, indoors. Wet gypsum/plaster, dust, hand tools. Short use per job, reused often.

Material:
  PETG: tolerates wet gypsum/plaster and site handling better than PLA, tough around the slots.

Loads:
  No meaningful load: the weight of 2-3 empty boxes plus hand-tight device screws.
  No META force/loads on purpose (nothing to audit for strength).

Mechanism:
  Flat bar, bed face (z=0) against the wall. Device screws pass through loose stadium slots
  (long axis along the bar) into the screw domes of each box; the screw heads clamp the box rim
  against the bar. One pin hole per end fixes the bar to the wall temporarily (nail / screw).

Dimensions:
  box pitch 71.0  STANDARD DIN 49073 (user confirmed the box type)
  device screw spacing 60.0  STANDARD DIN 49073
  core hole diameter 68.0  MEASURED (user; reference only, not modelled)
  distance between outer marking holes 142.0  DESIGN (= 2 x pitch, fixed by this file)
  slot width 4.5 nominal  DESIGN (M4 clearance hole; cutter drawn 4.7 for print shrink)
  slot length overall 6.5  DESIGN (fixed by this file)
  device screw: thread about 3.2, head about 6  UNVERIFIED (from memory, no box at hand; only the clamping
    job depends on it, marking does not. Not gated behind a separate fit gauge because this 19 g jig is
    itself the cheapest gauge: do the one-box Accept test before plastering; fallback = M4 washers)
  slot centres x = -101, -41, -30, +30, +41, +101 at y = 0  DESIGN (= box centre +/- 30.0)
  web between neighbouring slots (30 / 41) 4.5  DESIGN (fixed by this file)
  marking hole 4.0 nominal  DESIGN (fixed by this file; drawn 4.2 for print shrink)
  marking hole centres x = -71, 0, +71 at y = 0  DESIGN (= pitch)
  V notch depth 2.0, 90 deg, 4.0 wide at the edge, both long edges  DESIGN (fixed by this file)
  wall pin hole 4.5 nominal  DESIGN (fixed by this file; drawn 4.7 for print shrink)
  wall pin hole centres x = -110, +110 at y = 0  DESIGN (fixed by this file)
  bar length 232.0  DESIGN (fixed by this file)
  bar width 30.0  DESIGN (fixed by this file)
  bar thickness 4.0  DESIGN (fixed by this file)
  corner radius 4.0  DESIGN (fixed by this file)
  bottom edge chamfer 0.4  DESIGN (fixed by this file)
  label "71" about 5.6 tall, 0.6 deep, top face at x = +56  DESIGN (fixed by this file)

Assumptions:
  Boxes are round German-style flush-mount boxes for a 68 mm core hole with two device screws on
  the horizontal centre line (3 o'clock / 9 o'clock) when combined side by side.
  The device screws are thinner than the 4.5 slot and their heads are wider than the slot. This
  was not checked against a real screw: if a head sinks into a slot, put an M4 washer under it.
  The device screws are long enough to pass the 4.0 bar and still bite into the box domes.
  Bar is 232 long (brief said about 226) and the pin holes sit at +/-110 (brief: about 108) so
  that 3.4 mm of material stays between each pin hole and the outer slot and 3.6 mm to the end.
  Hole bottom edges are not chamfered; first-layer squish may narrow them slightly (fit is loose).

Risks:
  Boxes from a maker that deviates from the standard pitch or screw spacing: screws do not line
  up with a slot pair. Found out with the one-box test in Accept before any plaster is mixed.
  Bar flexes between screws or the screws are tightened unevenly: boxes sit proud or recessed.
  Found out by laying a straight edge across the box rims before the plaster sets.
  PETG warp on the 232 mm flat footprint: bar is bowed, boxes follow the bow. Found out by laying
  the printed bar on a flat table (rocking / gap) before first use.
  Screw head smaller than the slot width: box is not clamped. Found out when a head pulls through.

Accept:
  Measure 142.0 +/-0.3 mm between the centres of the two outer marking holes.
  Hold the jig on one real box: both device screws pass through a slot pair and start in the box.
  Bar lies flat on a table: gap under the bar <= 0.5 mm anywhere, no rocking.
  Device screw heads bear on the bar and do not sink into the slots (otherwise add washers).
  A pencil tip reaches the wall through each marking hole and each V notch.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation as a marking template lying on a table: Z up, wall face at z=0.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
)

# Parameters (mm)
BAR_L = 232.0
BAR_W = 30.0
BAR_T = 4.0
CORNER_R = 4.0
BOTTOM_CHAMFER = 0.4

PITCH = 71.0            # box centre to box centre (DIN 49073)
SCREW_SPACING = 60.0    # device screw centre to centre on one box
GANGS = 3

SLOT_W = METRIC["M4"]["clear"]  # 4.5 nominal; slot() adds the print compensation
SLOT_L = 6.5            # overall, long axis X
MARK_D = 4.0            # pencil / pilot marking hole
PIN_D = 4.5             # temporary wall pin hole
PIN_X = 110.0           # +/- from the middle
NOTCH_DEPTH = 2.0       # 90 deg V notch in both long edges

LABEL_TEXT = "71"
LABEL_SIZE = 8.0        # font size -> about 5.6 mm tall glyphs
LABEL_DEPTH = 0.6
LABEL_X = 56.0          # between the +41 slot and the +71 marking hole

CUT = 1.0               # cutter overshoot above / below the bar


def _centres():
    return [(i - (GANGS - 1) / 2) * PITCH for i in range(GANGS)]


def _probes():
    """Every hole open, every pencil notch there, wide enough for the 3.2 mm device screw."""
    def down(kind, x, y, d, what):
        return dict(kind=kind, a=(x, y, BAR_T + 1), b=(x, y, -1), d=d, what=what)

    found = [down("hole", x, 0, PIN_D - 0.5, "wall pin") for x in (-PIN_X, PIN_X)]
    for i, cx in enumerate(_centres(), 1):
        found.append(down("hole", cx, 0, MARK_D - 0.2, f"marking hole {i}"))
        found += [down("slot", cx + sx, 0, 4.0, f"device screw, box {i}") for sx in (-SCREW_SPACING / 2, SCREW_SPACING / 2)]
        found += [down("free", cx, sy * (BAR_W / 2 - 1.0), 1.0, f"V notch, box {i}") for sy in (-1, 1)]
    return found


META["probes"] = _probes()


def _through_hole(d, x):
    return Pos(x, 0, BAR_T / 2) * Cylinder(hole_d(d) / 2, BAR_T + 2 * CUT)


def _notch(x, side):
    """V notch cutter in the long edge at y = side * BAR_W / 2, tip pointing into the bar."""
    e = 0.5  # overshoot outside the edge
    tri = Polygon(      # counter-clockwise, or extrude goes down
        (0, -NOTCH_DEPTH), (NOTCH_DEPTH + e, e), (-(NOTCH_DEPTH + e), e), align=None
    )
    solid = extrude(tri, BAR_T + 2 * CUT)
    if side < 0:
        solid = Rot(0, 0, 180) * solid
    return Pos(x, side * BAR_W / 2, -CUT) * solid


def build() -> Part:
    part = rounded_box(BAR_L, BAR_W, BAR_T, radius=CORNER_R, bottom_chamfer=BOTTOM_CHAMFER)

    cutters = []
    for cx in _centres():
        cutters.append(_through_hole(MARK_D, cx))
        cutters.append(_notch(cx, +1))
        cutters.append(_notch(cx, -1))
        for sx in (cx - SCREW_SPACING / 2, cx + SCREW_SPACING / 2):
            cutters.append(Pos(sx, 0, BAR_T + CUT) * slot(SLOT_L, SLOT_W, BAR_T + 2 * CUT))
    for px in (-PIN_X, PIN_X):
        cutters.append(_through_hole(PIN_D, px))

    # Debossed label on the top face, centred by its bounding box.
    text = label(LABEL_TEXT, size=LABEL_SIZE, depth=LABEL_DEPTH + CUT)
    bb = text.bounding_box()
    cutters.append(
        Pos(
            LABEL_X - (bb.min.X + bb.max.X) / 2,
            -(bb.min.Y + bb.max.Y) / 2,
            BAR_T - LABEL_DEPTH,
        )
        * text
    )

    for c in cutters:
        part = part - c
    return part
