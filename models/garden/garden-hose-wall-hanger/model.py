"""garden-hose-wall-hanger: wall-mounted J-hook for a coiled garden hose.

Spec: a flat J-hook, one profile of constant width, with a 50 mm wide seat so the hose does not kink. The tip rises
30 mm and holds the coil. One screw above the tip, one below the arm: both are reached straight from the front.

Dimensions:
  Seat 50 mm wide, 76 mm deep  DESIGN (about 9 turns of a 22 mm hose in a 3 x 3 bundle)
  Tip 30 mm above the seat  DESIGN
  Screws 2x 5 mm countersunk wood screw  STANDARD (DIN 7505), 100 mm apart  DESIGN
  Plate 50 x 140 x 7 mm, arm 16 mm high at the wall, 9 mm at the tip  DESIGN

Assumptions: 15 m of 1/2" or 5/8" hose, up to 5 kg with some water left in it. Masonry or a stud behind it, outdoor plugs, stainless screws.
Loads: 5 kg hose, permanent, declared at the tip (worst place; the coil really sits about 45 mm from the wall).
Risks: pulling the hose off while it is still on the hook adds a multiple of its weight: the upper screw pulls out first, or
the arm whitens at the root. PETG slowly loses toughness in full sun: look for cracks once a year (ASA lasts longer).
Accept: screw heads sit flush; the coiled hose hangs for a week and the tip has not dropped visibly.

Print: on its side, so the load runs along the layers. No supports.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Wall at y=0, room at +Y.
WIDTH = 50.0
PLATE_H = 140.0
PLATE_T = 7.0
ARM_LENGTH = 85.0           # from the plate front to the front of the tip
SEAT_Z = 74.0               # top of the arm
ARM_ROOT_H = 16.0           # arm height at the wall
ARM_TIP_H = 9.0             # arm height at the tip
TIP_RISE = 30.0             # above the seat
TIP_T = 9.0
GUSSET = 16.0               # 45 degree wedge under the arm
SEAT_R = 12.0               # inner radii at both ends of the seat
EDGE = 2.5                  # edges softened for the hose
SCREW_LOW_Z = 20.0
SCREW_TOP_Z = 120.0

SCREW_LOW = ("W5", (0, PLATE_T, SCREW_LOW_Z), "-Y", PLATE_T)
SCREW_TOP = ("W5", (0, PLATE_T, SCREW_TOP_Z), "-Y", PLATE_T)
END = PLATE_T + ARM_LENGTH
TIP_Y = END - TIP_T / 2

META = dict(
    material="PETG",        # outdoors, permanent load
    quality="strong",
    standing=False,
    loads=[dict(at=(0, END - TIP_T, SEAT_Z), grams=5000, root=((0, PLATE_T + GUSSET + 1, SEAT_Z - ARM_ROOT_H / 2), (0, 1, 0)))],
    print_orientation=(0, 90, 0),   # on its side: load along the layers
    supports="off",
    brim="auto",
    probes=[
        *screw_probes(*SCREW_LOW, what="lower screw"),
        *screw_probes(*SCREW_TOP, what="upper screw"),
        dict(kind="solid", a=(0, 0.5, SEAT_Z - 5), b=(0, END - 5, SEAT_Z - 5), d=6.0, what="arm joined to the plate"),
        dict(kind="solid", a=(0, TIP_Y, SEAT_Z - 5), b=(0, TIP_Y, SEAT_Z + TIP_RISE - 6), d=6.0, what="raised tip"),
        dict(kind="free", a=(-60, PLATE_T + 37, SEAT_Z + 34), b=(60, PLATE_T + 37, SEAT_Z + 34), d=66.0, what="hose bundle"),
    ],
)


def build() -> Part:
    root, front = SEAT_Z - ARM_ROOT_H, SEAT_Z - ARM_TIP_H
    top = SEAT_Z + TIP_RISE
    side = Polygon(
        (0, 0), (PLATE_T, 0), (PLATE_T, root - GUSSET), (PLATE_T + GUSSET, root), (END, front),
        (END, top), (END - TIP_T, top), (END - TIP_T, SEAT_Z),
        (PLATE_T, SEAT_Z), (PLATE_T, PLATE_H), (0, PLATE_H), align=None)

    def corners(y, z):
        return side.vertices().filter_by(lambda v: abs(v.X - y) < 0.01 and abs(v.Y - z) < 0.01)

    side = fillet(corners(END, front), 8)
    side = fillet(corners(END - TIP_T, SEAT_Z) + corners(PLATE_T, SEAT_Z), SEAT_R)
    side = fillet(corners(END, top) + corners(END - TIP_T, top), TIP_T / 2 - 0.2)
    hook = extrude(Plane.YZ * side, WIDTH / 2, both=True)
    faces = hook.faces().filter_by(Axis.X)
    hook = chamfer(faces.sort_by(Axis.X)[0].edges() + faces.sort_by(Axis.X)[-1].edges(), EDGE)
    for screw in (SCREW_LOW, SCREW_TOP):
        hook -= wall_screw(*screw)
    return hook
