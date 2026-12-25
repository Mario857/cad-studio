"""foil-cling-film-cutter: wall cradle with a blunt tear edge for a 30 cm roll of foil, baking paper or cling film.

Spec: the roll drops from above into an open trough between two side walls and turns on its own outside, so the size of
      the cardboard core does not matter. Pull the sheet forward over the front wall and down: the toothed edge tears it.
      Two countersunk wood screws in the back plate above the roll, open from the front.
What the edge can do: start and guide a tear in aluminium foil and baking paper, pulled down sharply from one end.
What it cannot do: cut. Cling film mostly stretches over printed teeth: use scissors or the metal edge of its own box.
Dimensions:
  Roll length up to 302 mm                       UNVERIFIED (sold as 29, 29.5 or 30 cm, measure the core)
  Roll diameter up to 60 mm                      UNVERIFIED (typical household roll, new)
  Trough 304 mm long, 62 mm wide                 UNVERIFIED (follows from the roll)
  Teeth 2.5 mm high, 6 mm apart, tips 1.2 x 1.6 mm flat   DESIGN (blunt on purpose: fingers reach over them for the sheet)
  Back plate 80 mm, front wall 35 mm tall        DESIGN
  Screws 4 mm countersunk wood, head 8 mm        STANDARD (DIN 7505), 160 mm apart, 72 mm above the bottom  DESIGN
Assumptions: full roll <= 800 g. 310 mm long: needs a bed of that length (H2C along Y), it does not fit a 256 mm printer.
Safety: the food side of the sheet should touch the edge only at the tear line. Wipe the edge, no dishwasher (PETG softens at
      about 75 C), not above or beside the hob. A chipped tooth can end up in food: look at the edge now and then and
      replace the part when one is missing. The tips do not cut skin in normal use, but do not run a hand along them.
Loads: 800 g roll, permanent; 30 N down on the front edge while tearing.
Risks: teeth wear or chip first (the tear runs off to the side); screws in plasterboard without anchors pull out.
Accept: the roll drops in and turns freely; ten foil sheets tear off with one pull each; both screw heads end flush.
"""

from build123d import *

from cadlib import *

ROLL_LENGTH = 302.0
ROLL_D = 60.0
ROLL_CLEAR = 2.0
BACK_HEIGHT = 80.0
BACK_THICK = 4.0
FLOOR_T = 2.4
FRONT_T = 2.4
FRONT_HEIGHT = 35.0
END_T = 3.0
END_BACK_HEIGHT = 60.0       # side walls slope from here down to the front wall
ROOT_CHAMFER = 8.0           # 45 deg reinforcement along both long inside corners
TOOTH_PITCH = 6.0
TOOTH_H = 2.5
TOOTH_T = 1.6
TOOTH_TIP = 1.2
WINDOW_W = 12.0              # upright windows in the back plate with a 45 deg top, save material
WINDOW_H = 38.0
WINDOW_Z = 37.0
WINDOW_PITCH = 20.0
BACK_R = 8.0
SCREW_SIZE = "W4"
SCREW_SPACING = 160.0
SCREW_Z = 72.0
BED_CHAMFER = 0.4

