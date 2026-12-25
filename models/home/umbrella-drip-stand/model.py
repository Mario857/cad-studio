"""umbrella-drip-stand: drip tray for the tips of wet umbrellas that lean in a corner or against a wall.

Spec: Round watertight tray, 150 mm across, 35 mm high, with 6 compartments around a centre ring. An umbrella stands with
its tip in a compartment and leans against the wall; the ribs stop the tip from sliding away. It does NOT hold an umbrella
upright by itself: a tray this small would tip over. Openings at the floor join all compartments into one basin.
Dimensions:
  - Tray 150 x 35 mm, wall and floor 2.5 mm, ribs and ring 20 mm high  DESIGN
  - Compartment: at least 28 mm free for a tip (tips are far thinner)  DESIGN
  - Water: about 0.5 l to the rim; the ribs (20 mm) show when it is time to empty  DESIGN
Assumptions: hard floor, umbrella nearly upright (long umbrella: tip about 100 mm from the wall).
Loads: up to 3 wet umbrellas press on the floor of the tray (about 0.5 kg each), which lies flat on the ground.
Risks: an umbrella that leans too far pushes the light tray away: move the tray closer to the wall. A pinhole between floor
lines leaks: fill it with water on a paper towel for an hour before first use.
Accept: paper towel stays dry; water poured into one compartment spreads to all; a leaning umbrella stays put.
"""

import math

from build123d import *

from cadlib import *

BASIN_D = 150.0
BASIN_H = 35.0
WALL_T = 2.5
FLOOR_T = 2.5
CELLS = 6
RING_D = 50.0            # centre ring, outside
RIB_T = 2.5
RIB_H = 20.0             # ring and ribs, above the ground
DRAIN_W = 12.0           # triangular openings at the floor, 45 degrees: no support
TIP_D = 28.0             # free space for an umbrella tip

CELL_R = (RING_D / 2 + BASIN_D / 2 - WALL_T) / 2      # middle of a compartment
RING_R = (RING_D - RIB_T) / 2


def polar(r: float, deg: float, z: float) -> tuple:
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)), z)


RIB_ANGLES = [i * 360 / CELLS for i in range(CELLS)]
CELL_ANGLES = [a + 180 / CELLS for a in RIB_ANGLES]
DRAIN_Z = FLOOR_T + 2.3

META = dict(
    material="PETG",
    quality="standard",
    standing=True,
    loads=[],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        *[dict(kind="solid", a=polar(CELL_R, a, 0.5), b=polar(CELL_R, a, FLOOR_T - 0.1), d=TIP_D, what=f"closed floor {i + 1}")
          for i, a in enumerate(CELL_ANGLES)],
        dict(kind="solid", a=(0, 0, 0.5), b=(0, 0, FLOOR_T - 0.1), d=RING_D, what="closed floor in the ring"),
        *[dict(kind="free", a=polar(CELL_R, a, BASIN_H + 20), b=polar(CELL_R, a, FLOOR_T + 0.1), d=TIP_D, what=f"tip space {i + 1}")
          for i, a in enumerate(CELL_ANGLES)],
        *[dict(kind="free", a=polar(CELL_R, a - 8, DRAIN_Z), b=polar(CELL_R, a + 8, DRAIN_Z), d=4.0, what=f"water passes rib {i + 1}")
          for i, a in enumerate(RIB_ANGLES)],
        *[dict(kind="free", a=polar(RING_R - 5, a, DRAIN_Z), b=polar(RING_R + 5, a, DRAIN_Z), d=4.0, what=f"water leaves the ring {i + 1}")
          for i, a in enumerate(CELL_ANGLES[::2])],
        *[dict(kind="solid", a=polar(BASIN_D / 2 - WALL_T - 1, a, RIB_H - 3), b=polar(BASIN_D / 2 - 0.5, a, RIB_H - 3), d=2.0,
               what=f"rib {i + 1} joined to the wall") for i, a in enumerate(RIB_ANGLES)],
    ],
)


def build() -> Part:
    disc = Cylinder(BASIN_D / 2, BASIN_H, align=ON_BED)
    disc = chamfer(disc.edges().group_by(Axis.Z)[0], 0.4)
    inside = Pos(0, 0, FLOOR_T) * Cylinder(BASIN_D / 2 - WALL_T, BASIN_H, align=ON_BED)
    tray = disc - inside

    rib_len = BASIN_D / 2 - WALL_T / 2 - RING_R
    ribs = Cylinder(RING_D / 2, RIB_H, align=ON_BED) - Cylinder(RING_D / 2 - RIB_T, RIB_H, align=ON_BED)
    for a in RIB_ANGLES:
        ribs += Rot(0, 0, a) * Pos(RING_R + rib_len / 2, 0, 0) * Box(rib_len, RIB_T, RIB_H, align=ON_BED)
    gable = Polygon((-DRAIN_W / 2, 0), (DRAIN_W / 2, 0), (0, DRAIN_W / 2), align=None)
    for a in RIB_ANGLES:
        ribs -= Rot(0, 0, a) * Pos(CELL_R, 0, FLOOR_T) * extrude(Plane.XZ * gable, 2 * RIB_T, both=True)
    for a in CELL_ANGLES[::2]:
        ribs -= Rot(0, 0, a) * Pos(RING_R, 0, FLOOR_T) * extrude(Plane.YZ * gable, 2 * RIB_T, both=True)
    return tray + ribs
