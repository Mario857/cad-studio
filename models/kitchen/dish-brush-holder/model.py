"""dish-brush-holder: countertop caddy for a dish brush with drainage, free-standing.

Spec: cylindrical holder for typical dish brush (handle 20-30 mm dia), with drainage holes,
      weighted base for stability. Holds brush upright next to sink.
Dimensions:
  inner diameter 35 mm  UNVERIFIED (typical dish brush handle + margin)
  holder height 100 mm  UNVERIFIED (typical brush length 180-220 mm, holder half-length)
  wall thickness 2.5 mm  MEASURED (structural)
  drainage hole 8 mm  MEASURED (adequate drainage, not too weak)
Assumptions: dish brush handle diameter 20-30 mm, brush can rest in holder without falling through.
Risks: if brush handle is too thin (< 15 mm), it may fall through; user will notice immediately.
       If holder is too tall and narrow, may tip over; base is 90 mm dia for stability.
Environment: kitchen sink area, mild moisture; PLA adequate (no high heat/steam).
"""

from math import cos, sin, radians
from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="standard",
    standing=True,  # must stand upright in use
    loads=[dict(at=(0, 0, 80), grams=50)],  # typical dish brush weight ~50g at top
    force=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters
INNER_DIA = 35.0        # inner opening for brush handle  UNVERIFIED
WALL = 2.5              # wall thickness  MEASURED
HOLDER_HEIGHT = 100.0   # height of holder  UNVERIFIED
BASE_DIA = 90.0         # base diameter for stability  MEASURED
BASE_HEIGHT = 8.0       # base height  MEASURED
DRAIN_HOLE_DIA = 8.0    # drainage holes  MEASURED
DRAIN_PATTERN_RADIUS = 12.0  # radial distance of drain holes from center


def build() -> Part:
    outer_dia = INNER_DIA + 2 * WALL
    
    # Main cylindrical holder
    holder = Cylinder(
        radius=outer_dia / 2,
        height=HOLDER_HEIGHT,
        align=ON_BED
    )
    
    # Hollow out the inside
    cavity = Cylinder(
        radius=INNER_DIA / 2,
        height=HOLDER_HEIGHT,
        align=ON_BED
    )
    holder = holder - Pos(0, 0, BASE_HEIGHT) * cavity
    
    # Wide base for stability
    base = Cylinder(
        radius=BASE_DIA / 2,
        height=BASE_HEIGHT,
        align=ON_BED
    )
    
    # Merge holder and base with a smooth taper
    taper_height = 15.0
    taper = Cone(
        bottom_radius=BASE_DIA / 2,
        top_radius=outer_dia / 2,
        height=taper_height,
        align=ON_BED
    )
    
    part = base + Pos(0, 0, BASE_HEIGHT) * taper + Pos(0, 0, BASE_HEIGHT + taper_height) * Cylinder(
        radius=outer_dia / 2,
        height=HOLDER_HEIGHT - taper_height,
        align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    
    # Hollow out the inside completely
    inner_cavity = Cylinder(
        radius=INNER_DIA / 2,
        height=HOLDER_HEIGHT + 10,
        align=ON_BED
    )
    part = part - Pos(0, 0, BASE_HEIGHT) * inner_cavity
    
    # Drainage holes in the base (circular pattern)
    drain_holes = []
    for i in range(5):
        angle = i * 72  # 360 / 5
        x = DRAIN_PATTERN_RADIUS * cos(radians(angle))
        y = DRAIN_PATTERN_RADIUS * sin(radians(angle))
        drain_holes.append(
            Pos(x, y, 0) * Cylinder(
                radius=DRAIN_HOLE_DIA / 2,
                height=BASE_HEIGHT + 1,
                align=ON_BED
            )
        )
    
    # Center drainage hole
    drain_holes.append(
        Cylinder(
            radius=DRAIN_HOLE_DIA / 2,
            height=BASE_HEIGHT + 1,
            align=ON_BED
        )
    )
    
    for hole in drain_holes:
        part = part - hole
    
    # Bottom chamfer to prevent elephant foot
    part = part - Pos(0, 0, 0.4) * Cylinder(
        radius=BASE_DIA / 2 + 0.5,
        height=0.4,
        align=(Align.CENTER, Align.CENTER, Align.MAX)
    )
    
    return part
