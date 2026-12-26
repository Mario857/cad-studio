"""bike-helmet-hook: wall-mounted J-hook for hanging a bike helmet by its straps.

Spec: a flat J-hook, one profile of constant width. It reaches 95 mm from the wall and its tip rises, so the strap cannot
slide off. One screw above the tip, one below the arm: both are reached straight from the front.

Dimensions:
  Hook width 24 mm: carries a 15-25 mm chin strap flat  DESIGN
  Reach 95 mm from the wall, 78 mm of seat  DESIGN (the helmet turns flat to the wall if it is deeper)
  Tip rises 20 mm above the seat  DESIGN
  Screws 2x 4 mm countersunk wood screw  STANDARD (DIN 7505), 64 mm apart  DESIGN
  Plate 24 x 84 x 6 mm, arm 10 mm thick  DESIGN

Assumptions: one helmet of 200-500 g, hung by the closed chin strap or the webbing, not by the vents.
Loads: 0.5 kg helmet, permanent, declared at the tip (worst place).
Risks: someone hangs a bag or leans on it: the arm bends at the root or the upper screw pulls out of the wall. Use plugs or a stud.
Accept: screw heads sit flush; the helmet hangs by its strap and stays on when bumped.

Print: on its side, so the load runs along the layers. No supports.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Wall at y=0, room at +Y.
WIDTH = 24.0
PLATE_H = 84.0
PLATE_T = 6.0
HOOK_REACH = 95.0           # wall to the front of the tip
ARM_T = 10.0
SEAT_Z = 40.0               # top of the arm
TIP_RISE = 20.0             # above the seat
TIP_T = 8.0
GUSSET = 10.0               # 45 degree wedge under the arm
SEAT_R = 8.0                # inner radius between arm and tip
EDGE = 1.5                  # edges softened for the strap
SCREW_LOW_Z = 10.0
SCREW_TOP_Z = 74.0

SCREW_LOW = ("W4", (0, PLATE_T, SCREW_LOW_Z), "-Y", PLATE_T)
SCREW_TOP = ("W4", (0, PLATE_T, SCREW_TOP_Z), "-Y", PLATE_T)
TIP_Y = HOOK_REACH - TIP_T / 2

META = dict(
    material="PETG",        # permanent load
    quality="standard",
    standing=False,
    loads=[dict(at=(0, HOOK_REACH - TIP_T, SEAT_Z), grams=500, root=((0, PLATE_T + GUSSET + 1, SEAT_Z - ARM_T / 2), (0, 1, 0)))],
    print_orientation=(0, 90, 0),   # on its side: load along the layers
    supports="off",
    brim="auto",
    probes=[
        *screw_probes(*SCREW_LOW, what="lower screw"),
        *screw_probes(*SCREW_TOP, what="upper screw"),
        dict(kind="solid", a=(0, 0.5, SEAT_Z - ARM_T / 2), b=(0, HOOK_REACH - 4, SEAT_Z - ARM_T / 2), d=6.0, what="arm joined to the plate"),
        dict(kind="solid", a=(0, TIP_Y, SEAT_Z - 5), b=(0, TIP_Y, SEAT_Z + TIP_RISE - 4), d=5.0, what="raised tip"),
        dict(kind="free", a=(-30, HOOK_REACH / 2, SEAT_Z + 11), b=(30, HOOK_REACH / 2, SEAT_Z + 11), d=20.0, what="strap"),
    ],
)


def build() -> Part:
    base = SEAT_Z - ARM_T
    side = Polygon(
        (0, 0), (PLATE_T, 0), (PLATE_T, base - GUSSET), (PLATE_T + GUSSET, base), (HOOK_REACH, base),
        (HOOK_REACH, SEAT_Z + TIP_RISE), (HOOK_REACH - TIP_T, SEAT_Z + TIP_RISE), (HOOK_REACH - TIP_T, SEAT_Z),
        (PLATE_T, SEAT_Z), (PLATE_T, PLATE_H), (0, PLATE_H), align=None)

    def corners(y, z):
        return side.vertices().filter_by(lambda v: abs(v.X - y) < 0.01 and abs(v.Y - z) < 0.01)

    side = fillet(corners(HOOK_REACH, base), ARM_T)
    side = fillet(corners(HOOK_REACH - TIP_T, SEAT_Z), SEAT_R)
    side = fillet(corners(PLATE_T, SEAT_Z), 4)
    side = fillet(corners(HOOK_REACH, SEAT_Z + TIP_RISE) + corners(HOOK_REACH - TIP_T, SEAT_Z + TIP_RISE), TIP_T / 2 - 0.2)
    hook = extrude(Plane.YZ * side, WIDTH / 2, both=True)
    faces = hook.faces().filter_by(Axis.X)
    hook = chamfer(faces.sort_by(Axis.X)[0].edges() + faces.sort_by(Axis.X)[-1].edges(), EDGE)
    for screw in (SCREW_LOW, SCREW_TOP):
        hook -= wall_screw(*screw)
    return hook
