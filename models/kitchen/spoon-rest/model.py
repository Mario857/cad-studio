"""spoon-rest: countertop tray for wet cooking spoons and spatulas.

Spec: 200 x 100 mm oval dish, 10 mm high with a 6 mm rim. Three 5 mm channels in the floor run from the centre to the
rim, so the spoon lies on the dry floor and drips collect in the channels. The channels stop at the rim: open to the
outside they would drip on the counter. Holds 1-2 large cooking spoons; rinse in the sink.

Dimensions (nothing mates with it):
  Overall 200 x 100 mm, 10 mm high, rim 6 mm  DESIGN
  Floor 3.4 mm, channels 1.6 mm deep, 1.8 mm left under them  DESIGN (the floor was 2.5 mm, too thin for real channels)

Assumptions: Utensils up to 50 g each; flat counter next to the stove, not on it.
Loads: up to 100 g of utensils resting on the floor, for the length of a meal.
Risks: PETG softens near 70-75 degC: a metal ladle straight from the pan can mark or bend the floor, so let it drip first
  (wood and silicone are fine). Layer lines hold food: wash it right away by hand, no raw meat or egg utensils, replace it
  when it no longer comes clean. Not dishwasher safe.
Accept: a spoon of water poured in the middle runs into the channels and stays in the dish; it does not rock.
"""

from math import cos, radians, sin

from build123d import *

from cadlib import *

# Parameters
LENGTH = 200.0
WIDTH = 100.0
HEIGHT = 10.0
RIM_WIDTH = 6.0
FLOOR_T = 3.4
CHANNEL_WIDTH = 5.0
CHANNEL_DEPTH = 1.6
CHANNEL_ANGLES = (0, 120, 240)
A, B = LENGTH / 2 - RIM_WIDTH, WIDTH / 2 - RIM_WIDTH  # inside half axes


def reach(angle: float) -> float:
    """Distance from the centre to the inside of the rim."""
    return 1 / ((cos(radians(angle)) / A) ** 2 + (sin(radians(angle)) / B) ** 2) ** 0.5


def along(angle: float, r: float, z: float) -> tuple[float, float, float]:
    return r * cos(radians(angle)), r * sin(radians(angle)), z


CHANNEL_Z = FLOOR_T - CHANNEL_DEPTH

META = dict(
    material="PETG",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 8), grams=100)],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        *[dict(kind="free", a=along(t, 3, CHANNEL_Z + 0.8), b=along(t, reach(t) - 3, CHANNEL_Z + 0.8), d=1.4, what=f"channel {t} deg")
          for t in CHANNEL_ANGLES],
        *[dict(kind="solid", a=along(t, reach(t) + 1.5, 1), b=along(t, reach(t) + 1.5, HEIGHT - 1.2), d=1.0, what=f"rim closed {t} deg")
          for t in CHANNEL_ANGLES],
        *[dict(kind="solid", a=along(t + 20, 25, CHANNEL_Z - 1), b=along(t + 20, 25, FLOOR_T - 0.1), d=3.0, what=f"dry floor beside {t} deg")
          for t in CHANNEL_ANGLES],
        dict(kind="solid", a=(0, 0, 0.1), b=(0, 0, CHANNEL_Z - 0.1), d=4.0, what="floor under channels"),
    ],
)


def build() -> Part:
    part = extrude(Plane.XY * Ellipse(LENGTH / 2, WIDTH / 2), HEIGHT)
    part = chamfer(part.edges().group_by(Axis.Z)[0], 0.4)
    part = chamfer(part.edges().group_by(Axis.Z)[-1], 0.8)
    inside = extrude(Plane.XY * Ellipse(A, B), HEIGHT)
    channels = Cylinder(CHANNEL_WIDTH / 2, CHANNEL_DEPTH + 1, align=ON_BED)
    for angle in CHANNEL_ANGLES:
        channels += Rot(0, 0, angle) * Box(LENGTH, CHANNEL_WIDTH, CHANNEL_DEPTH + 1, align=(Align.MIN, Align.CENTER, Align.MIN))
    part -= Pos(0, 0, FLOOR_T) * inside
    return part - Pos(0, 0, CHANNEL_Z) * (channels & inside)
