"""corner-radius-template: 4-radius routing / marking template (R10, R15, R20, R30) with 2 press-in edge fences.

Function: rounds the corners of shelves, worktops and panels to an exact, repeatable radius. Lay the plate on
  the board corner, press the two fences into the pockets on the two plate edges that run along the board
  edges, push both fences against the board, clamp (or double-sided tape) and follow the plate edge with a
  bearing-guided flush-trim / pattern bit, or just trace the arc with a pencil and saw + sand to the line.
  Each corner of the plate is a different radius; the fences move to whichever pair of edges is in use
  (a fixed lip on all four edges would sit on top of the board, hence loose fences). Works on top of the
  board (pattern bit, bearing at the shank) or underneath it (flush-trim bit, bearing at the tip).
Why print: passes (b) worth the cost and (c) jig that positions many cuts: bought corner-radius router
  templates (acrylic / aluminium, 4 radii) cost roughly EUR 15-35 (estimate, not looked up) against well
  under EUR 1 of filament, and every corner made with it comes out identical.
Environment: indoor workshop, dust, hand pressure, brief contact with a spinning bearing -> PETG (tougher
  and more heat tolerant than PLA; docs/materials.md "Indoor, tougher, mild heat").
Loads: hand pressure only (~50 N on a fence); no declared force. Mechanism: tapered T-key in a blind pocket.
  The plate wall between pocket and edge is 4 mm thick at the top and 5 mm at the pocket floor (9.5 deg), the
  slot in the fence has the same taper, so pressing the fence down wedges it onto the wall with zero play:
  its face seats flat on the plate edge (that face is also what touches the board) and friction holds it,
  also with the plate upside down. Push the fence up from below with a thumb to remove it.

Dimensions (no part of this mates with a bought object; all fits are printed-to-printed):
  corner radii 10 / 15 / 20 / 30        MEASURED (design values, engraved next to each corner)
  plate 100 x 100 x 8                   MEASURED (design value; 8 mm so a standard 1/2" x 3/16" = 4.76 mm tall
                                        bit bearing rides fully on the edge with ~2 mm of depth-setting margin)
  fence 22 long, drops 8 below plate    MEASURED (design value; two 6 mm contact pads at its ends, 0.3 relief
                                        between; boards >= 9 mm thick lie flat on a bench, thinner boards must
                                        overhang the bench edge, which routing needs anyway)
  fence to arc tangent point >= 16.5    MEASURED (design value; 12.7 mm bit: 10 mm of lead-in / run-out before the
                                        cutter reaches a fence, 19 mm bit: 7 mm)
  key / pocket side clearance 0.25      MEASURED (cadlib FIT["slide"], printed-to-printed, sideways only)
  wedge taper 1.0 over 6 (wall 4 -> 5)  MEASURED (design value; nominal seat: fence top 0.8 below the plate top,
                                        0.7 above the pocket floor; +-0.1 mm print error moves the seat +-0.6 mm,
                                        a loose key bottoms on the floor with <= 0.1 mm play)
Assumptions: router bit is bearing-guided (bought object, but nothing has to fit it: the user sets the depth;
  any bearing <= 6 mm tall and bit <= 19 mm dia works). Trim router (base <= ~100 mm) on top, or any router
  with the plate underneath. Print placement: the plate is modelled in use orientation (flat, underside on
  z=0); the 3 fences (2 needed + 1 spare) are placed beside it upside down (top face on the bed) so plate and
  fences print without any overhang or support. walls "thinnest 0.86" = label strokes / bed chamfer, not a wall.
Risks: (1) bit set too deep or too shallow -> cutter eats the plate edge (seen as a nick in the arc; reprint).
  (2) plate not clamped -> it creeps and the corner comes out stepped. (3) printer XY error, a
  fence not pressed home, or dust under a fence pad -> plate up to ~0.3 mm off flush at a tangent point: feel
  both plate edges against the board edges before clamping, check on scrap, sand out. (4) a stalled or dirty bearing
  held in one spot melts a flat into the PETG edge: keep moving, check the bearing spins. (5) fence snapped off
  by a dropped jig or by clamping on the fence instead of the plate (spare fence printed). (6) a warped plate
  rocks on the board: check on a flat surface before first use. (7) running the cutter on past the arc hits
  a fence after 7-10 mm: stop at the tangent point. (8) the router base covers most of the plate: clamp on the
  corner opposite the one in use or use double-sided tape; a big router tips on a 100 mm plate, put the
  plate underneath instead. (9) a Z-seam blob on an arc is copied into every corner: scrape it flat first.
  (10) key printed oversize -> fence top stands proud of the plate: file the key shoulder until it seats.
Accept: (a) each fence presses into every pocket by thumb, seats without wobble with its top 0.2-1.5 mm below
  the plate top, stays in when the plate is turned upside down and shaken, and pushes out by thumb. (b) with both fences pushed against a square board corner the plate
  lies flat and its edges are flush with the board edges within 0.2 mm (fingernail) on all four corners.
  (c) a pencil line traced round each corner meets both board edges with no visible kink. (d) the R20 arc
  measured with a ruler leaves 20 +/- 0.5 mm from the board corner to each tangent point. (e) a routed scrap
  corner shows no step > 0.3 mm at the tangent points.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation for the plate (underside on z=0 = on the board). Fences: print placement.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),  # list is sliced as placed: plate flat, fences upside down
    supports="off",
    brim="auto",
)

# Parameters -----------------------------------------------------------------
SIZE = 100.0            # plate edge length
THICK = 8.0             # plate thickness (bearing track)
R_NE, R_NW, R_SW, R_SE = 30.0, 10.0, 20.0, 15.0   # corner radii
WINDOW_D = 40.0         # centre window (grip, sight, hanging)
BED_CHAMFER = 0.4       # elephant-foot chamfer on bed edges

FLOOR = 2.0             # pocket floor the key rests on
WALL_TOP = 4.0          # plate wall between pocket and plate edge, at the plate top
TAPER = 1.0             # wall thickens by this from plate top down to the pocket floor (wedge)
NECK_W = 10.0           # key neck width
HEAD_W = 20.0           # key head width
HEAD_BACK = 9.0         # back of the key head, measured in from the plate edge
KEY_CLEAR = FIT["slide"]  # per side, key in pocket, sideways (printed-to-printed)
BACK_GAP = 0.5          # free space behind the key head
KEY_DROP = 0.8          # nominal: fence top sits this far below the plate top
FLOOR_GAP = 0.7         # nominal: key bottom sits this far above the pocket floor

FENCE_L = 22.0          # fence length along the board edge
FENCE_T = 6.0           # fence thickness
FENCE_DROP = 8.0        # fence reach below the plate underside
RELIEF_L = 10.0         # relieved centre of the fence face (leaves two end pads)
RELIEF = 0.3            # relief depth
N_FENCES = 3            # 2 in use + 1 spare

LABEL_SIZE = 7.0
LABEL_DEPTH = 0.6

H = SIZE / 2
KEY_TOP = THICK - KEY_DROP
KEY_BOT = FLOOR + FLOOR_GAP


def _wall(z: float) -> float:
    """Thickness of the plate wall between pocket and edge at height z (the wedge both parts share)."""
    return WALL_TOP + TAPER * (THICK - z) / (THICK - FLOOR)


def _yz_prism(points, width: float):
    """Prism with a (y, z) profile, centred on x."""
    return extrude(Plane.YZ * Polygon(*points, align=None), width / 2, both=True)

# (sx, sy, radius) per corner
CORNERS = [(1, 1, R_NE), (-1, 1, R_NW), (-1, -1, R_SW), (1, -1, R_SE)]


def _edge_frames():
    """Location of the fence site on each edge: local +Y = outward, local X = along the edge."""
    n_c = ((-H + R_NW) + (H - R_NE)) / 2   # N edge straight centre (x)
    s_c = ((-H + R_SW) + (H - R_SE)) / 2   # S edge (x)
    e_c = ((-H + R_SE) + (H - R_NE)) / 2   # E edge (y)
    w_c = ((-H + R_SW) + (H - R_NW)) / 2   # W edge (y)
    return [
        Pos(n_c, H, 0) * Rot(0, 0, 0),
        Pos(s_c, -H, 0) * Rot(0, 0, 180),
        Pos(H, e_c, 0) * Rot(0, 0, -90),
        Pos(-H, w_c, 0) * Rot(0, 0, 90),
    ]


def _pocket():
    """Cutter in the edge frame: T pocket open to the top and to the edge, floor left at z < FLOOR."""
    top = THICK + 1.0
    back = HEAD_BACK + BACK_GAP
    head = _yz_prism([(-back, FLOOR), (-_wall(FLOOR), FLOOR), (-_wall(top), top), (-back, top)],
                     HEAD_W + 2 * KEY_CLEAR)
    y0 = -(_wall(FLOOR) + 0.2)
    neck = Pos(0, (y0 + 1.0) / 2, FLOOR) * Box(NECK_W + 2 * KEY_CLEAR, 1.0 - y0, top - FLOOR, align=ON_BED)
    return neck + head


def _plate() -> Part:
    sk = Rectangle(SIZE, SIZE)
    for sx, sy, r in CORNERS:
        sk = sk - Pos(sx * (H - r / 2), sy * (H - r / 2)) * Rectangle(r, r)
        sk = sk + Pos(sx * (H - r), sy * (H - r)) * Circle(r)
    plate = extrude(sk, THICK)
    plate = chamfer(plate.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    plate = plate - Cylinder(WINDOW_D / 2, THICK, align=ON_BED)
    for frame in _edge_frames():
        plate = plate - frame * _pocket()
    for sx, sy, r in CORNERS:
        d = 0.2929 * r + 11.0
        txt = label(f"R{int(r)}", size=LABEL_SIZE, depth=LABEL_DEPTH + 0.1)
        plate = plate - Pos(sx * (H - d), sy * (H - d), THICK - LABEL_DEPTH) * txt
    return plate


def _fence() -> Part:
    """Fence in the edge frame (in-use, nominal seat): face on y=0, body outside, key reaching into the plate."""
    body_h = KEY_TOP + FENCE_DROP
    body = Pos(0, FENCE_T / 2, -FENCE_DROP) * Box(FENCE_L, FENCE_T, body_h, align=ON_BED)
    # relief stops 1 mm short of the top so the bed-side outline stays simple
    body = body - Pos(0, RELIEF / 2, -FENCE_DROP) * Box(RELIEF_L, RELIEF, body_h - 1.0, align=ON_BED)
    y0 = -(_wall(KEY_BOT) + 0.5)
    neck = Pos(0, (y0 + 1.0) / 2, KEY_BOT) * Box(NECK_W, 1.0 - y0, KEY_TOP - KEY_BOT, align=ON_BED)
    head = _yz_prism([(-HEAD_BACK, KEY_BOT), (-_wall(KEY_BOT), KEY_BOT),
                      (-_wall(KEY_TOP), KEY_TOP), (-HEAD_BACK, KEY_TOP)], HEAD_W)
    fence = body + neck + head
    fence = chamfer(fence.edges().group_by(Axis.Z)[-1], BED_CHAMFER)   # bed side when printed
    return fence


def build():
    parts = [_plate()]
    fence = _fence()
    for i in range(N_FENCES):
        # flipped: top face on the bed, key pointing away from the plate
        placed = Pos(H + 24.0, (i - (N_FENCES - 1) / 2) * (FENCE_L + 10.0), KEY_TOP) * Rot(180, 0, 0) * fence
        parts.append(placed)
    return parts
