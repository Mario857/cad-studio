"""dish-drying-rack: compact countertop rack for 3 plates and 2 cups in a closed drip tray.

Spec: Plates stand on edge in the notches of two rails, 76 mm apart so that they cannot roll sideways, and lean back 10 deg against two rows of tapered fins. In front,
two cups hang upside down over pegs and stand on raised crosses, clear of the water. Tray 220 x 216 x 15 mm without
holes: tip it out over the sink.
Dimensions (nothing has to fit exactly):
  Fin pitch 32 mm, 60 mm high, 10 deg lean  DESIGN
  Rails at x = +-38 mm, notch 12 mm wide, 8 mm above the floor: a round plate hangs lower between the rails than on them
    (6.0 mm for a 200 mm plate, 4.4 mm for 270 mm) and still stays 2 mm clear of the floor  DESIGN
  Cup pegs 12 mm, 35 mm high, room for cups up to 84 mm across  DESIGN
  Tray depth 216 mm  DESIGN (was 180 mm: plates and cups needed the same space)
Assumptions: Plates 200 to 270 mm across, up to 500 g (a 270 mm plate reaches 25 mm past the tray on both sides), cups up to 84 mm across without handle; handles point outwards.
Loads: 3 plates of 500 g on the rails, leaning on the fins, for hours; 2 cups of 350 g on the tray floor.
Risks: A fin snaps off at the foot when a pan is pushed against it (crack along a layer); water left standing goes smelly.
  PETG softens near 70-75 degC: fine for hand-washed dishes, not for pots off the stove.
Accept: a plate pushed sideways by hand comes back to the middle; three dinner plates stand without touching the cups, one plate alone in the last slot does not tip the rack.
Print: flat as it stands, no supports, 63 mm high (it was sliced on edge, 220 mm tall).
"""

from math import cos, radians, sin, tan

from build123d import *

from cadlib import *

# Tray
TRAY_X = 220.0
TRAY_Y = 216.0
TRAY_H = 15.0
TRAY_WALL = 2.4
FLOOR_T = 2.4
TRAY_R = 8.0

# Plates
SLOTS = 3
PITCH = 32.0
LEAN = 10.0
PLATES = (200.0, 270.0)  # diameters the rack is made for
PLATE_RIM = 6.0  # thickness of the rim
FIN_Y0 = -84.0  # back of the first fin at the floor
FIN_X = 55.0
FIN_W = 18.0
FIN_H = 62.4
FIN_FOOT = 8.0
FIN_TIP = 5.0
RAIL_X = 38.0  # two supports per plate: with one, a round plate rolls away
RAIL_W = 8.0
RAIL_H = 21.0
NOTCH_W = 12.0
NOTCH_Z = FLOOR_T + 8.0
NOTCH_OFFSET = 14.0  # notch centre in front of the fin's back
DRAIN_W = 10.0
DRAIN_H = 5.0  # pointed roof, prints without support

# Cups
CUP_X = 54.0
CUP_Y = 63.0
CUP_ROOM = 84.0
PEG_D = 12.0
PEG_H = 35.0
CROSS_L = 84.0
CROSS_W = 3.0
CROSS_H = 5.0

SLOPE = tan(radians(LEAN))
FIN_Y = [FIN_Y0 + i * PITCH for i in range(SLOTS + 1)]
NOTCH_Y = [y + NOTCH_OFFSET for y in FIN_Y[:SLOTS]]
RIM_DROP = PLATE_RIM / 2 * tan(radians(LEAN))
REAL_LEAN = tan(radians(20))  # plates are not flat: allow twice the fin angle for tipping and fin load
FIN_PUSH = 500 * 9.81 / 1000 * 125 * REAL_LEAN / 60 / 2  # N on one fin tip


def fin_mid(y: float, z: float) -> float:
    return y + FIN_FOOT / 2 - (z - FLOOR_T) * SLOPE


def plate(diameter: float, y: float) -> dict:
    """Probe: the whole plate, 0.3 mm above its two resting points (inner edges of the rails), leaning back against nothing yet."""
    up = ((diameter / 2) ** 2 - (RAIL_X - RAIL_W / 2) ** 2) ** 0.5 + 0.3
    lean = radians(LEAN)
    y, z = y - up * sin(lean), NOTCH_Z + RIM_DROP + up * cos(lean)
    dy, dz = PLATE_RIM / 2 * cos(lean), PLATE_RIM / 2 * sin(lean)
    return dict(kind="free", a=(0, y - dy, z - dz), b=(0, y + dy, z + dz), d=diameter)


