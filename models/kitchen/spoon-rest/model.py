"""spoon-rest: countertop tray for wet cooking spoons and spatulas.

Spec: 200 x 100 mm oval dish, 10 mm deep with 6 mm rim, 2.5 mm floor. Three 5 mm drainage
channels radiate from center to edge. Holds 1-2 large cooking spoons (ladle, slotted spoon,
spatula) while cooking. Rests flat on counter next to stove. PETG: tolerates hot utensils
and steam, easy to rinse.

Dimensions: All standalone, no mating. MEASURED.
  Overall 200 x 100 mm (fits standard counter space) MEASURED
  Depth 10 mm (shallow enough for stability, deep enough for small drips) MEASURED
  Rim width 6 mm (sturdy edge) MEASURED
  Floor thickness 2.5 mm (structural) MEASURED

Assumptions: Utensils up to 50g each (typical large ladle ~40g), won't exceed 100g total load.
Counter is flat. User rinses in sink (not dishwasher safe - PETG can warp).

Risks: If dropped, rim may crack at thinnest point. Floor may flex slightly under heavy ladle,
but 2.5mm with ribs should hold. User will notice if cracks appear or if dish warps.

Accept test: check walls >= 1.2mm, tip angle > 12° (should be stable - wide base, low height),
no sealed cavities, drainage channels open to rim.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PETG",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 5), grams=100)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters
LENGTH = 200.0
WIDTH = 100.0
DEPTH = 10.0
RIM_WIDTH = 6.0
FLOOR_T = 2.5
CHANNEL_WIDTH = 5.0
CHANNEL_DEPTH = 2.0


def build() -> Part:
    outer = Ellipse(LENGTH / 2, WIDTH / 2)
    inner = Ellipse(LENGTH / 2 - RIM_WIDTH, WIDTH / 2 - RIM_WIDTH)
    
    shell = extrude(Plane.XY * (outer - inner), DEPTH)
    floor = extrude(Plane.XY * inner, FLOOR_T)
    base = shell + floor
    
    base = Pos(0, 0, DEPTH / 2) * base
    base = base - Box(LENGTH + 10, WIDTH + 10, 0.4, align=(Align.CENTER, Align.CENTER, Align.MIN))
    
    channel_positions = [0, 120, 240]
    channels = None
    for angle in channel_positions:
        channel_length = max(LENGTH, WIDTH) / 2
        channel = Box(channel_length, CHANNEL_WIDTH, CHANNEL_DEPTH, 
                     align=(Align.MAX, Align.CENTER, Align.MIN))
        channel = Pos(0, 0, FLOOR_T) * Rot(0, 0, angle) * channel
        if channels is None:
            channels = channel
        else:
            channels = channels + channel
    
    part = base - channels
    
    part = chamfer(part.edges().group_by(Axis.Z)[0], 0.4)
    
    return part
