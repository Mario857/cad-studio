"""mason-plumb-bob: fillable 40 mm plumb bob shell + matching 40 mm offset plate (mason's plumb set).

Function: checks walls, posts, door frames and formwork for plumb and transfers a point from ceiling to
  floor. The bob is a hollow shell that is cast full of mortar (plus steel scrap) for weight; an M3 screw cast
  in through the nose is the steel tip. The square plate has the same width as the bob (40 mm) and the cord
  runs through its centre: hold the plate's plain edge against the wall top, let the bob hang; the bob just
  kisses the wall = plumb, gap or leaning on the wall = out of plumb.
  Why print: passes (b) worth the cost - a plumb bob with offset plate ("Senklot mit Lotplatte") costs about
  6-12 EUR retail (estimate, not looked up) against well under 1 EUR of filament plus a handful of mortar.
Environment: building site, indoor/outdoor, wet mortar, dust, gets dropped -> PETG (tough, wet-safe, no heat
  load; UV exposure is hours not years, so ASA is not needed).
Loads: static only. Filled bob approx. 115-125 g with plain mortar (1.8-2.0 g/cm3), approx. 190 g when the
  cavity is half packed with steel nuts/screws before the mortar goes in (recommended), hangs on the cord knot
  in the 4 mm hub -> 1.2-2 N, negligible. The real load case is a drop on the tip (steel screw takes it).
Mechanism: none (cord + knot). No snap, no thread; the only bought parts are the cord and one M3 screw.

Dimensions (no critical mating dimension; everything is a free design choice unless tagged otherwise):
  bob diameter BOB_D 40.0 = plate side PLATE_W 40.0   MEASURED (design choice; both printed, must be equal)
  bob cylinder length 43, nose cone half-angle 35 deg, nose flat d6, printed length approx. 67.3
  tip screw M3 socket/pan head, clearance hole 3.4, head d5.5 on a d6 seat inside   MEASURED (ISO 4762, cadlib)
      any length 10-16 mm: 2.8 mm goes through the nose, the rest sticks out as the point
  shell wall 1.6 (lost formwork: the cast core carries it), end plate 2.4, three fill windows d12 on r11
  hub d9.2 x 4.0 with a 45 deg conical knot seat (2 mm deep) so the knot centres itself; cord hole d2.4
  plate 40 x 40 x 4, centre hole d2.6 reached by a 1.6 mm J-shaped slit (hook) from the back edge, winding
      notches 8 x 4 on the two side edges, front edge plain = wall edge
  cord holes are clearance holes (design choice), not a fit: any line up to approx. 2 mm; the J-slit traps
      thin line too (it cannot walk straight out), thicker cord -> drill the holes out
  cavity approx. 52 cm3

Use: 1. drop the M3 screw point-first through a fill window; the inner cone funnels it into the nose hole.
  2. thread the cord through the hub hole from outside, fish it out of a fill window, tie a fat knot, pull
  it back so the knot sits in the conical seat. 3. stand the bob nose-down in a jar, half fill with steel
  nuts/screws, pack fairly wet mortar through the three windows, tap to settle, strike off flush, cure 24 h
  with the cord held taut and central. (Dry sand also works: glue the screw and the knot, fill, seal the
  windows and the hub hole with hot glue.) 4. hook the plate onto the cord through its J-slit. The plain edge
  opposite the slit (marked "20" = cord 20 mm from wall) is the wall edge.
  To try your cord before the 1 h job: print the plate alone first (a few minutes).

Assumptions: mason's line 1-2 mm; M3 screw and mortar to hand; plumb reading by eye at the bob.
  Model is in PRINT placement (bob string-end down, nose up; plate flat beside it) because a part list is
  sliced exactly as placed. In use the bob hangs nose down.
Risks: (1) bob hangs tilted because the fill is lopsided (air pocket, steel all on one side) or the knot set
  off-centre in the mortar; found by turning the hanging bob 180 deg against a wall: the gap must not change.
  If it does, mark the "high" side and always read with that mark facing along the wall. (2) the M3 screw has
  up to 0.2 mm play in its hole and a blunt end: point transfer is good to about 1 mm, not better.
  (3) cord slop in the plate hole (2.6 mm hole, 1-2 mm cord) gives up to approx. 0.5 mm offset error, i.e.
  0.25 mm/m over a 2 m drop - fine for masonry, not for machine setup. (4) it is a light bob: outdoors wind
  swings it; use the steel-packed fill and damp it in a bucket of water. (5) review note: the cord itself is
  an unmeasured consumable; nothing is sized to grip it, so a wrong cord costs a drill-out, not a reprint.
Accept: (a) bob and plate both measure 40.0 +/- 0.2 mm across with a caliper. (b) M3 screw drops into the
  nose hole and its head seats; knotted cord passes a fill window and seats in the hub cone; filled bob weighs
  >= 105 g (>= 170 g steel-packed). (c) hanging freely, the tip stays within 1 mm of a pencil cross when the
  bob is spun. (d) hung against any wall with the plate edge on the wall, the bob-to-wall gap is the same
  (+/- 0.5 mm) after turning the bob 180 deg on its cord. (e) the plate hooks on and off the cord through its
  slit without untying, and thin line does not slip out when pulled away from the wall.
"""