META = dict(
    material="PETG",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, y - 125 * REAL_LEAN, 135), grams=500, root=((0, 0, FLOOR_T / 2), (0, 0, 1))) for y in NOTCH_Y],
    force=[dict(at=(FIN_X, fin_mid(FIN_Y[0], FIN_H - 2), FIN_H - 2), newtons=FIN_PUSH, dir=(0, -1, 0),
                root=((FIN_X, fin_mid(FIN_Y[0], FLOOR_T + 1), FLOOR_T + 1), (0, 0, 1)))],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        *[dict(kind="solid", a=(s * CUP_X, CUP_Y, 0.5), b=(s * CUP_X, CUP_Y, FLOOR_T + PEG_H - 2), d=PEG_D - 3, what=f"peg {n} on the floor")
          for s, n in ((-1, "left"), (1, "right"))],
        *[dict(kind="solid", a=(s * FIN_X, fin_mid(y, 1), 1), b=(s * FIN_X, fin_mid(y, FIN_H - 2) , FIN_H - 2), d=2.5, what=f"fin {i + 1} {n}")
          for i, y in enumerate(FIN_Y) for s, n in ((-1, "left"), (1, "right"))],
        *[dict(**plate(d, y), what=f"{d:.0f} mm plate in slot {i + 1}") for i, y in enumerate(NOTCH_Y) for d in PLATES],
        *[dict(kind="solid", a=(s * RAIL_X, y, FLOOR_T), b=(s * RAIL_X, y, NOTCH_Z - 0.2), d=RAIL_W - 1, what=f"plate {i + 1} rests on the {n} rail")
          for i, y in enumerate(NOTCH_Y) for s, n in ((-1, "left"), (1, "right"))],
        *[dict(kind="solid", a=(s * RAIL_X, y + NOTCH_W / 2 + 6, FLOOR_T + DRAIN_H + 1), b=(s * RAIL_X, y + NOTCH_W / 2 + 6, NOTCH_Z + 6), d=2.0,
               what=f"plate {i + 1} cannot slide forward {n}") for i, y in enumerate(NOTCH_Y) for s, n in ((-1, "left"), (1, "right"))],
        *[dict(kind="free", a=(s * FIN_X, y, 16), b=(s * FIN_X, y - 180 * SLOPE, 196), d=NOTCH_W - 1, what=f"plate edge {i + 1} {n}")
          for i, y in enumerate(NOTCH_Y) for s, n in ((-1, "left"), (1, "right"))],
        *[dict(kind="free", a=(s * CUP_X, CUP_Y, FLOOR_T + PEG_H + 0.2), b=(s * CUP_X, CUP_Y, 140), d=CUP_ROOM, what=f"cup {n}")
          for s, n in ((-1, "left"), (1, "right"))],
        dict(kind="solid", a=(-100, 0, FLOOR_T / 2), b=(100, 0, FLOOR_T / 2), d=1.4, what="floor closed"),
    ],
)


def build() -> Part:
    part = rounded_box(TRAY_X, TRAY_Y, TRAY_H, radius=TRAY_R) - Pos(0, 0, FLOOR_T) * rounded_box(
        TRAY_X - 2 * TRAY_WALL, TRAY_Y - 2 * TRAY_WALL, TRAY_H, radius=TRAY_R - TRAY_WALL, bottom_chamfer=0)

    # Fins: tapered, leaning back
    base, rise = FLOOR_T - 0.5, FIN_H - FLOOR_T
    shift = -rise * SLOPE + (FIN_FOOT - FIN_TIP) / 2
    for y in FIN_Y:
        fin = Polygon((y, base), (y + FIN_FOOT, base), (y + FIN_FOOT, FLOOR_T), (y + shift + FIN_TIP, FIN_H), (y + shift, FIN_H), (y, FLOOR_T),
                      align=None)
        fin = extrude(Plane.YZ * fin, FIN_W / 2, both=True)
        part += Pos(-FIN_X, 0, 0) * fin + Pos(FIN_X, 0, 0) * fin

    # Two rails with a notch per plate and gaps for the water
    rail_from, rail_to = NOTCH_Y[0] - 16, NOTCH_Y[-1] + 16
    rail = Pos(RAIL_X, (rail_from + rail_to) / 2, base) * Box(RAIL_W, rail_to - rail_from, RAIL_H + 0.5, align=ON_BED)
    for y in NOTCH_Y:
        notch = Polygon((y - NOTCH_W / 2, NOTCH_Z), (y + NOTCH_W / 2, NOTCH_Z), (y + NOTCH_W / 2 + 4, 40), (y - NOTCH_W / 2 - 4, 40), align=None)
        rail -= Pos(RAIL_X, 0, 0) * extrude(Plane.YZ * notch, RAIL_W, both=True)
    for y in NOTCH_Y[:-1]:
        mid = y + PITCH / 2
        gap = Polygon((mid - DRAIN_W / 2, FLOOR_T), (mid + DRAIN_W / 2, FLOOR_T), (mid, FLOOR_T + DRAIN_H), align=None)
        rail -= Pos(RAIL_X, 0, 0) * extrude(Plane.YZ * gap, RAIL_W, both=True)
    part += rail + mirror(rail, about=Plane.YZ)

    # Cups: peg on a raised cross that keeps the rim out of the water
    cross = Box(CROSS_L, CROSS_W, CROSS_H + 0.5, align=ON_BED)
    peg = chamfer(Cylinder(PEG_D / 2, PEG_H + 0.5, align=ON_BED).edges().group_by(Axis.Z)[-1], 1.5)
    stand = Rot(0, 0, 45) * cross + Rot(0, 0, -45) * cross + peg
    for side in (-1, 1):
        part += Pos(side * CUP_X, CUP_Y, base) * stand
    return part
