"""tea-bag-squeezer: hand press that squeezes the water out of used tea bags over the sink, before they go in the bin.

Spec: Flat paddle 50 x 45 x 3 mm with 4 x 4 drain holes of 4 mm and a handle 95 x 20 x 8 mm. The handle runs 8 mm onto
the paddle, ends in a ramp, and two gussets spread the force over the paddle width.
Dimensions (nothing mates with it):
  Paddle, holes, handle  DESIGN
  Handle overlap 8 mm, gussets 12 mm wide and long, 5 mm thick  DESIGN (handle and paddle met in a 16 x 2.6 mm strip only)
Assumptions: Bags 40-50 mm, pressed against the sink floor or a strainer. The bag is on its way to the bin: the water
  that runs out is not for drinking.
Loads: 20 N by hand at the paddle centre, seconds at a time.
Risks: Heat: PETG softens near 70-75 degC, so let the bag drip and cool for half a minute; straight from boiling water the
  paddle bends. Food contact: layer lines hold tea and bacteria, no FDM part is food safe for daily use. Rinse and dry it
  after use; to squeeze a bag above the cup you drink from, use a spoon.
Accept: press 2 kg on a kitchen scale with the paddle: no crack or white line where the handle meets it.
"""

from build123d import *

from cadlib import *

PADDLE_X = 50.0
PADDLE_Y = 45.0
PADDLE_T = 3.0

HOLE_D = 4.0
HOLE_PITCH = 8.0
HOLES = 4

HANDLE_L = 95.0
HANDLE_W = 20.0
HANDLE_T = 8.0
OVERLAP = 8.0  # handle on top of the paddle, clear of the first hole row

GUSSET = 12.0
GUSSET_T = 5.0
RADIUS = 2.0

PADDLE_MID = -PADDLE_Y / 2
HOLE_EDGE = HOLE_PITCH * (HOLES - 1) / 2
PRESS = dict(at=(0, PADDLE_MID, 0), newtons=20, dir=(0, 0, 1))

META = dict(
    material="PETG",
    quality="strong",
    standing=False,
    force=[
        dict(**PRESS, root=((0, 2, HANDLE_T / 2), (0, 1, 0))),  # handle root
        dict(**PRESS, root=((18, -OVERLAP - 0.2, PADDLE_T / 2), (0, 1, 0))),  # paddle beside the holes
    ],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        *[dict(kind="hole", a=(x, PADDLE_MID + y, -1), b=(x, PADDLE_MID + y, PADDLE_T + 1), d=HOLE_D - 0.3, what=f"drain hole {x:g}/{y:g}")
          for x, y in ((-HOLE_EDGE, HOLE_EDGE), (HOLE_EDGE, HOLE_EDGE), (-HOLE_EDGE, -HOLE_EDGE), (HOLE_EDGE, -HOLE_EDGE))],
        dict(kind="solid", a=(0, -OVERLAP / 2, 4), b=(0, 10, 4), d=6.0, what="handle joined to paddle"),
        *[dict(kind="solid", a=(s * (HANDLE_W / 2 + 3), -3, 1.5), b=(s * (HANDLE_W / 2 + 3), 4, 1.5), d=2.0, what=f"gusset {n}")
          for s, n in ((-1, "left"), (1, "right"))],
    ],
)


def build() -> Part:
    paddle = Pos(0, PADDLE_MID, 0) * rounded_box(PADDLE_X, PADDLE_Y, PADDLE_T, radius=RADIUS)
    length = HANDLE_L + OVERLAP
    handle = Pos(0, HANDLE_L - length / 2, 0) * rounded_box(HANDLE_W, length, HANDLE_T, radius=RADIUS, top_radius=1.5)
    ramp = Polygon((-OVERLAP, PADDLE_T), (-OVERLAP + HANDLE_T - PADDLE_T, HANDLE_T), (-OVERLAP, HANDLE_T + 1),
                   (-OVERLAP - 1, HANDLE_T + 1), (-OVERLAP - 1, PADDLE_T), align=None)
    handle -= extrude(Plane.YZ * ramp, HANDLE_W, both=True)
    half = HANDLE_W / 2
    web = Polygon((-half - GUSSET, 0), (-half - GUSSET, -3), (half + GUSSET, -3), (half + GUSSET, 0), (half - 1, GUSSET + 1),
                  (-half + 1, GUSSET + 1), align=None)
    web = extrude(Plane.XY * web, GUSSET_T)
    web = chamfer(web.edges().group_by(Axis.Z)[0], 0.4)
    part = paddle + handle + web
    return part - Pos(0, PADDLE_MID, -1) * GridLocations(HOLE_PITCH, HOLE_PITCH, HOLES, HOLES) * Cylinder(
        hole_d(HOLE_D) / 2, PADDLE_T + 2, align=ON_BED)
