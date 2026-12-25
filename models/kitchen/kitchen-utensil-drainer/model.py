"""kitchen-utensil-drainer: countertop drainer with 6 slots for wet cooking utensils and a closed drip tray.

Spec: Six spatulas, spoons or whisks stand handle down, leaning back 12 deg against a tall wall. Seven tapered ribs in
front of the wall make the six slots (18 mm wide at the wall, 25 mm at the front). The handles stand on two low bars above
the water, and the front edge of the tray keeps their feet from sliding out; the tray (180 x 105 x 14 mm) has no holes, so nothing runs on the counter: empty it in the sink.
Dimensions (nothing mates with it):
  Slot width 18 mm at the wall, pitch 30 mm, slot height 95 mm  DESIGN (handles up to 17 mm wide lie against the wall)
  Lean 12 deg, tray depth 105 mm  DESIGN (was 20 deg on 85 mm: six 30 cm utensils would tip that backwards)
  Wall 3 mm, 105 mm high; ribs 14 mm deep, 12 to 5 mm thick; vents 8 mm wide  DESIGN
Assumptions: Utensils about 300 mm long, 80 g each, weight centre 190 mm up (heads up). Wide heads overlap: put spatulas
  in every other slot. PETG: rinse water is lukewarm, wet utensils touch it for hours.
Loads: 6 x 80 g high up and leaning back, for hours.
Risks: Tips backwards when only heavy steel ladles are in it (over about 150 g each); tray overflows if never emptied; wall
  cracks along a layer near the tray if it is grabbed at the top and lifted full.
Accept: six utensils stay in their slots, the rack does not rock when the last one is dropped in; no drop on the counter.
Print: as it stands, no supports: the wall leans only 12 deg and the ribs follow it.
"""

from math import radians, tan

from build123d import *

from cadlib import *

TRAY_X = 180.0
TRAY_Y = 105.0
TRAY_H = 14.0
TRAY_WALL = 2.5
FLOOR_T = 2.0
TRAY_R = 4.0

LEAN = 12.0
BACK_H = 105.0  # top of the wall above the counter
BACK_T = 3.0
FOOT_ROOM = 19.0  # from the front edge of the tray to the wall
BACK_Y = -TRAY_Y / 2 + TRAY_WALL + FOOT_ROOM  # front face of the wall at the floor

SLOTS = 6
SLOT_PITCH = 30.0
SLOT_W = 18.0
SLOT_H = 95.0
RIB_DEPTH = 14.0
RIB_FRONT_T = 5.0
RIB_BACK_T = SLOT_PITCH - SLOT_W

VENT_W = 8.0
VENT_TOP = 80.0
BAR_H = 4.0
BAR_T = 3.0

SLOPE = tan(radians(LEAN))
SLOT_X = [(i - (SLOTS - 1) / 2) * SLOT_PITCH for i in range(SLOTS)]
RIB_X = [(i - SLOTS / 2) * SLOT_PITCH for i in range(SLOTS + 1)]


def face_y(z: float) -> float:
    """Front face of the leaning wall at height z."""
    return BACK_Y + (z - FLOOR_T) * SLOPE


# Worst case for tipping: thin handles, feet slid forward against the tray edge
FOOT_Y, FOOT_Z = -TRAY_Y / 2 + TRAY_WALL + 3, FLOOR_T + BAR_H
UTENSIL_Z = 190.0
UTENSIL_Y = FOOT_Y + (face_y(BACK_H) - 3 - FOOT_Y) / (BACK_H - FOOT_Z) * (UTENSIL_Z - FOOT_Z)

META = dict(
    material="PETG",
    quality="standard",
    standing=True,
    loads=[dict(at=(x, UTENSIL_Y, UTENSIL_Z), grams=80, root=((RIB_X[3], face_y(12) + BACK_T / 2, 12), (0, 0, 1))) for x in SLOT_X],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        *[dict(kind="free", a=(x, face_y(FLOOR_T + BAR_H) - 9.6, FLOOR_T + BAR_H + 2), b=(x, face_y(BACK_H + 40) - 9.6, BACK_H + 42), d=17.0,
               what=f"slot {i + 1}") for i, x in enumerate(SLOT_X)],
        *[dict(kind="solid", a=(x, face_y(1) - 5, 1), b=(x, face_y(SLOT_H - 2) - 5, SLOT_H - 2), d=4.0, what=f"rib {i + 1} on the floor")
          for i, x in enumerate(RIB_X[1:-1])],
        *[dict(kind="solid", a=(x, face_y(50) - 5, 50), b=(x, face_y(50) + BACK_T - 0.5, 50), d=2.0, what=f"rib {i + 1} on the wall")
          for i, x in enumerate(RIB_X[1:-1])],
        dict(kind="solid", a=(-TRAY_X / 2 + 6, BACK_Y - 8, FLOOR_T / 2), b=(TRAY_X / 2 - 6, BACK_Y - 8, FLOOR_T / 2), d=1.4, what="tray floor closed"),
    ],
)


def build() -> Part:
    outer = rounded_box(TRAY_X, TRAY_Y, TRAY_H, radius=TRAY_R)
    room = Pos(0, 0, FLOOR_T) * rounded_box(
        TRAY_X - 2 * TRAY_WALL, TRAY_Y - 2 * TRAY_WALL, TRAY_H, radius=TRAY_R - 2, bottom_chamfer=0)
    tray = outer - room

    # Wall and ribs are sheared prisms: the plan section at the floor, lofted to the same section moved back
    def leaning(points: list, height: float) -> Part:
        z0 = FLOOR_T - 1
        bottom = Plane.XY.offset(z0) * Polygon(*[(x, y - SLOPE) for x, y in points], align=None)
        top = Plane.XY.offset(height) * Polygon(*[(x, y + (height - FLOOR_T) * SLOPE) for x, y in points], align=None)
        return loft([bottom, top])

    half = TRAY_X / 2
    part = tray + leaning([(-half, BACK_Y), (half, BACK_Y), (half, BACK_Y + BACK_T), (-half, BACK_Y + BACK_T)], BACK_H)
    for x in RIB_X:
        left = 0 if x == RIB_X[0] else 1
        right = 0 if x == RIB_X[-1] else 1
        part += leaning([
            (x - left * RIB_FRONT_T / 2, BACK_Y - RIB_DEPTH), (x + right * RIB_FRONT_T / 2, BACK_Y - RIB_DEPTH),
            (x + right * RIB_BACK_T / 2, BACK_Y + 1), (x - left * RIB_BACK_T / 2, BACK_Y + 1)], SLOT_H)

    for y in (BACK_Y - 3, BACK_Y - RIB_DEPTH + 2):
        part += Pos(0, y, FLOOR_T - 0.5) * Box(TRAY_X - 2 * TRAY_WALL, BAR_T, BAR_H + 0.5, align=ON_BED)

    # Vents: let the back of the handles dry and join the two halves of the tray
    half = VENT_W / 2
    vent = Polygon((-half, FLOOR_T), (half, FLOOR_T), (half, VENT_TOP - half), (0, VENT_TOP), (-half, VENT_TOP - half), align=None)
    vent = Pos(0, BACK_Y + 20.5, 0) * extrude(Plane.XZ * vent, 20, both=True)
    return part - [Pos(x, 0, 0) * vent for x in SLOT_X]
