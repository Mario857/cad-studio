"""bike-pump-wall-mount: wall fork that a floor pump hangs from by its T-handle.

Spec: a wall plate with two arms. The pump barrel goes between the arms, the T-handle lies across them, parallel to the
wall. The arm tips rise, so the handle cannot slide off the front. Lift the handle over the tips to take the pump down.
Two countersunk wood screws, both reached through the gap between the arms.

Dimensions:
  Gap between the arms 46 mm: barrel 32-45 mm  UNVERIFIED (typical floor pumps; measure barrel and its top cap)
  T-handle longer than 70 mm, up to 34 mm thick  UNVERIFIED (typical is 200 mm or more)
  Screws 2x 4 mm countersunk wood screw  STANDARD (DIN 7505), 60 mm apart  DESIGN
  Plate 80 x 100 x 5 mm, arms 8 mm thick, 60 mm long  DESIGN

Assumptions: pump up to 2 kg. Its foot is parallel to the handle, so it hangs flat along the wall; the barrel axis is
about 30-40 mm from the wall, so a foot deeper than about 70 mm touches the wall and tilts the pump (harmless).
Loads: 2 kg pump, permanent, on the two arms (declared at the outer end of the seat, the worst place).
Risks: arms are printed standing up, so a hard sideways knock splits them at the root: visible as a white line there.
Screws need wall plugs or a stud. PETG softens in a garage above about 60 degrees C.
Accept: screw heads sit flush; the barrel passes between the arms; the pump hangs for a day without the arms moving.

Print: back of the plate on the bed, arms up, no supports (the tips rise at 45 degrees).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Wall at y=0, room at +Y.
PUMP_GAP = 46.0             # clear width between the arms
ARM_THICK = 8.0
ARM_LEN = 60.0              # from the plate front to the tip
SEAT_Z = 72.0               # top of the arms: the handle lies here
ARM_ROOT_H = 28.0           # arm height at the plate
ARM_TIP_H = 14.0            # arm height below the seat at the tip
TIP_RISE = 14.0             # how far the tip stands above the seat (45 degree slope)
TIP_FLAT = 6.0
PLATE_W = 80.0
PLATE_H = 100.0
PLATE_T = 5.0
PLATE_R = 6.0
SCREW_SPACING = 60.0
EDGE = 1.0                  # softened arm edges

SEAT_END = PLATE_T + ARM_LEN - TIP_FLAT - TIP_RISE   # end of the flat seat
ARM_X = (PUMP_GAP + ARM_THICK) / 2
SCREWS = [("W4", (0, PLATE_T, PLATE_H / 2 + s * SCREW_SPACING / 2), "-Y", PLATE_T) for s in (-1, 1)]

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=(0, SEAT_END, SEAT_Z), grams=2000, root=((ARM_X, PLATE_T + 1, SEAT_Z - ARM_ROOT_H / 2), (0, 1, 0)))],
    print_orientation=(90, 0, 0),   # back of the plate on the bed
    supports="off",
    brim="auto",
    probes=[
        *screw_probes(*SCREWS[0], what="lower screw"),
        *screw_probes(*SCREWS[1], what="upper screw"),
        *[dict(kind="solid", a=(s * ARM_X, 0.5, SEAT_Z - 10), b=(s * ARM_X, PLATE_T + ARM_LEN - 1, SEAT_Z - 10), d=5.0,
               what="arm joined to the plate") for s in (-1, 1)],
        *[dict(kind="solid", a=(s * ARM_X, PLATE_T + ARM_LEN - 3, SEAT_Z - 5), b=(s * ARM_X, PLATE_T + ARM_LEN - 3, SEAT_Z + TIP_RISE - 2),
               d=3.0, what="raised tip") for s in (-1, 1)],
        dict(kind="free", a=(0, PLATE_T + PUMP_GAP / 2 + 0.5, -20), b=(0, PLATE_T + PUMP_GAP / 2 + 0.5, PLATE_H + 40),
             d=45.0, what="pump barrel"),
    ],
)


def build() -> Part:
    plate = Pos(0, PLATE_T / 2, 0) * Box(PLATE_W, PLATE_T, PLATE_H, align=ON_BED)
    plate = fillet(plate.edges().filter_by(Axis.Y), PLATE_R)
    plate = chamfer(plate.faces().sort_by(Axis.Y)[0].edges(), 0.4)

    end = PLATE_T + ARM_LEN
    side = Polygon(
        (PLATE_T - 1, SEAT_Z - ARM_ROOT_H), (end, SEAT_Z - ARM_TIP_H), (end, SEAT_Z + TIP_RISE),
        (end - TIP_FLAT, SEAT_Z + TIP_RISE), (SEAT_END, SEAT_Z), (PLATE_T - 1, SEAT_Z), align=None)
    arm = extrude(Plane.YZ * side, ARM_THICK / 2, both=True)
    arm = chamfer(arm.edges().filter_by(lambda e: abs(e.tangent_at(0.5).X) < 0.01 and e.center().Y > PLATE_T), EDGE)

    part = plate + Pos(-ARM_X, 0, 0) * arm + Pos(ARM_X, 0, 0) * arm
    for screw in SCREWS:
        part -= wall_screw(*screw)
    return part
