"""wall-cap-form-coupon: cut-down corner slice (full cross-section) of a screw-down form rail for casting concrete wall caps.

Function:
  Test slice only, NOT the product. The future full-size form casts concrete wall caps (coping stones)
  300 long x 260 wide x 40 thick, upside down on a flat melamine / oiled board (the board gives the
  smooth top face). The form is two identical L-shaped rails screwed to the board in a pinwheel: each
  rail's long-leg end butts against the other rail's short leg, so the form opens by unscrewing and
  release does not depend on draft. Full size is roughly 190 g and 6-7 h of printing, which is over
  the repo gate (>= 60 min or >= 40 g, not validated), so this coupon is printed first: one short
  L corner with the real wall, flange, gussets, screw holes and chamfer strip, to be screwed to a
  board and judged by hand (see Accept) before the long rails are designed.
Environment:
  Outdoors / workshop, wet alkaline cement paste, release oil, water wash-down, repeated screw-down.
  Sits on a flat board; concrete side is +X / +Y of the inner faces, inner cavity corner at the origin.
Material:
  PETG: tolerates wet alkaline cement and outdoor use, tough at the screw holes (docs/materials.md).
Loads:
  Hydrostatic head of 40 mm wet concrete (~2400 kg/m3) is ~1 kPa at the board, ~0.5 kPa average;
  on a 300 x 40 mm wall that is ~6 N in total: negligible, so no META force/loads are declared.
  The real loads are tamping, strike-off along the top edge and screw clamping; they are not
  quantified. This coupon exists so the user can feel them by hand.
Mechanism:
  Rigid L rail clamped to the board by wood screws through an outside base flange; outside
  triangular gussets hold the wall square; an inside 6 x 6 mm 45 deg strip moulds the bevelled top
  edge of the cap. Strips meet in a mitre at the inner corner and end in a 45 deg plan-view mitre at
  the free leg ends (where the next rail's strip meets them at 90 deg in the full form).
  Prints standing as used (flange on the bed), no supports: vertical walls, 45 deg strip, sloped ribs.
Dimensions:
  leg 1 length along X (inner face, from inner corner) 70.0  MEASURED (design, coupon only)
  leg 2 length along Y (inner face, from inner corner) 50.0  MEASURED (design, coupon only)
  wall thickness 2.4  MEASURED (design)
  wall height above board 40.0  MEASURED (design, = cap thickness, top edge = strike-off level)
  flange width outside the wall 14.0  MEASURED (design)
  flange thickness 3.0  MEASURED (design)
  flange outer corner radius 6.0  MEASURED (design)
  flange bottom chamfer 0.4  MEASURED (design, repo elephant-foot rule)
  screw hole diameter 4.5  MEASURED (standard M4 clearance, cadlib METRIC table)
  screw hole offset from wall outer face 7.0  MEASURED (design, flange centre line)
  screw hole positions leg 1 at x = 15.0 and x = 58.0, leg 2 at y = 38.0  MEASURED (design)
  gusset reach on flange 12.0  MEASURED (design)
  gusset height above flange top 30.0  MEASURED (design)
  gusset thickness 2.4  MEASURED (design)
  gusset positions leg 1 at x = 36.5 and x = 68.8, leg 2 at y = 20.0  MEASURED (design)
  chamfer strip section 6.0 x 6.0 right triangle, 45 deg face  MEASURED (design)
Assumptions:
  Wall to be capped is about 200 mm wide (user-stated, approximate, non-critical: the 260 mm cap
  overhangs ~30 mm per side). It only matters for the future full-size form, not for this coupon.
  Screws are 4 mm wood screws with a flat-bottomed (pan / washer) head, or countersunk with a
  washer; a bare countersunk head would wedge into the plain 4.5 mm hole. No countersink modelled.
  Gusset height is measured from the flange top (gusset tip at z = 33). One leg-1 gusset is flush
  with the free end (x = 70) because that end is unsupported in the coupon.
  Bottom chamfer is on the flange outer edges and flange end edges only; wall ends, inner faces and
  the strip stay square to the board so butt joints and the strip toe can seal.
  The strip toe is a 45 deg feather edge by design (it is the mould face of the cap bevel).
Risks:
  For the future full-size form (this coupon only samples them): rails bowing between screws over
  300 mm under tamping; slurry leaking under the rail or at the butt joints; flange cracking at the
  screws when pulled down; PETG flange warping off the bed so the rail does not sit flat on the board.
  Coupon itself: strip feather edge may print ragged; found by looking at the strip toe and mitres.
Accept:
  1. Screwed-off coupon sits flat on the board: no rocking, no visible gap under flange or strip.
  2. Three 4 mm wood screws pass the holes and pull the flange down without cracking or whitening.
  3. Top edge deflects less than ~1 mm under firm thumb pressure, mid-span and at the free ends.
  4. Inner corner, strip mitre at the corner and the 45 deg end mitres are clean (no blobs, no gaps).
  5. Wall is square to the board within ~0.5 mm over the 40 mm height (set square on the inner face).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Board = z 0. Cavity = +X / +Y. Inner corner at origin.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
)

# Parameters
LEG1_LEN = 70.0        # along +X, inner face on y = 0
LEG2_LEN = 50.0        # along +Y, inner face on x = 0
WALL_T = 2.4
WALL_H = 40.0
FLANGE_W = 14.0
FLANGE_T = 3.0
FLANGE_CORNER_R = 6.0
BED_CHAMFER = 0.4
SCREW = "M4"           # 4.5 mm clearance for 4 mm wood screws
HOLE_OFFSET = 7.0      # from wall outer face
HOLES_LEG1_X = (15.0, 58.0)
HOLES_LEG2_Y = (38.0,)
RIB_REACH = 12.0
RIB_H = 30.0           # above flange top
RIB_T = 2.4
RIBS_LEG1_X = (36.5, LEG1_LEN - RIB_T / 2)
RIBS_LEG2_Y = (20.0,)
STRIP = 6.0            # 45 deg chamfer strip leg
EMBED = 1.0            # hidden overlap for robust unions


def _prism(points, z0, z1):
    return Pos(0, 0, z0) * extrude(Plane.XY * Polygon(*points, align=None), z1 - z0)


def _rib():
    """Gusset with corner at origin, +X reach, +Z height, centred on Y; grown by EMBED into wall and flange
    so that the visible hypotenuse still runs from (RIB_REACH, 0) to (0, RIB_H)."""
    length = RIB_REACH * (1 + EMBED / RIB_H) + EMBED
    height = RIB_H * (1 + EMBED / RIB_REACH) + EMBED
    return Pos(-EMBED, 0, -EMBED) * rib(length, height, RIB_T)


def build() -> Part:
    out = -(WALL_T + FLANGE_W)  # flange outer edge coordinate

    # Wall: L in plan with solid outer corner, full height, square ends and flat top.
    wall = _prism(
        [(-WALL_T, -WALL_T), (LEG1_LEN, -WALL_T), (LEG1_LEN, 0), (0, 0), (0, LEG2_LEN), (-WALL_T, LEG2_LEN)],
        0, WALL_H,
    )

    # Flange: outside the wall only, rounded outer corner, bed chamfer on outer + end edges.
    flange = _prism(
        [(out, out), (LEG1_LEN, out), (LEG1_LEN, -WALL_T), (-WALL_T, -WALL_T), (-WALL_T, LEG2_LEN), (out, LEG2_LEN)],
        0, FLANGE_T,
    )
    corner = [e for e in flange.edges().filter_by(Axis.Z)
              if abs(e.center().X - out) < 0.01 and abs(e.center().Y - out) < 0.01]
    flange = fillet(corner, FLANGE_CORNER_R)
    bed_edges = [e for e in flange.edges().group_by(Axis.Z)[0]
                 if not (abs(e.center().Y + WALL_T) < 0.01 or abs(e.center().X + WALL_T) < 0.01)]
    flange = chamfer(bed_edges, BED_CHAMFER)

    part = wall + flange

    # Gussets outside, sitting on the flange top.
    for x in RIBS_LEG1_X:
        part += Pos(x, -WALL_T, FLANGE_T) * Rot(0, 0, -90) * _rib()
    for y in RIBS_LEG2_Y:
        part += Pos(-WALL_T, y, FLANGE_T) * Rot(0, 0, 180) * _rib()

    # Chamfer strips inside: 45 deg prisms (embedded 1 mm into the wall), mitred in plan at the free ends.
    s, e = STRIP, EMBED
    strip1 = extrude(Plane.YZ * Polygon((-e, 0), (s, 0), (0, s), (-e, s), align=None), LEG1_LEN + 5)
    strip1 = Pos(-e, 0, 0) * strip1
    strip1 &= _prism([(-e, -e), (LEG1_LEN, -e), (LEG1_LEN, 0), (LEG1_LEN - s - 1, s + 1), (-e, s + 1)], -1, s + 1)
    strip2 = extrude(Plane.XZ * Polygon((-e, 0), (s, 0), (0, s), (-e, s), align=None), -(LEG2_LEN + 5))
    strip2 = Pos(0, -e, 0) * strip2
    strip2 &= _prism([(-e, -e), (s + 1, -e), (s + 1, LEG2_LEN - s - 1), (0, LEG2_LEN), (-e, LEG2_LEN)], -1, s + 1)
    part += strip1 + strip2

    # Screw clearance holes through the flange.
    hole = bolt_hole(SCREW, FLANGE_T + 2, head=None)
    hy = -(WALL_T + HOLE_OFFSET)
    for x in HOLES_LEG1_X:
        part -= Pos(x, hy, FLANGE_T + 1) * hole
    for y in HOLES_LEG2_Y:
        part -= Pos(hy, y, FLANGE_T + 1) * hole

    return part