import math

from build123d import *

from cadlib import *

# Model = PRINT placement (list is sliced as placed): bob with its string end on the bed, tip up.
META = dict(
    material="PETG",
    quality="draft",           # thick layers: surface finish is irrelevant, XY size is what counts
    standing=False,            # hangs on a cord in use
    loads=[],
    force=[dict(at=(0, 0, 0), newtons=3, dir=(0, 0, -1))],  # cord pull on the hub (filled bob 1.2-2 N)
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
)

# Parameters -- bob
BOB_D = 40.0              # MEASURED (design choice) = PLATE_W
CYL_H = 43.0              # straight cylinder length (the part that reads against the wall)
TIP_HALF_ANGLE = 35.0     # deg from the axis -> 35 deg overhang, support-free
TIP_FLAT_D = 6.0          # flat nose; the cast-in M3 screw is the point
TIP_SCREW = "M3"          # MEASURED (ISO 4762); clearance hole from cadlib
WALL = 1.6                # 4 perimeters; the shell is lost formwork, the cast core carries it
CAVITY_TIP_R = 3.0        # d6 flat seat for the M3 head (d5.5); 6 mm ceiling bridges fine
END_T = 2.4               # end plate (string end, on the bed)
CORD_HOLE_D = 2.4         # hub hole for the cord (clearance, cord up to approx. 2 mm)
HUB_R = 4.6               # hub boss radius (clear of the windows)
HUB_BOSS_H = 1.6          # hub boss above the end plate, into the cavity
KNOT_SEAT_DEPTH = 2.0     # 45 deg cone that centres the knot
WINDOW_D = 12.0           # three fill windows
WINDOW_R = 11.0
# Parameters -- offset plate
PLATE_W = BOB_D           # must equal the bob diameter
PLATE_T = 4.0
PLATE_HOLE_D = 2.6
PLATE_SLIT_W = 1.6
SLIT_X = 6.0              # J-slit: long leg offset from the centre line
SLIT_DROP = 5.0           # J-slit: how far the hook dips towards the wall edge
NOTCH_W = 8.0             # cord winding notches on the two side edges
NOTCH_D = 4.0
PLATE_GAP = 10.0          # spacing between the two parts on the bed
CHAMFER = 0.4


