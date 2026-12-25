"""broom-mop-wall-holder: wall fork that a broom or mop hangs from by its head.

Spec: a wall plate with two arms. Push the handle in between the arms from the front, just below the head, and let go: the
head rests on the arms and the handle hangs down. The arm tips rise, so it cannot slide off. No friction, no moving parts.
Two countersunk wood screws, one above the arms and one in the gap between them.

Dimensions:
  Gap between the arms 31 mm: handle 22-28 mm  UNVERIFIED (common handles; measure the thickest place below the head)
  Broom or mop head wider than 50 mm, parallel to the wall  UNVERIFIED (typical is 200 mm or more)
  Head at most 50 mm deep (wall to room; household brooms 35-50)  UNVERIFIED: measure it. Deeper: raise ARM_LEN by the
  difference, otherwise the head lies on the raised tips and can slide off.
  Arms 65 mm deep with a flat seat of 53 mm, 12 mm wide, tips 8 mm above the seat  DESIGN
  Screws 2x 4 mm countersunk wood screw  STANDARD (DIN 7505), 52 mm apart  DESIGN
  Plate 55 x 85 x 5 mm  DESIGN

Assumptions: broom or mop up to 1.5 kg (a wet mop head). The back of the head touches the plate, so the handle hangs about half
a head depth (20-25 mm) in front of it.
Loads: 1.5 kg, permanent, on the two arms (declared at the end of the seat, the worst place).
Risks: a head narrower than the fork slips through. The arms are printed standing up: a hard knock from the side splits
them at the root (white line).
Accept: screw heads sit flush; the handle goes in without force; the broom stays when bumped.

Print: back of the plate on the bed, arms up, no supports (the tips rise at 45 degrees).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Wall at y=0, room at +Y.
PLATE_W = 55.0
PLATE_H = 85.0
PLATE_T = 5.0
PLATE_R = 5.0
HANDLE_GAP = 31.0           # clear width between the arms
ARM_W = 12.0
HEAD_DEPTH = 50.0           # deepest broom head, wall to room
ARM_LEN = 65.0              # from the plate front to the tip
SEAT_Z = 55.0               # top of the arms
ARM_ROOT_H = 28.0           # arm height at the plate
ARM_TIP_H = 10.0            # arm height below the seat at the tip
TIP_RISE = 8.0              # tip above the seat (45 degree slope)
TIP_FLAT = 4.0
EDGE = 1.0                  # softened arm edges
SCREW_LOW_Z = 20.0
SCREW_TOP_Z = 72.0

END = PLATE_T + ARM_LEN
SEAT_END = END - TIP_FLAT - TIP_RISE
ARM_X = (HANDLE_GAP + ARM_W) / 2
SCREW_LOW = ("W4", (0, PLATE_T, SCREW_LOW_Z), "-Y", PLATE_T)
SCREW_TOP = ("W4", (0, PLATE_T, SCREW_TOP_Z), "-Y", PLATE_T)

META = dict(
    material="PETG",        # permanent load
    quality="standard",
    standing=False,
    loads=[dict(at=(0, SEAT_END, SEAT_Z), grams=1500, root=((ARM_X, PLATE_T + 1, SEAT_Z - ARM_ROOT_H / 2), (0, 1, 0)))],
    print_orientation=(90, 0, 0),   # back of the plate on the bed
    supports="off",
    brim="auto",
    probes=[
        *screw_probes(*SCREW_LOW, what="lower screw"),
        *screw_probes(*SCREW_TOP, what="upper screw"),
        *[dict(kind="solid", a=(s * ARM_X, 0.5, SEAT_Z - 6), b=(s * ARM_X, END - 1, SEAT_Z - 6), d=5.0,
               what="arm joined to the plate") for s in (-1, 1)],
        *[dict(kind="solid", a=(s * ARM_X, END - 2, SEAT_Z - 4), b=(s * ARM_X, END - 2, SEAT_Z + TIP_RISE - 1.5), d=2.0,
               what="raised tip") for s in (-1, 1)],
        dict(kind="free", a=(0, PLATE_T + HEAD_DEPTH / 2, -30), b=(0, PLATE_T + HEAD_DEPTH / 2, PLATE_H + 30), d=29.0,
             what="handle hanging in the fork"),
        dict(kind="free", a=(-100, PLATE_T + HEAD_DEPTH / 2, SEAT_Z + HEAD_DEPTH / 2 + 0.1),
             b=(100, PLATE_T + HEAD_DEPTH / 2, SEAT_Z + HEAD_DEPTH / 2 + 0.1), d=HEAD_DEPTH - 0.2, what="broom head behind the tips"),
        dict(kind="free", a=(-100, PLATE_T + HEAD_DEPTH - 2, SEAT_Z + 2.1), b=(100, PLATE_T + HEAD_DEPTH - 2, SEAT_Z + 2.1), d=4.0,
             what="front lower edge of a 50 mm deep head"),
        *[dict(kind="solid", a=(s * ARM_X, PLATE_T, SEAT_Z - 3), b=(s * ARM_X, PLATE_T + HEAD_DEPTH, SEAT_Z - 3), d=4.0,
               what="flat seat under the whole head") for s in (-1, 1)],
        dict(kind="free", a=(0, PLATE_T + 16, SEAT_Z - 10), b=(0, END + 40, SEAT_Z - 10), d=29.0, what="handle going in from the front"),
    ],
)


def build() -> Part:
    plate = Pos(0, PLATE_T / 2, 0) * Box(PLATE_W, PLATE_T, PLATE_H, align=ON_BED)
    plate = fillet(plate.edges().filter_by(Axis.Y), PLATE_R)
    plate = chamfer(plate.faces().sort_by(Axis.Y)[0].edges(), 0.4)

    side = Polygon(
        (PLATE_T - 1, SEAT_Z - ARM_ROOT_H), (END, SEAT_Z - ARM_TIP_H), (END, SEAT_Z + TIP_RISE),
        (END - TIP_FLAT, SEAT_Z + TIP_RISE), (SEAT_END, SEAT_Z), (PLATE_T - 1, SEAT_Z), align=None)
    arm = extrude(Plane.YZ * side, ARM_W / 2, both=True)
    arm = chamfer(arm.edges().filter_by(lambda e: abs(e.tangent_at(0.5).X) < 0.01 and e.center().Y > PLATE_T), EDGE)

    part = plate + Pos(-ARM_X, 0, 0) * arm + Pos(ARM_X, 0, 0) * arm
    for screw in (SCREW_LOW, SCREW_TOP):
        part -= wall_screw(*screw)
    return part
