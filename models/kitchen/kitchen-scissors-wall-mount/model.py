"""kitchen-scissors-wall-mount: wall holder for kitchen scissors, closed blades point down into a sleeve.

Spec: 80 x 100 mm back plate with a 70 mm sleeve in front of it. The closed blades drop into the sleeve from above until
      the handles (or the pivot) rest on its rim. The sleeve is open at the bottom, so water and crumbs fall through.
      Two countersunk wood screws beside the sleeve, open from the front.
Dimensions:
  Closed blades <= 25 mm wide, <= 5 mm thick     UNVERIFIED (typical kitchen scissors: measure 70 mm above the tips)
  Sleeve 27 x 7 at the rim, 25 x 5 at the bottom UNVERIFIED (follows from the blades)
  Sleeve 70 mm long, 14 mm deep with the plate   DESIGN
  Screws 4 mm countersunk wood, head 8 mm        STANDARD (DIN 7505), holes 56 mm apart, 80 mm above the bottom  DESIGN
Assumptions: scissors <= 250 g. Blades longer than the sleeve stick out at the bottom: hang it out of reach of children
      and not above a place where hands work.
Loads: 250 g on the sleeve rim, permanent; a push of 20 N when the scissors are dropped in.
Risks: wider or thicker blades stop early and stand higher; blades much thinner than 5 mm rattle.
Accept: the closed scissors slide in by their own weight and come out with one hand; both screw heads end flush.
Kept WARN: tall and narrow on the bed (upright on purpose, see print_orientation): the brim holds it.
"""

from build123d import *

from cadlib import *

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 100.0
PLATE_THICKNESS = 4.0
PLATE_R = 8.0
SLEEVE_HEIGHT = 70.0
SLEEVE_WALL = 3.0
SLOT_WIDTH = 25.0
SLOT_THICKNESS = 5.0
SLOT_TAPER = 2.0             # the rim is this much wider and thicker than the bottom
SCREW_SIZE = "W4"
SCREW_SPACING = 56.0
SCREW_Z = 80.0
BED_CHAMFER = 0.4

RIM_W, RIM_T = SLOT_WIDTH + SLOT_TAPER, SLOT_THICKNESS + SLOT_TAPER
SLEEVE_W = RIM_W + 2 * SLEEVE_WALL
DEPTH = PLATE_THICKNESS + RIM_T + SLEEVE_WALL            # wall at y = 0, room at +Y
SLOT_Y = PLATE_THICKNESS + SLOT_THICKNESS / 2            # slot back face = front face of the plate
SCREWS = [(SCREW_SIZE, (s * SCREW_SPACING / 2, PLATE_THICKNESS, SCREW_Z), "-Y", PLATE_THICKNESS) for s in (-1, 1)]
RIM = (0, DEPTH - SLEEVE_WALL / 2, SLEEVE_HEIGHT)
PLATE_ROOT = ((0, PLATE_THICKNESS / 2, SLEEVE_HEIGHT + 1), (0, 0, 1))

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=RIM, grams=250, root=PLATE_ROOT)],
    force=[dict(at=RIM, newtons=20, dir=(0, 0, -1), root=PLATE_ROOT)],
    probes=[
        *[p for s, name in zip(SCREWS, ("left screw", "right screw")) for p in screw_probes(*s, what=name)],
        *[dict(kind="free", a=(x, SLOT_Y, SLEEVE_HEIGHT + 1), b=(x, SLOT_Y, -1), d=SLOT_THICKNESS - 0.4, what=f"blade slot {name}")
          for x, name in ((-SLOT_WIDTH / 2 + 3, "left"), (0, "middle"), (SLOT_WIDTH / 2 - 3, "right"))],
        dict(kind="free", a=(0, PLATE_THICKNESS + 10.5, SLEEVE_HEIGHT + 0.5), b=(0, PLATE_THICKNESS + 10.5, SLEEVE_HEIGHT + 60), d=20,
             what="handles above the sleeve"),
        *[dict(kind="solid", a=(x, SLOT_Y, SLEEVE_HEIGHT - 5), b=(x, SLOT_Y, 5), d=2, what="sleeve side wall")
          for x in (-SLEEVE_W / 2 + 1.5, SLEEVE_W / 2 - 1.5)],
    ],
    print_orientation=(0, 0, 0),    # upright: the 25 mm wide slot would be an unsupported ceiling lying down
    supports="off",
    brim="on",                      # 100 mm tall on a narrow foot
)


def build() -> Part:
    plate = Box(PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT, align=(Align.CENTER, Align.MIN, Align.MIN))
    plate = fillet(plate.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1], PLATE_R)
    sleeve = Box(SLEEVE_W, DEPTH, SLEEVE_HEIGHT, align=(Align.CENTER, Align.MIN, Align.MIN))
    sleeve = fillet(sleeve.edges().filter_by(Axis.Z).group_by(Axis.Y)[-1], 2.5)
    part = chamfer((plate + sleeve).edges().group_by(Axis.Z)[0], BED_CHAMFER)

    def section(z: float, grow: float):
        w, t = SLOT_WIDTH + grow, SLOT_THICKNESS + grow
        return Plane.XY.offset(z) * Pos(0, PLATE_THICKNESS + t / 2) * RectangleRounded(w, t, 1.0)

    part -= loft([section(0, 0), section(SLEEVE_HEIGHT, SLOT_TAPER)])
    for screw in SCREWS:
        part -= wall_screw(*screw)
    return part