def _bob() -> Part:
    r = BOB_D / 2
    tan_a = math.tan(math.radians(TIP_HALF_ANGLE))
    cos_a = math.cos(math.radians(TIP_HALF_ANGLE))
    tip_r = TIP_FLAT_D / 2
    total_h = CYL_H + (r - tip_r) / tan_a

    cyl = Cylinder(r, CYL_H, align=ON_BED)
    cyl = chamfer(cyl.edges().group_by(Axis.Z)[0], CHAMFER)
    body = cyl + Pos(0, 0, CYL_H) * Cone(r, tip_r, total_h - CYL_H, align=ON_BED)

    # cavity: wall offset inwards, cone parallel to the outer cone, blunt apex (no degenerate point)
    ri = r - WALL
    r_cone0 = r - WALL / cos_a                     # inner cone radius at z = CYL_H
    z_knee = CYL_H - (ri - r_cone0) / tan_a        # where inner cylinder meets inner cone
    z_top = CYL_H + (r_cone0 - CAVITY_TIP_R) / tan_a
    cavity = Pos(0, 0, END_T) * Cylinder(ri, z_knee - END_T, align=ON_BED)
    cavity += Pos(0, 0, z_knee) * Cone(ri, CAVITY_TIP_R, z_top - z_knee, align=ON_BED)
    body -= cavity

    # hub boss with a conical knot seat, cord hole, three fill windows
    hub_top = END_T + HUB_BOSS_H
    body += Pos(0, 0, END_T - 0.1) * Cylinder(HUB_R, HUB_BOSS_H + 0.1, align=ON_BED)
    cord_r = hole_d(CORD_HOLE_D) / 2
    cut = Pos(0, 0, -0.5) * Cylinder(cord_r, hub_top + 1, align=ON_BED)
    cut += Pos(0, 0, hub_top - KNOT_SEAT_DEPTH) * Cone(
        cord_r, cord_r + KNOT_SEAT_DEPTH + 0.01, KNOT_SEAT_DEPTH + 0.01, align=ON_BED
    )
    for i in range(3):
        a = math.radians(90 + 120 * i)
        cut += Pos(WINDOW_R * math.cos(a), WINDOW_R * math.sin(a), -0.5) * Cylinder(
            WINDOW_D / 2, END_T + 1, align=ON_BED
        )
    # nose: clearance hole for the cast-in tip screw (head sits on the cavity ceiling)
    cut += Pos(0, 0, total_h + 0.5) * bolt_hole(TIP_SCREW, total_h - z_top + 1, head=None)
    return body - cut


def _plate() -> Part:
    plate = rounded_box(PLATE_W, PLATE_W, PLATE_T, radius=1.0, bottom_chamfer=CHAMFER)
    cut = Cylinder(hole_d(PLATE_HOLE_D) / 2, PLATE_T + 1, align=ON_BED)
    # J-slit: in from the back edge (+Y) at SLIT_X, down past the centre, across, back up into the hole.
    # A cord pulled away from the wall stays in the closed end of the hook.
    w = PLATE_SLIT_W
    long_len = PLATE_W / 2 + 0.5 + SLIT_DROP + w / 2
    cut += Pos(SLIT_X, PLATE_W / 2 + 0.5 - long_len / 2, 0) * Box(w, long_len, PLATE_T + 1, align=ON_BED)
    cut += Pos(SLIT_X / 2, -SLIT_DROP, 0) * Box(SLIT_X + w, w, PLATE_T + 1, align=ON_BED)
    cut += Pos(0, -SLIT_DROP / 2, 0) * Box(w, SLIT_DROP + w, PLATE_T + 1, align=ON_BED)
    # winding notches on the two side edges (+/-X); front edge (-Y) stays plain = wall edge
    for sx in (-1, 1):
        cut += Pos(sx * (PLATE_W / 2 - NOTCH_D / 2 + 0.5), 0, 0) * Box(
            NOTCH_D + 1, NOTCH_W, PLATE_T + 1, align=ON_BED
        )
    plate -= Pos(0, 0, -0.5) * cut
    # "20" = cord sits 20 mm from the wall edge; engraved near the front (wall) edge
    mark = Pos(0, -PLATE_W / 2 + 7.5, PLATE_T - 0.6) * label("20", size=6, depth=0.7)
    return plate - mark


def build() -> list[Part]:
    bob = _bob()
    plate = Pos(BOB_D / 2 + PLATE_GAP + PLATE_W / 2, 0, 0) * _plate()
    return [bob, plate]
