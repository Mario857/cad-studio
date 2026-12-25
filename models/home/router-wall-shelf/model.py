"""router-wall-shelf: wall-mounted ventilated shelf for Wi-Fi router or mesh node.

Spec: L-shaped shelf, back plate on the wall, for a router/mesh node up to 180 x 140 mm footprint. Two countersunk
      wood screws side by side above the shelf, open from the front. The device stands on three runners over four vent
      slots, a front lip keeps it from sliding off, 8 mm stay free behind it for plugs and cables.
Dimensions:
  Shelf 180 x 140 mm (device footprint)          UNVERIFIED (typical router; measure yours, a smaller one is fine)
  Back plate 180 wide, 70 tall, 5 thick          DESIGN
  Screws 4.5 mm countersunk wood, head 9 mm      STANDARD (DIN 7505), holes 140 mm apart, 55 mm above the shelf bottom  DESIGN
  Shelf 3.6 mm thick, runners 4.4 mm high        DESIGN
  Front lip 15 mm, 7 mm above the runners       DESIGN
  Wall offset 8 mm for plugs                     DESIGN (angled or bulky plugs need more: use the open sides)
Assumptions: router <= 500 g, stands flat. Solid wall: two plugs + 4.5 x 40 screws; plasterboard: hollow-wall anchors.
Loads: 500 g in the middle of the shelf, permanent; a hand pressing 20 N on the front lip.
Risks: a warm router over years lets the shelf sag at the front (visible gap under the device); a device wider than 180 mm
      sticks out at the open sides.
Accept: both screws go in straight past the shelf and end flush; the device sits level behind the lip; no rocking.
"""

from build123d import *

from cadlib import *

SHELF_WIDTH = 180.0
SHELF_DEPTH = 140.0
SHELF_THICKNESS = 3.6
BACKPLATE_HEIGHT = 70.0
BACKPLATE_THICKNESS = 5.0
ROOT_CHAMFER = 8.0           # 45 deg reinforcement in the corner, hidden in the wall offset
FRONT_LIP_HEIGHT = 15.0
FRONT_LIP_THICKNESS = 3.0
WALL_OFFSET = 8.0
SCREW_SIZE = "W4.5"
SCREW_SPACING = 140.0
SCREW_Z = 55.0
VENT_SLOT_WIDTH = 12.0
VENT_SLOT_LENGTH = 100.0
VENT_SLOTS = 4
RUNNER_THICKNESS = 3.0
RUNNER_HEIGHT = 4.4
CORNER_R = 4.0
BED_CHAMFER = 0.4

TRAY_Y0 = BACKPLATE_THICKNESS + WALL_OFFSET              # wall at y = 0, room at +Y
TRAY_Y1 = TRAY_Y0 + SHELF_DEPTH
DEPTH = TRAY_Y1 + FRONT_LIP_THICKNESS
MID_Y = (TRAY_Y0 + TRAY_Y1) / 2
SLOT_X = [SHELF_WIDTH / (VENT_SLOTS + 1) * (i + 1) - SHELF_WIDTH / 2 for i in range(VENT_SLOTS)]
RUNNER_X = [(a + b) / 2 for a, b in zip(SLOT_X, SLOT_X[1:])]
SCREWS = [(SCREW_SIZE, (s * SCREW_SPACING / 2, BACKPLATE_THICKNESS, SCREW_Z), "-Y", BACKPLATE_THICKNESS) for s in (-1, 1)]
SHELF_ROOT = ((0, TRAY_Y0, SHELF_THICKNESS / 2), (0, 1, 0))
PLATE_ROOT = ((0, BACKPLATE_THICKNESS / 2, SHELF_THICKNESS + ROOT_CHAMFER), (0, 0, 1))

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=(0, MID_Y, SHELF_THICKNESS + RUNNER_HEIGHT), grams=500, root=SHELF_ROOT)],
    force=[
        dict(at=(0, DEPTH - 1, FRONT_LIP_HEIGHT), newtons=20, dir=(0, 0, -1), root=SHELF_ROOT),
        dict(at=(0, DEPTH - 1, FRONT_LIP_HEIGHT), newtons=20, dir=(0, 0, -1), root=PLATE_ROOT),
    ],
    probes=[
        *[p for s, name in zip(SCREWS, ("left screw", "right screw")) for p in screw_probes(*s, what=name)],
        *[dict(kind="free", a=(x, MID_Y + dy, -1), b=(x, MID_Y + dy, SHELF_THICKNESS + 1), d=VENT_SLOT_WIDTH - 1, what="vent slot")
          for x in SLOT_X for dy in (-40, 0, 40)],
        dict(kind="free", a=(0, TRAY_Y0, 30), b=(0, TRAY_Y1, 30), d=40, what="room for the device"),
    ],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
)


def build() -> Part:
    t, s, c = BACKPLATE_THICKNESS, SHELF_THICKNESS, ROOT_CHAMFER
    profile = Polygon(
        (0, 0), (DEPTH, 0), (DEPTH, FRONT_LIP_HEIGHT), (TRAY_Y1, FRONT_LIP_HEIGHT), (TRAY_Y1, s),
        (t + c, s), (t, s + c), (t, BACKPLATE_HEIGHT), (0, BACKPLATE_HEIGHT), align=None)
    part = extrude(Plane.YZ * profile, SHELF_WIDTH / 2, both=True)
    part = fillet(part.edges().filter_by(Axis.Z).group_by(Axis.Y)[-1], 2.5)               # front corners
    part = fillet(part.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1], CORNER_R)         # top corners of the plate
    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    for x in RUNNER_X:
        part += Pos(x, MID_Y, s - 0.5) * Box(RUNNER_THICKNESS, SHELF_DEPTH + 1, RUNNER_HEIGHT + 0.5, align=ON_BED)
    for x in SLOT_X:
        part -= Pos(x, MID_Y, s + 1) * Rot(0, 0, 90) * slot(VENT_SLOT_LENGTH, VENT_SLOT_WIDTH, s + 2)
    for screw in SCREWS:
        part -= wall_screw(*screw)
    return part