INNER_L = ROLL_LENGTH + ROLL_CLEAR
INNER_D = ROLL_D + ROLL_CLEAR
LENGTH = INNER_L + 2 * END_T
FRONT_Y = BACK_THICK + INNER_D                           # wall at y = 0, room at +Y
DEPTH = FRONT_Y + FRONT_T
EDGE_Z = FRONT_HEIGHT + TOOTH_H
TEETH = int((INNER_L - 4) / TOOTH_PITCH)
TOOTH_X = [(i - (TEETH - 1) / 2) * TOOTH_PITCH for i in range(TEETH)]
ROLL_Y, ROLL_Z = BACK_THICK + INNER_D / 2, FLOOR_T + 1 + ROLL_D / 2
SCREWS = [(SCREW_SIZE, (s * SCREW_SPACING / 2, BACK_THICK, SCREW_Z), "-Y", BACK_THICK) for s in (-1, 1)]
BACK_ROOT = ((0, BACK_THICK / 2, FLOOR_T + ROOT_CHAMFER), (0, 0, 1))
FLOOR_ROOT = ((0, BACK_THICK + ROOT_CHAMFER, FLOOR_T / 2), (0, 1, 0))

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=(0, ROLL_Y, FLOOR_T), grams=800, root=BACK_ROOT)],
    force=[dict(at=(0, FRONT_Y + 1, EDGE_Z), newtons=30, dir=(0, 0, -1), root=root) for root in (BACK_ROOT, FLOOR_ROOT)],
    probes=[
        *[p for s, name in zip(SCREWS, ("left screw", "right screw")) for p in screw_probes(*s, what=name)],
        dict(kind="free", a=(-ROLL_LENGTH / 2, ROLL_Y, ROLL_Z), b=(ROLL_LENGTH / 2, ROLL_Y, ROLL_Z), d=ROLL_D, what="roll in the trough"),
        *[dict(kind="free", a=(x, ROLL_Y, ROLL_Z), b=(x, ROLL_Y, ROLL_Z + 80), d=ROLL_D, what="roll drops in")
          for x in (-ROLL_LENGTH / 2 + ROLL_D / 2, 0, ROLL_LENGTH / 2 - ROLL_D / 2)],
        *[dict(kind="solid", a=(s * (INNER_L / 2 + END_T / 2), BACK_THICK + 1, FRONT_HEIGHT - 5),
               b=(s * (INNER_L / 2 + END_T / 2), DEPTH - 1, FRONT_HEIGHT - 5), d=END_T - 0.6, what="side wall") for s in (-1, 1)],
    ],
    print_orientation=(0, 0, 90),   # upright, long side along the 320 mm axis of the bed
    supports="off",
    brim="auto",
)


def build() -> Part:
    c, half = ROOT_CHAMFER, LENGTH / 2
    trough = Polygon(
        (0, 0), (DEPTH, 0), (DEPTH, FRONT_HEIGHT), (FRONT_Y, FRONT_HEIGHT), (FRONT_Y, FLOOR_T + c), (FRONT_Y - c, FLOOR_T),
        (BACK_THICK + c, FLOOR_T), (BACK_THICK, FLOOR_T + c), (BACK_THICK, BACK_HEIGHT), (0, BACK_HEIGHT), align=None)
    part = extrude(Plane.YZ * trough, half, both=True)
    end = extrude(Plane.YZ * Polygon((0, 0), (DEPTH, 0), (DEPTH, FRONT_HEIGHT), (BACK_THICK, END_BACK_HEIGHT), (0, END_BACK_HEIGHT),
                                     align=None), END_T / 2, both=True)
    for s in (-1, 1):
        part += Pos(s * (half - END_T / 2), 0, 0) * end
    part = fillet(part.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1], BACK_R)
    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)

    foot, tip = TOOTH_PITCH / 2 - 0.2, TOOTH_TIP / 2
    tooth = extrude(Plane.XZ * Polygon((-foot, -0.5), (foot, -0.5), (foot, 0), (tip, TOOTH_H), (-tip, TOOTH_H), (-foot, 0), align=None),
                    TOOTH_T / 2, both=True)
    part += [Pos(x, DEPTH - TOOTH_T / 2, FRONT_HEIGHT) * tooth for x in TOOTH_X]

    w, h = WINDOW_W / 2, WINDOW_H / 2
    window = extrude(Plane.XZ * Polygon((-w, -h), (w, -h), (w, h - w), (0, h), (-w, h - w), align=None), 2 * BACK_THICK, both=True)
    windows = int((LENGTH - 30) / WINDOW_PITCH)
    for i in range(windows):
        x = (i - (windows - 1) / 2) * WINDOW_PITCH
        part -= Pos(x, 0, WINDOW_Z) * window
    for screw in SCREWS:
        part -= wall_screw(*screw)
    return part
