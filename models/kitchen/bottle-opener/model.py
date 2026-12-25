"""bottle-opener: wall-mounted crown cap opener; a steel washer is the tooth, the print is only the body.

Spec: Plate 40 x 100 x 8 mm with a C-shaped hood. Push the cap up into the hood with the bottle leaning about 45 deg
away from the wall, then push the bottle down: the cap top rolls on the hood, the washer edge pulls the crimp off.
Hardware: 2 x W4.5 countersunk wood screws into a stud or good plugs, 1 x M5 large washer (DIN 9021, 15 x 1.2 mm),
1 x M5x16 button or pan head bolt (from below), 1 x M5 nut (between washer and hood, held by the back of the pocket).
Assembly: slide the washer in from the side, its rear edge in the slot in the back of the pocket; nut on top, bolt from below.
Do NOT use it without the washer: a plastic edge would be chewed off after a few caps.

Dimensions:
  - Crimped cap outside diameter 28.8 mm  UNVERIFIED (from memory; pocket has 3 mm of play, the washer edge does the catching)
  - Cap height 6.0 mm  STANDARD (EN 17177, 26 mm crown cap, 6 mm high)
  - Washer 15 x 5.3 x 1.2 mm  STANDARD (DIN 9021 M5); nut 8 mm across flats, 4.7 mm high  STANDARD (ISO 4032 M5)
  - Slot for the rear edge of the washer 1.6 mm high, 0.4 mm play behind it  DESIGN
  - Hole for W4.5 screws  STANDARD (DIN 7505)
  - Plate, hood thickness, 45 deg tilt, 4 mm washer overhang  DESIGN
Assumptions: 26 mm pry-off crowns, bottles up to about 65 mm diameter, opener screwed into something solid.
Loads: 80 N at the washer edge for a moment, many times. Weight: none. Body stress is low (see strength), the edge is steel.
Risks: Screws pulling out of drywall without a stud (plate moves); nut working loose (washer turns: retighten, or use a
  self-locking nut); cap size differs, then the washer does not reach under the crimp.
Accept: a cap goes in and catches at the first try; ten caps opened, no white stress marks at the hood corners.
  First print advice: change WIDTH to 14 for a 28 minute, 17 g slice and try a cap by hand with the washer clamped on.
Print: on its side, no supports, so the layers follow the C and the load never pulls them apart. PETG: tough, indoor.
"""

from math import cos, radians, sin

from build123d import *

from cadlib import *

# Plate (wall at y=0, room at +Y)
WIDTH = 40.0
PLATE_H = 100.0
PLATE_T = 8.0
SCREW_SIZE = "W4.5"
SCREW_EDGE = 12.0

# Crown cap; local axes: v = the way the cap faces (up and to the wall), u = along the cap top, away from the wall
TILT = 45.0
CAP_OD = 28.8
CAP_H = 6.0
CAP_PLAY = 0.6  # between crimp edge and washer
CAP_Y, CAP_Z = 21.0, 48.0  # cap centre, on the hood surface

# Steel tooth
WASHER_OD, WASHER_T = 15.0, 1.2
NUT_AF = 8.0
TOOTH_U = 12.0  # washer edge
BOLT_U = TOOTH_U + WASHER_OD / 2

# Hood
HOOD_T = 9.0
LIP_T = 9.0
WALL_T = 9.0  # 5.3 mm left behind the washer slot
LIP_U = 16.0  # plastic edge, 4 mm behind the washer edge
POCKET_U = BOLT_U + NUT_AF / 2 + 0.15  # flat that keeps the nut from turning
OUT_U = POCKET_U + WALL_T
SLOT_U = BOLT_U + WASHER_OD / 2 + 0.4  # the washer reaches past the nut flat: slot in the pocket wall, open at both sides
SLOT_V = WASHER_T + 0.4
LIP_V = -(CAP_H + CAP_PLAY + WASHER_T)
GUSSET = 14.0

S, C = sin(radians(TILT)), cos(radians(TILT))


def yz(u: float, v: float) -> tuple[float, float]:
    return CAP_Y + u * C - v * S, CAP_Z + u * S + v * C


def xyz(u: float, v: float) -> tuple[float, float, float]:
    return (0.0, *yz(u, v))


