"""whiteboard-marker-tray: desk or wall tray for 6 whiteboard markers and an eraser.

Spec: 180 x 70 x 45 mm box. Left: 6 square pockets that keep markers upright. Right: open well for the eraser, its front
wall lowered so that the eraser comes out easily and a screwdriver reaches the two screws in the back wall.
Back (wall side) = +Y, room = -Y. Stands on a desk just as well: the floor is closed.
Dimensions:
  - Marker pocket 19.8 x 20 mm, 42 deep: markers taken as 12-18 mm thick  UNVERIFIED
  - Eraser well 131 x 63.5 mm: eraser taken as 50 x 100 mm  UNVERIFIED
  - Two countersunk wood screws 4 mm (4.5 mm hole, 8.6 mm head), 104 mm apart, heads inside the well  STANDARD DIN 97
  - Walls 2.5, back wall 4, pocket ribs 2, floor 3 mm, front of the well 25 mm high  DESIGN
Assumptions: indoor, wall plugs that suit the wall. Markers lean a little in the pockets: that is intended play.
Loads: 6 markers (150 g) + eraser and cloth (100 g), permanent when it hangs on the wall -> PETG.
Risks: a marker thicker than 19 mm does not go in (seen at once). Screws driven too hard crack the back wall around the head.
Accept: marker drops in and stands; eraser lifts out with two fingers; on the wall no wobble after both screws are tight.
"""

from build123d import *

from cadlib import *

# Outside
TRAY_LENGTH = 180.0
TRAY_WIDTH = 70.0
TRAY_HEIGHT = 45.0
WALL_T = 2.5
BACK_T = 4.0             # screws sit in it: countersink 2.1 deep + 1.9 mm of plastic
FLOOR_T = 3.0

# Marker pockets (left)
POCKET_COLS, POCKET_ROWS = 2, 3
POCKET_L = 20.0          # along X
RIB_T = 2.0

# Eraser well (right)
WELL_FRONT_H = 25.0      # lowered front wall
WELL_LIP = 8.0           # front corner that keeps its full height

# Wall screws
SCREW_X = (-30.0, 74.0)
SCREW_Z = 34.0

INNER_X0 = -TRAY_LENGTH / 2 + WALL_T
INNER_Y0 = -TRAY_WIDTH / 2 + WALL_T
INNER_Y1 = TRAY_WIDTH / 2 - BACK_T
INNER_W = INNER_Y1 - INNER_Y0
POCKET_W = (INNER_W - (POCKET_ROWS - 1) * RIB_T) / POCKET_ROWS     # 19.8
WELL_X0 = INNER_X0 + POCKET_COLS * (POCKET_L + RIB_T)
WELL_X1 = TRAY_LENGTH / 2 - WALL_T
POCKETS = [(INNER_X0 + POCKET_L / 2 + c * (POCKET_L + RIB_T), INNER_Y0 + POCKET_W / 2 + r * (POCKET_W + RIB_T))
           for c in range(POCKET_COLS) for r in range(POCKET_ROWS)]
SCREWS = [("W4", (x, INNER_Y1, SCREW_Z), "+Y", BACK_T) for x in SCREW_X]
ROOT = ((0, INNER_Y1 - 0.5, FLOOR_T / 2), (0, 1, 0))               # tray meets the back wall

META = dict(
    material="PETG",
    quality="standard",
    standing=True,
    loads=[dict(at=(POCKETS[0][0] + 11, 0, 30), grams=150, root=ROOT),
           dict(at=((WELL_X0 + WELL_X1) / 2, 0, 20), grams=100, root=ROOT)],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        *[p for s, side in zip(SCREWS, ("left", "right")) for p in screw_probes(*s, what=f"{side} wall screw")],
        *[dict(kind="blind", a=(x, y, TRAY_HEIGHT + 1), b=(x, y, FLOOR_T + 0.1), d=18.0, what=f"marker pocket {i + 1}")
          for i, (x, y) in enumerate(POCKETS)],
        dict(kind="free", a=((WELL_X0 + WELL_X1) / 2, INNER_Y0 + 32, TRAY_HEIGHT + 1),
             b=((WELL_X0 + WELL_X1) / 2, INNER_Y0 + 32, FLOOR_T + 0.1), d=60.0, what="eraser well"),
        dict(kind="solid", a=(WELL_X0 + 5, 0, 1), b=(WELL_X1 - 5, 0, 1), d=1.5, what="closed floor"),
    ],
)


def build() -> Part:
    tray = rounded_box(TRAY_LENGTH, TRAY_WIDTH, TRAY_HEIGHT, radius=4)
    for x, y in POCKETS:
        tray -= Pos(x, y, FLOOR_T) * Box(POCKET_L, POCKET_W, TRAY_HEIGHT, align=ON_BED)
    tray -= Pos((WELL_X0 + WELL_X1) / 2, (INNER_Y0 + INNER_Y1) / 2, FLOOR_T) * Box(
        WELL_X1 - WELL_X0, INNER_W, TRAY_HEIGHT, align=ON_BED)
    notch_x1 = TRAY_LENGTH / 2 - WELL_LIP
    tray -= Pos((WELL_X0 + notch_x1) / 2, INNER_Y0, WELL_FRONT_H) * Box(
        notch_x1 - WELL_X0, 4 * WALL_T, TRAY_HEIGHT, align=ON_BED)
    for screw in SCREWS:
        tray -= wall_screw(*screw)
    return tray
