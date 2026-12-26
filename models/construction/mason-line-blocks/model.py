"""mason-line-blocks: pair of flip-over corner blocks that hold a bricklayer's string line on two wall corners.

Function: an L-shaped block hooks round each built-up corner (lead) of a wall; the string line runs
  between the two blocks along the wall face, 1 mm clear of it, and its own tension holds both blocks on.
  Slide each block up one course at a time and lay every brick / block / interlocking brick to the line.
  No nails or pins in fresh joints, no knots, works on any masonry unit >= 25 mm high.
Why print: passes (b) worth the cost and partly (a) availability - a pair of line blocks is ~5-8 EUR
  online (estimate) and DIY stores here rarely stock them (masons improvise with nails / line pins),
  against ~0.6 EUR of filament; the bought alternative is a plastic or hardwood pair of line blocks.
Environment: outdoors on site, wet mortar, sun for hours not years, stored indoors -> PETG (docs/materials.md
  "Outdoors / UV / rain": ASA best, PETG ok; PETG chosen: no warp on the flat L, tougher against drops).
Loads: line tension 30-80 N static; it enters at the cleat and leaves through the return leg bearing on
  the wall end 12 mm away (compression). Hand check at 80 N: cleat stem 8 x 22 mm, 6 mm arm -> 2 MPa
  bending, 0.5 MPa shear; whole pull on one horn tip (5 x 22 mm, 9 mm arm) -> 8 MPa; PETG in-plane ~45 MPa,
  so SF > 5 everywhere. META force is NOT declared: the automatic beam estimate clamps the free tip of
  the front leg (it reported its peak there, where no load flows), which is not how this block is held.
Mechanism: none moving. Line path = V-groove in the wall-side face of the front leg -> diamond hole
  through the corner -> round the T-cleat stem (3 turns, capstan friction) -> tail in the jam notch.
  The cleat pulls the line into the wall-side vertex of the diamond hole, which fixes the line at
  mid-height (Z_LINE) and LINE_OFF from the wall; the 45 deg lead-out is the same diamond swung about
  that vertex, so the line sits in a V at every turn (review fix: a flat lead-out let friction set height). The block is symmetric about mid-height: the same
  block serves the left corner and, flipped over, the right corner (build() returns 2 identical blocks).

Dimensions (the part mates with NO fixed-size object; all sizes below are free design choices):
  block height H 22, leg thickness T 12, front leg L_F 50, return leg W_R 40   free, not a fit
  line clear of wall face LINE_OFF 1.0 (usual "a line's thickness" practice)  free, not a fit
  string line accepted: any 0.8-2.0 mm (LINE_MAX 2.0; hole passes 3.6 mm, jam notch tapers 3.0 -> 0.3)
    range fit, NOT a single mating value; which line Mario owns is not known and does not matter.
  inner-corner relief R 2.5 so a chipped arris or a mortar crumb cannot hold the block off the corner.
Assumptions: builder's line <= 2.0 mm (common mason's line is 1.0-1.7 mm); wall corner is ~90 deg;
  masonry unit >= 25 mm high. Thicker cord: raise LINE_MAX (groove follows) and HOLE_D.
Risks: (1) the wraps only multiply the grip on the tail: if the tail is not wedged in the jam notch (or the
  notch printed fused / stringy) the line creeps -> it sags, seen at once; finish with a cleat hitch instead. (2) block is knocked off a corner and falls: PETG survives a drop
  on soil, a cleat horn can snap on concrete -> the block still works with a hitch round the leg.
  (3) PETG abrades on brick over months, the inner faces lose squareness -> line height drifts; check with
  the Accept test 4 each season. (4) left in a car / full summer sun it creeps under tension above ~70 C.
  (5) flip-symmetry puts the line at mid-height, so on the top course of a lead only the lower 11 mm of the
  block bears (front leg: a 7 mm strip under the groove); on a rounded arris or fresh bed joint it can roll
  -> Accept 6. (6) the line saws the PETG datum edge at every re-tension; ~1 mm of wear lets it touch the
  wall face (bows the wall, not obvious) -> Accept 4 each season, reprint for ~0.3 EUR when the gap is < 0.5.
  (7) mortar packs the groove / relief / hole: rinse before it sets.
Accept: 1. each block seats on a brick corner with both inner faces touching, no rocking.
  2. a 1-2 mm line threads through the corner hole in one push and lies in the groove with the
     block still flat on the wall face.
  3. with 3 turns + jam notch the line holds a firm pull (about 5 kg) for 10 min without slipping.
  4. line strung between the two blocks on a straight wall sits 1-2 mm off the face at both ends
     and level with the same brick arris at both ends.
  5. printed without supports; V-groove and diamond hole are clean (line slides freely).
  6. on the TOP course of a lead (nothing behind the upper half) the block stays put under the 5 kg pull.
  First print: one block is enough to run tests 1, 2, 3, 5 (28 min); print the second when they pass.
Use: thread the line once through the corner hole of both blocks (from the groove side out to the cleat);
  it stays on the blocks; spare line stays on its reel beyond the jam notch (the cleat stores only
  ~1.5 m). Hook a block on each corner (flip one over),
  line in the groove and level with the top arris of the course, pull tight, 3 turns round the cleat stem,
  tail into the jam notch.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Wall end face = plane x=0 (wall at x>0),
# wall front face = plane y=0 (wall at y>0). Printed exactly like this, flat on the bed.
# Parameters
H = 22.0            # block height
T = 12.0            # leg thickness
L_F = 50.0          # front leg length along the wall face (+x)
W_R = 40.0          # return leg length along the wall end (+y)
CORNER_R = 1.5      # plan fillet on all outline corners (hand comfort, kind to the line)
RELIEF_R = 2.5      # inner-corner relief radius
LINE_MAX = 2.0      # thickest string line accepted
LINE_NOM = 1.5      # line the height datum is centred for
LINE_OFF = 1.0      # gap between line surface and wall face
HOLE_D = 2.6        # half-diagonal of the diamond line hole (passes a 3.6 mm cord)
HOLE_FLARE = 3.0    # the 45 deg lead-out toward the cleat starts this far inside the outer face
LEAD_LEN = 8.0      # length of the lead-out cut (runs out through the outer face)
GROOVE_D = LINE_OFF + 2.42 * (LINE_MAX / 2) + 0.6    # sideways 90 deg V, self-supporting roof
Z_LINE = H / 2
CLEAT_Y = 21.0      # cleat centre along the return leg
CLEAT_STEM_W = 8.0
CLEAT_STEM_L = 6.0  # winding gap between crossbar and block
CLEAT_BAR_L = 26.0
CLEAT_BAR_T = 5.0
JAM_MOUTH = 3.0
JAM_TIP = 0.3       # closes to nothing so even a flattened 0.8 mm line wedges
JAM_DEPTH = 10.0
BED_CHAMFER = 0.4
TOP_CHAMFER = 0.6
PAIR_GAP = 8.0      # print spacing between the two identical blocks

META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="standard",
    standing=False,            # hangs on the wall corner, held by line tension
    loads=[],
    force=[],                  # see docstring Loads: beam estimate not applicable, hand-checked instead
    print_orientation=(0, 0, 0),   # flat: layers run along both legs and the cleat (load in-plane)
    supports="off",
    brim="auto",
)


def _block() -> Part:
    xs, xb = -T - CLEAT_STEM_L, -T - CLEAT_STEM_L - CLEAT_BAR_T
    outline = Polygon(
        (0, 0), (L_F, 0), (L_F, -T), (-T, -T),
        (-T, CLEAT_Y - CLEAT_STEM_W / 2), (xs, CLEAT_Y - CLEAT_STEM_W / 2),
        (xs, CLEAT_Y - CLEAT_BAR_L / 2), (xb, CLEAT_Y - CLEAT_BAR_L / 2),
        (xb, CLEAT_Y + CLEAT_BAR_L / 2), (xs, CLEAT_Y + CLEAT_BAR_L / 2),
        (xs, CLEAT_Y + CLEAT_STEM_W / 2), (-T, CLEAT_Y + CLEAT_STEM_W / 2),
        (-T, W_R), (0, W_R),
        align=None,
    )
    outline = fillet(outline.vertices(), CORNER_R)
    body = extrude(outline, H, dir=(0, 0, 1))   # dir explicit: winding must not flip it
    body = chamfer(body.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    body = chamfer(body.edges().group_by(Axis.Z)[-1], TOP_CHAMFER)

    # inner-corner relief (full height)
    body -= Pos(0, 0, -1) * Cylinder(RELIEF_R, H + 2, align=ON_BED)

    # line groove on the wall-side face of the front leg: sideways V, apex at y = -GROOVE_D
    g = GROOVE_D
    vee = Polygon((-g, Z_LINE), (0.5, Z_LINE + g + 0.5), (0.5, Z_LINE - g - 0.5), align=None)
    body -= Pos(-1, 0, 0) * extrude(Plane.YZ * vee, L_F + 2, dir=(1, 0, 0))

    # diamond line hole through the corner, along X; its wall-side vertex (y = -vy) is the line datum.
    # vy is set so the surface of a LINE_NOM line sits LINE_OFF clear of the wall face.
    vy = LINE_OFF - 0.414 * LINE_NOM / 2
    d = HOLE_D
    diamond = Polygon((-vy, Z_LINE), (-vy - d, Z_LINE + d), (-vy - 2 * d, Z_LINE), (-vy - d, Z_LINE - d), align=None)
    body -= Pos(-T - 1, 0, 0) * extrude(Plane.YZ * diamond, T + 1, dir=(1, 0, 0))
    # lead-out toward the cleat: the same diamond swung 45 deg about the datum vertex, so the line stays
    # in a V (height-defining) through both 45 deg turns and no flat roof is created
    px = -T + HOLE_FLARE
    lead = Pos(px - LEAD_LEN, 0, 0) * extrude(Plane.YZ * diamond, LEAD_LEN, dir=(1, 0, 0))
    body -= Pos(px, -vy, 0) * Rot(0, 0, -45) * Pos(-px, vy, 0) * lead

    # jam notch in the end of the return leg (line runs vertically through it)
    xm = -T / 2
    jam = Polygon(
        (xm - JAM_MOUTH / 2, W_R + 1), (xm + JAM_MOUTH / 2, W_R + 1),
        (xm + JAM_TIP / 2, W_R - JAM_DEPTH), (xm - JAM_TIP / 2, W_R - JAM_DEPTH),
        align=None,
    )
    body -= Pos(0, 0, -1) * extrude(jam, H + 2, dir=(0, 0, 1))
    return body


def build():
    step = L_F + T + CLEAT_STEM_L + CLEAT_BAR_T + PAIR_GAP
    return [_block(), Pos(step, 0, 0) * _block()]
