"""centre-line-gauge: pair of self-centring scribing gauges that mark the centre line of a board edge (6-100 mm).

Function: lay the bar across the edge/face of a board with one peg on each side, twist until both pegs
  touch, and pull along the board: the scribe point in the middle of the two pegs draws the exact centre
  line whatever the board thickness (dowel/domino rows, mortises, centred screw rows, grooves).
  Two bars because one span cannot cover everything: SMALL (pegs 52.5 c-c) for 6-30 mm stock, LARGE
  (pegs 140 c-c) for 25-100 mm. The numbers engraved on top are the board range in mm.
  Scribe = one ordinary pointed 3.5 mm chipboard/drywall screw (16-25 mm long) per bar, driven into the
  centre pilot from the top until the point shows 0.5-1.5 mm below the bar.
  Limits (inherent to this kind of gauge): the line stops short of each board end by about half the peg
  span x cos(twist) (~20 mm SMALL, ~45-65 mm LARGE) because a peg runs off the end: butt a scrap of the
  same thickness against the end, or finish the line with a straightedge. Stock thinner than the 14 mm
  pegs cannot lie flat on the bench while its face is gauged: clamp it in a vise or let it overhang.
Why print: passes (b) worth the cost + (c) jig: bought centre scribers/centre-line gauges cost roughly
  8-20 EUR each (estimate, not looked up) and you need two sizes; this pair is < 1 EUR of filament.
Environment: indoor workshop, dry, no heat. PETG: tougher than PLA for upright-printed pegs (dropped tool)
  and it holds a self-tapped screw without cracking. No UV/heat/food concerns.
Loads: hand force only, ~20 N sideways on a peg tip while twisting (declared in META force); thousands of
  light cycles. Print flipped (pegs up, top face on the bed) so every face that touches wood is supportless.
Mechanism: none moving. Geometry only: scribe hole is the midpoint of the two peg axes by construction,
  so uniform printer shrink/scale error cancels out (both pegs move by the same amount).

Dimensions (no part of this tool mates with an unmeasured object):
  peg span small 52.5 c-c            MEASURED-n/a: design choice (range 6-30 mm: (W + peg d) <= 0.8 * span)
  peg span large 140.0 c-c           MEASURED-n/a: design choice (range 25-100 mm, same rule)
  peg diameter 12.0, height 14.0     MEASURED-n/a: design choice (free geometry, both pegs identical;
                                     12 mm because pegs print upright and hollow, see Risks 2)
  bar 18 wide x 12 thick             MEASURED-n/a: design choice (12 mm so ~7 mm of full screw thread is
                                     engaged after the ~4 mm tapered point; review fix, was 8)
  scribe screw nominal 3.5           MEASURED: standard chipboard/drywall screw size (thread OD 3.5, core ~2.3)
  scribe pilot 2.8 modelled          MEASURED-n/a: self-tapping pilot = 0.8 x thread OD; printed vertical holes
                                     come out ~0.1-0.2 small, which only makes the thread grip tighter.
                                     >= 7 mm of plastic around it (lesson: >= 2 mm around screws).
Assumptions: user has a pointed 3.5 mm wood/chipboard/drywall screw (3.0 is too loose, 4.0 works but is
  stiff to drive). Board faces are parallel. A scribed (scratched) line is wanted, not a pencil line:
  a pencil in a hole cannot be located better than ~0.5 mm, a screw point can.
Risks: (1) screw point not concentric with its thread (cheap screws: ~0.1-0.2 mm) -> line off-centre by
  that much. Found with the flip test in Accept; the true centre is midway between the two lines. Turning
  the screw also changes depth (half a turn = ~0.8 mm), so the real fix is a better screw (drywall screws
  have the sharpest points), not re-clocking it.
  (2) a peg snaps at its root if the tool is dropped or levered: layers are horizontal there, the peg is
  2 walls + sparse infill and has no root fillet (a fillet would lift the bar off sharp-cornered boards).
  The audit's strength figure assumes a solid section loaded along the layers and is optimistic; hand
  estimate with layer adhesion ~20 MPa and the hollow section: safety factor ~4-5 at 20 N. User finds
  out immediately; reprint is ~25 g. (3) pilot thread wears after many depth adjustments -> screw
  wobbles; use a 4.0 mm screw then. (4) at the top of each range (bar almost square to the board) the
  pegs stop self-centring; switch to the other bar / stay inside the range. (5) screw set too deep
  tears the grain instead of scribing. (6) the scribe point is hidden under the 18 mm bar: start and
  stop marks have to be judged from the screw head, +-2 mm. (7) a PETG seam blob on a peg flank shifts
  the line by its height: scrape pegs smooth before the flip test.
  First print is unvalidated: to risk less, delete the LARGE bar in the slicer and print SMALL alone (~8 g).
Accept: (a) both bars lie flat on a board edge with both pegs touching the faces, no rocking.
  (b) a 3.5 mm screw self-taps into the pilot by hand screwdriver, no cracking, holds its depth and
      does not wobble when pushed sideways at the head.
  (c) flip test on an 18 mm board with SMALL and a ~45 mm board with LARGE: scribe a line, turn the gauge
      end-for-end, scribe again: the two lines are <= 0.4 mm apart (true centre is midway between them).
  (d) a peg survives firm thumb pressure sideways at its tip.
  (e) engraved ranges "6-30" / "25-100" are readable on the top face.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm: pegs hang down to z=0, bar on top, scribe screw enters from +Z.
META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[dict(at=(70.0, 0.0, 1.0), newtons=20, dir=(0, 1, 0))],  # thumb twist on a LARGE peg tip
    print_orientation=(180, 0, 0),  # top face on the bed, pegs up: zero supports, clean wood-contact faces
    supports="off",
    brim="auto",
)

# Parameters
SPAN_SMALL = 52.5      # peg centre-to-centre, small bar
SPAN_LARGE = 140.0     # peg centre-to-centre, large bar
LABEL_SMALL = "6-30"   # board range in mm
LABEL_LARGE = "25-100"
PEG_D = 12.0
PEG_H = 14.0
PEG_TIP_CHAMFER = 0.8
BAR_W = 18.0
BAR_T = 12.0
BAR_END = 10.0         # bar length beyond each peg centre
BAR_CORNER_R = 6.0
BED_CHAMFER = 0.4      # in-use top edge = bed edge when printed (elephant foot)
SLIDE_CHAMFER = 0.6    # in-use bottom edge of the bar (slides on the wood)
PILOT_D = 2.8          # self-tapping pilot for a 3.5 mm pointed screw (the scribe)
PILOT_LEAD_D = 3.8     # 45 deg lead-in on top so the screw starts square
LABEL_SIZE = 5.5
LABEL_DEPTH = 0.6
PART_GAP = 10.0        # gap between the two bars on the plate


def gauge(span: float, text: str) -> Part:
    length = span + 2 * BAR_END
    top = PEG_H + BAR_T
    bar = extrude(Plane.XY.offset(PEG_H) * RectangleRounded(length, BAR_W, BAR_CORNER_R), BAR_T)
    bar = chamfer(bar.edges().group_by(Axis.Z)[-1], BED_CHAMFER)
    bar = chamfer(bar.edges().group_by(Axis.Z)[0], SLIDE_CHAMFER)

    peg = Cylinder(PEG_D / 2, PEG_H + 1.0, align=ON_BED)  # +1 overlaps into the bar for a clean union
    peg = chamfer(peg.edges().group_by(Axis.Z)[0], PEG_TIP_CHAMFER)
    part = bar + Pos(-span / 2, 0, 0) * peg + Pos(span / 2, 0, 0) * peg

    # scribe pilot on the midpoint of the pegs + lead-in cone on top
    lead_h = (PILOT_LEAD_D - PILOT_D) / 2
    part -= Pos(0, 0, PEG_H - 1) * Cylinder(PILOT_D / 2, BAR_T + 2, align=ON_BED)
    part -= Pos(0, 0, top - lead_h) * Cone(PILOT_D / 2, PILOT_LEAD_D / 2, lead_h, align=ON_BED)

    # range label engraved in the top face, centred between the scribe lead-in and the +X peg
    lab = label(text, size=LABEL_SIZE, depth=LABEL_DEPTH + 0.01)
    lx = lab.bounding_box().center().X
    ly = lab.bounding_box().center().Y
    part -= Pos((PILOT_LEAD_D / 2 + span / 2 - PEG_D / 2) / 2 - lx, -ly, top - LABEL_DEPTH) * lab
    return part


def build() -> list[Part]:
    large = gauge(SPAN_LARGE, LABEL_LARGE)
    small = Pos(0, BAR_W + PART_GAP, 0) * gauge(SPAN_SMALL, LABEL_SMALL)
    return [large, small]