TOP = (SCREW_SIZE, (0, PLATE_T, PLATE_H - SCREW_EDGE), "-Y", PLATE_T)
BOTTOM = (SCREW_SIZE, (0, PLATE_T, SCREW_EDGE), "-Y", PLATE_T)
PRY = dict(at=xyz(TOOTH_U + 0.5, LIP_V + WASHER_T), newtons=80, dir=(0, S, -C))
ENTRY_U = TOOTH_U - 0.6 - CAP_OD / 2  # where the cap passes the washer

META = dict(
    material="PETG",
    quality="strong",
    standing=False,
    force=[
        dict(**PRY, root=(xyz(POCKET_U - 0.5, LIP_V - LIP_T / 2), (0, C, S))),  # lip
        dict(**PRY, root=(xyz((SLOT_U + OUT_U) / 2, LIP_V + SLOT_V / 2), (0, -S, C))),  # wall behind the washer slot
        dict(**PRY, root=((0, PLATE_T + 0.2, CAP_Z - 4), (0, 1, 0))),  # hood meets plate
    ],
    print_orientation=(0, 90, 0),
    supports="off",  # the 0.6 cm2 the check reports is the roof of the 5 mm screw holes, lying as printed: short bridges
    brim="auto",
    probes=[
        *screw_probes(*TOP, what="top screw"),
        *screw_probes(*BOTTOM, what="bottom screw"),
        dict(kind="hole", a=xyz(BOLT_U, LIP_V + 1), b=xyz(BOLT_U, LIP_V - LIP_T - 1), d=5.0, what="tooth bolt"),
        dict(kind="free", a=xyz(ENTRY_U, -60), b=xyz(ENTRY_U, -0.1), d=CAP_OD, what="cap goes in"),
        dict(kind="free", a=xyz(BOLT_U, LIP_V + 0.1), b=xyz(BOLT_U, -0.1), d=NUT_AF, what="nut"),
        dict(kind="free", a=xyz(BOLT_U, LIP_V + 0.1), b=xyz(BOLT_U, LIP_V + 0.1 + WASHER_T), d=WASHER_OD, what="whole washer in place"),
        dict(kind="free", a=(WIDTH / 2 + 10, *yz(SLOT_U - 1, LIP_V + SLOT_V / 2)), b=(-WIDTH / 2 - 10, *yz(SLOT_U - 1, LIP_V + SLOT_V / 2)),
             d=WASHER_T, what="washer slides in from the side"),
        dict(kind="solid", a=(WIDTH / 4, *yz(LIP_U + 1, LIP_V - 1)), b=(WIDTH / 4, *yz(OUT_U - 1, LIP_V - 1)), d=1.0,
             what="lip carries washer"),
        dict(kind="solid", a=(0, 2, CAP_Z - 8), b=xyz(OUT_U - 3, HOOD_T / 2), d=3.0, what="hood joined to plate"),
    ],
)


def build() -> Part:
    pocket_z = yz((PLATE_T - CAP_Y) / C, 0)[1]
    outer_u = (PLATE_T + GUSSET / 2 - CAP_Y + HOOD_T * S) / C
    outer = yz(outer_u, HOOD_T)
    profile = Polygon(
        (0, 0), (PLATE_T, 0), (PLATE_T, pocket_z),
        yz(POCKET_U, 0), yz(POCKET_U, LIP_V + SLOT_V), yz(SLOT_U, LIP_V + SLOT_V), yz(SLOT_U, LIP_V), yz(LIP_U, LIP_V), yz(LIP_U, LIP_V - LIP_T),
        yz(OUT_U - 3, LIP_V - LIP_T), yz(OUT_U, LIP_V - LIP_T + 3), yz(OUT_U, HOOD_T - 3), yz(OUT_U - 3, HOOD_T),
        outer, (PLATE_T, outer[1] + GUSSET / 2), (PLATE_T, PLATE_H), (0, PLATE_H),
        align=None,
    )
    part = extrude(Plane.YZ * profile, WIDTH / 2, both=True)
    part = chamfer(part.faces().sort_by(Axis.X)[0].edges() + part.faces().sort_by(Axis.X)[-1].edges(), 0.4)
    part -= wall_screw(*TOP) + wall_screw(*BOTTOM)
    part -= Pos(*xyz(BOLT_U, LIP_V + 0.5)) * Rot(TILT, 0, 0) * bolt_hole("M5", LIP_T + 2, head=None)
    return part
