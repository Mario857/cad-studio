"""picture-hanging-marker: hang the frame on its hook, press, and a point marks where the nail goes.

Function: a 292 mm hand tool for hanging pictures. The frame's own hanger (wire or D-ring) is hooked on
  the tool, the frame is moved around on the wall by the grip until it sits right, then the frame is pushed
  against the wall: a cone point on the back of the tool, exactly behind the crown of the hook saddle,
  dents the wall where the hanger will rest. No measuring of wire slack, no pencil cross that ends up wrong.
  Why print: passes (b) worth the cost - the bought equivalent (Hang-O-Matic and similar "hang & level"
  tools) is ~15 USD online (looked up) and not a hardware-shop staple; this is under 20 g of filament (< 0.5 EUR).
Environment: indoor hand tool, lives in a toolbox (possibly a warm van) -> PETG (tough thin hook lip,
  mild heat; PLA would give a slightly harder point but a brittle lip).
Loads: static, frame weight up to 5 kg (50 N) hanging on the hook saddle for a minute, arm in tension,
  two fingers hooked under the grip ledge. A few hundred uses. force= declares the 50 N at the saddle.
Mechanism: rigid hook, load along layers (printed on its side: the tool is YZ profiles extruded in X, so
  hook, lip and arm are continuous perimeters). The arm doubles as the spring: it rests on the wall on a
  foot pad (3.6 proud) and the grip heel (3.0 proud), which hold the 2.3 mm point ~1.2 mm off the wall;
  pushing the frame in at the hook bends the 4.5 mm arm (~4 N) until the point lands. No snap, no fastener.

Dimensions (mm) - the part mates with nothing by a critical fit; hanger sizes are an accepted RANGE:
  tool height 292, arm 16 x 4.5                MEASURED (free design choice, fits the 300 mm bed axis)
  reach saddle -> grip 200                     MEASURED (free choice: hanger may sit up to 200 below frame top)
  hook width 10, saddle crowned to a 2 flat    MEASURED (free choice: acts like a nail, see Risks 4)
  hook throat 3.5, lip height 4.5              MEASURED (free choice: takes wire / ring stock up to 3 mm)
  hook lip thickness 1.6                       MEASURED (free choice)
  saddle crown 40 above the foot               MEASURED (free choice)
  point: cone base d 5.2, 2.3 proud, 0.8 flat  MEASURED (free choice; apex on the crown line, x = hook centre)
  foot pad 3.6 proud, heel 3.0 proud           MEASURED (free choice; both > point height)
  grip 52 long, 10 thick, finger ledge 8 deep  MEASURED (free choice)
Assumptions (hanger sizes are NOT measured; the tool accepts a range, and the first print, under 20 g, is the test):
  picture wire <= 3 mm; D-ring / triangle ring with inner width >= 11 mm and inner height >= 6 mm.
  Sawtooth bars only if they stand >= 2 mm off the frame back (many stand 1-1.5 mm: then NOT supported).
  Keyhole slots are NOT supported. Walls are painted plaster / drywall / wallpaper (soft enough to dent).
  Frames with two hangers: print two (copies) and use a level.
Risks: (1) point too blunt / wall too hard (concrete, tile, hard gypsum): no visible dent - found at first
  use; rub a soft pencil or chalk on the point and it prints a dot instead. (2) the point is the worst-printed
  feature (horizontal cone, 46 deg underside, 0.8 flat = 4 layers) and rounds over with use: same symptom,
  same fix, or reprint; there is no steel pin. (3) point touches early if the grip heel is not on the wall
  or a heavy frame is leaned hard on the tool: a faint drag line; keep the heel on the wall while sliding.
  (4) the mark is the hanger's resting line: a nail goes with its shaft TOP on the mark (centre ~1 mm lower);
  for a picture hook put the hook's saddle on the mark, not its nail hole. The 2 mm crown holds the error
  from the hook's own width to < 0.5 mm for rings >= 11 mm and wire. (5) thin 1.6 mm lip can snap if the tool
  is dropped or levered sideways with a heavy frame. (6) hanger deeper than 200 mm below the frame top:
  the grip ends up behind the frame; hold the arm and the frame together instead. (7) 292 mm PETG strip with
  only 4.5 mm of bed contact width may lift at the ends: if it does, reprint with brim="on".
  (8) strength SF is a beam estimate at the arm; the hook is judged by hand calc only (root 10 mm at the
  arm, post 2.5-6 mm under the saddle: ~3 MPa at 50 N); the 1.6 mm lip only retains, it carries no load.
Accept:
  - a frame wire (<= 3 mm) and a D-ring (inner width >= 11 mm) drop fully into the hook and rest on the crown.
  - with a 3 kg frame hanging from it, the tool held by two fingers under the ledge does not creak, bend
    open or slip the hanger.
  - foot pad and grip heel on the wall, frame hanging free: the point does not touch (paper slides under it).
  - pushing the frame in at hanger height leaves a visible dent (or pencil dot) on painted drywall.
  - a nail set with its shaft top on the mark hangs the frame within 2 mm of where it was held.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Wall is at +Y (back face y = ARM_T), frame/user at -Y.
# X is the tool width; the bed face when printing is x = 0.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[dict(at=(5.0, -1.75, 40.0), newtons=50, dir=(0, 0, -1))],  # 5 kg frame on the saddle
    print_orientation=(0, -90, 0),  # on its side: model X -> up, profile in the bed plane, load along layers
    supports="off",
    brim="auto",
)

# Parameters
ARM_W = 16.0        # arm / grip width (X)
ARM_T = 4.5         # arm thickness (Y); also the spring between foot pad and heel
HOOK_W = 10.0       # hook width (X), flush with the x = 0 side
FOOT_CH = 1.5       # chamfer of the foot corners (profile)
FOOT_PAD = 3.6      # foot pad proud of the back face (wall side)
FOOT_PAD_L = 10.0   # foot pad length (Z)
SADDLE_Z = 40.0     # hanger resting line (saddle crown) above the foot
POST_H = 6.0        # hook post thickness in Z
THROAT = 3.5        # clear slot between arm face and lip
LIP_T = 1.6         # lip thickness (Y)
LIP_H = 4.5         # lip height above the saddle crown
CROWN_FLAT = 2.0    # flat width (X) of the saddle crown
CROWN_DROP = 3.5    # how far the saddle falls away at both hook edges
REACH = 200.0       # saddle -> start of grip
GRIP_L = 52.0       # grip length (Z)
GRIP_FRONT = 2.5    # grip bulge towards the user
LEDGE = 8.0         # finger ledge depth towards the user at the top of the grip
LEDGE_H = 7.0       # finger ledge height (Z)
HEEL = 3.0          # grip bulge towards the wall (stand-off heel)
POINT_R = 2.6       # cone base radius
POINT_H = 2.3       # cone height (proud of the back face)
POINT_FLAT_R = 0.4  # cone tip flat radius
EDGE_CH = 0.4       # elephant-foot chamfer on the bed face (x = 0)


def _arm_profile():
    zg = SADDLE_Z + REACH          # grip start
    zt = zg + GRIP_L               # top
    c = FOOT_CH
    back = ARM_T + HEEL
    pad = ARM_T + FOOT_PAD
    return Polygon(
        (c, 0), (pad - c, 0), (pad, c),
        (pad, FOOT_PAD_L), (ARM_T, FOOT_PAD_L + FOOT_PAD),
        (ARM_T, zg), (back, zg + HEEL),
        (back, zt - 3), (back - 3, zt),
        (-LEDGE + 2, zt), (-LEDGE, zt - 2),
        (-LEDGE, zt - LEDGE_H), (-GRIP_FRONT, zt - LEDGE_H - (LEDGE - GRIP_FRONT)),
        (-GRIP_FRONT, zg + GRIP_FRONT), (0, zg),
        (0, c),
        align=None,
    )


def _hook_profile():
    y_in = -THROAT                 # inner face of the lip
    y_out = -(THROAT + LIP_T)      # outer face of the lip
    zs = SADDLE_Z
    return Polygon(
        (0.5, zs), (y_in, zs), (y_in, zs + LIP_H),
        (y_in - 0.6, zs + LIP_H + 0.6), (y_out, zs + LIP_H - 0.4),
        (y_out, zs - POST_H),
        (0.5, zs - POST_H - (-y_out) - 3.0),   # ~45 deg gusset under the post back to the arm
        align=None,
    )


def _crown_cutter():
    """Removes the saddle shoulders left and right of the crown flat (between arm face and lip only)."""
    zs = SADDLE_Z
    half = HOOK_W / 2
    f = CROWN_FLAT / 2
    top = zs + 0.01
    # both polygons counter-clockwise, or one of them extrudes the wrong way (into the arm)
    lo = Polygon((-1, zs - CROWN_DROP * (half - f + 1) / (half - f)), (half - f, zs),
                 (half - f, top), (-1, top), align=None)
    hi = Polygon((HOOK_W + 1, top), (half + f, top), (half + f, zs),
                 (HOOK_W + 1, zs - CROWN_DROP * (half - f + 1) / (half - f)), align=None)
    return extrude(Plane.XZ * (lo + hi), THROAT)   # Plane.XZ extrudes towards -Y from y = 0


def build() -> Part:
    arm = extrude(Plane.YZ * _arm_profile(), ARM_W)
    hook = extrude(Plane.YZ * _hook_profile(), HOOK_W)
    part = arm + hook
    part = chamfer(part.edges().group_by(Axis.X)[0], EDGE_CH)
    part = part - _crown_cutter()
    point = Rot(-90, 0, 0) * Cone(POINT_R, POINT_FLAT_R, POINT_H + 0.2,
                                  align=(Align.CENTER, Align.CENTER, Align.MIN))
    part = part + Pos(HOOK_W / 2, ARM_T - 0.2, SADDLE_Z) * point
    return part
