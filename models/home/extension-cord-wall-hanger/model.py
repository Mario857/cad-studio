"""extension-cord-wall-hanger: wall plate with two hooks, one above the other, for coiled extension cords.

Spec: hang one coil on each hook, or one long coil over the upper hook. The hook tips rise, so the coil cannot slide off.
Two countersunk wood screws beside the upper hook, reached straight from the front.

Dimensions:
  Hook 35 mm wide, 50 mm deep, tip 16 mm above the seat  DESIGN (a coil bundle up to about 40 mm thick)
  Hooks 55 mm apart  DESIGN
  Screws 2x 4 mm countersunk wood screw  STANDARD (DIN 7505), 70 mm apart  DESIGN
  Plate 90 x 120 x 5 mm  DESIGN

Assumptions: household cords of 8-15 mm, up to 1.5 kg per hook, coiled to 150 mm or more.
Loads: 1.5 kg of cord on each hook, permanent, declared at the end of the seat (worst place).
Risks: the hooks are printed standing up: overloaded, they split at the root (white line under the hook). Screws pull out
of plasterboard without proper plugs.
Accept: screw heads sit flush; a 5 m cord hangs on each hook and stays on when pulled forward lightly.

Print: back of the plate on the bed, hooks up, no supports (the tips rise at 45 degrees).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Wall at y=0, room at +Y.
PLATE_W = 90.0
PLATE_H = 120.0
PLATE_T = 5.0
PLATE_R = 6.0
SCREW_SPACING = 70.0        # horizontal
SCREW_Z = 100.0
HOOK_W = 35.0
HOOK_DEPTH = 50.0           # from the plate front to the tip
HOOK_TIP_T = 7.0            # hook thickness at the tip
HOOK_ROOT_T = 16.0          # hook thickness at the plate
HOOK_Z = (35.0, 90.0)       # seat heights
TIP_RISE = 16.0             # tip above the seat (45 degree slope)
TIP_FLAT = 5.0
EDGE = 1.5                  # softened hook edges

TIP_END = PLATE_T + HOOK_DEPTH
SEAT_END = TIP_END - TIP_FLAT - TIP_RISE
SCREWS = [("W4", (s * SCREW_SPACING / 2, PLATE_T, SCREW_Z), "-Y", PLATE_T) for s in (-1, 1)]

META = dict(
    material="PETG",        # permanent load
    quality="standard",
    standing=False,
    loads=[dict(at=(0, SEAT_END + 6, z), grams=1500, root=((0, PLATE_T + 1, z - HOOK_ROOT_T / 2), (0, 1, 0))) for z in HOOK_Z],
    print_orientation=(90, 0, 0),   # back of the plate on the bed
    supports="off",
    brim="auto",
    probes=[
        *screw_probes(*SCREWS[0], what="left screw"),
        *screw_probes(*SCREWS[1], what="right screw"),
        *[dict(kind="solid", a=(0, 0.5, z - 5), b=(0, TIP_END - 2, z - 5), d=5.0, what="hook joined to the plate") for z in HOOK_Z],
        *[dict(kind="solid", a=(0, TIP_END - 2.5, z - 4), b=(0, TIP_END - 2.5, z + TIP_RISE - 2), d=3.0, what="raised tip") for z in HOOK_Z],
        *[dict(kind="free", a=(-60, PLATE_T + 13, z + 13), b=(60, PLATE_T + 13, z + 13), d=24.0, what="cord bundle") for z in HOOK_Z],
    ],
)


def build() -> Part:
    plate = Pos(0, PLATE_T / 2, 0) * Box(PLATE_W, PLATE_T, PLATE_H, align=ON_BED)
    plate = fillet(plate.edges().filter_by(Axis.Y), PLATE_R)
    part = chamfer(plate.faces().sort_by(Axis.Y)[0].edges(), 0.4)

    side = Polygon(
        (PLATE_T - 1, -HOOK_ROOT_T), (TIP_END, -HOOK_TIP_T), (TIP_END, TIP_RISE), (TIP_END - TIP_FLAT, TIP_RISE),
        (SEAT_END, 0), (PLATE_T - 1, 0), align=None)
    hook = extrude(Plane.YZ * side, HOOK_W / 2, both=True)
    hook = chamfer(hook.edges().filter_by(lambda e: abs(e.tangent_at(0.5).X) < 0.01 and e.center().Y > PLATE_T), EDGE)
    for z in HOOK_Z:
        part += Pos(0, 0, z) * hook
    for screw in SCREWS:
        part -= wall_screw(*screw)
    return part
