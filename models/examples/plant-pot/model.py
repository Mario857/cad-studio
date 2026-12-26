"""plant-pot: faceted herb pot with drainage holes and a matching drip saucer.

Spec: 20-sided tapered pot (110 mm across the top, 100 mm tall) with a conical cavity and 6 drainage holes, plus a saucer with
4 small feet that keep the pot 3 mm above the collected water. `detail.py` adds textured versions of the outer walls.

Dimensions
- pot 110/90 mm across, 100 mm tall, facets, saucer 15 mm tall: DESIGN
- wall 2.6 mm, floor 3 mm, drainage holes 6 mm: DESIGN (soil stays in with a piece of paper or gravel over the holes)
Assumptions: PETG because wet soil and sun soften PLA; herbs from the shop are repotted, their plastic pot does not go inside.
Risks: first layer lifts at the rim of the 90 mm base (brim helps); water seeps through the layers if the walls are under-extruded.
Accept: the pot stands in the saucer without rocking; water poured in runs out of all 6 holes; the saucer holds 50 ml without a leak.
Loads: none that bends it; about 1 kg of wet soil presses straight down on the saucer feet.
"""

from math import atan2, cos, degrees, pi, sin, tan

from build123d import *

from cadlib import *

DRAINS = [(0, 0)] + [(20 * cos(2 * pi * i / 5), 20 * sin(2 * pi * i / 5)) for i in range(5)]  # centre + ring of 5
POT_X, SAUCER_X = -63.5, 63.5   # places on the plate, 12 mm apart

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
    probes=[dict(kind="hole", part=0, a=(POT_X + x, y, -1), b=(POT_X + x, y, 4), d=5.8, what="drainage hole") for x, y in DRAINS],
)

# Pot
SIDES = 20                 # facets around the circumference
POT_H = 100.0
POT_R_BOT = 45.0           # outer circumradius at the bed
POT_R_TOP = 55.0           # outer circumradius at the rim
POT_WALL = 2.6             # at facet centres
POT_FLOOR = 3.0
HOLE_D = 6.0
BOT_CHAMFER = 0.6

# Saucer
SAU_H = 15.0
SAU_R_BOT = 52.0
SAU_R_TOP = 60.0
SAU_WALL = 2.4
SAU_FLOOR = 2.4
FOOT_D = 9.0
FOOT_H = 3.0
FOOT_RING_R = 34.0

APO = cos(pi / SIDES)      # apothem / circumradius for the facet polygon


def faceted(r_bot, r_top, h):
    taper = degrees(atan2(r_top - r_bot, h))
    return extrude(Plane.XY * RegularPolygon(r_bot, SIDES), h, taper=-taper)


def cavity(r_out_bot, r_out_top, h, wall, floor):
    """Conical cavity whose wall is `wall` thick at the facet centres."""
    slope = (r_out_top - r_out_bot) / h
    r_bot = r_out_bot * APO - wall + slope * floor
    r_top = r_out_top * APO - wall
    cav = Pos(0, 0, floor) * Cone(r_bot, r_top, h - floor + 0.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    return cav


def pot() -> Part:
    body = faceted(POT_R_BOT, POT_R_TOP, POT_H)
    body = chamfer(body.edges().group_by(Axis.Z)[0], BOT_CHAMFER)
    body = body - cavity(POT_R_BOT, POT_R_TOP, POT_H, POT_WALL, POT_FLOOR)
    for x, y in DRAINS:
        body = body - Pos(x, y, 0) * Cylinder(HOLE_D / 2, POT_FLOOR * 3, align=ON_BED)
    return body


def saucer() -> Part:
    body = faceted(SAU_R_BOT, SAU_R_TOP, SAU_H)
    body = chamfer(body.edges().group_by(Axis.Z)[0], BOT_CHAMFER)
    body = body - cavity(SAU_R_BOT, SAU_R_TOP, SAU_H, SAU_WALL, SAU_FLOOR)
    for i in range(4):
        a = pi / 4 + i * pi / 2
        body = body + Pos(FOOT_RING_R * cos(a), FOOT_RING_R * sin(a), SAU_FLOOR - 0.1) * Cylinder(
            FOOT_D / 2, FOOT_H + 0.1, align=ON_BED
        )
    return body


def assembled():
    """Use pose: the pot stands on the saucer's feet."""
    return [Pos(0, 0, SAU_FLOOR + FOOT_H) * pot(), saucer()]


def assembled_probes():
    under = SAU_FLOOR + 0.2
    return [dict(kind="free", a=(x, y, under), b=(x, y, 50), d=5, what="water runs from the soil to the saucer") for x, y in DRAINS]


def build():
    return [Pos(POT_X, 0, 0) * pot(), Pos(SAUCER_X, 0, 0) * saucer()]
