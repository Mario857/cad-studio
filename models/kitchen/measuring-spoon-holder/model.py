"""measuring-spoon-holder: countertop stand for a set of 5 measuring spoons, handles down, bowls up, one behind the other.

Spec: Five slots in a block that rises to the back: the handles drop in, the bowls stand free above it, small in front, large behind,
bowls facing the front. The distance between two slots follows the depth of the bowl behind, so no bowl touches the next
handle. A wide foot keeps the stand upright. (The earlier version was a solid block without usable slots.)
Dimensions:
  Handles <= 15 mm wide, <= 4 mm thick, >= 60 mm long  UNVERIFIED (typical sets: measure the widest handle, ring end included)
  Bowl depths 7 / 9 / 11 / 14 / 20 mm, widths 16 / 20 / 25 / 31 / 45 mm for 1/8, 1/4, 1/2, 1 tsp, 1 Tbsp
    UNVERIFIED (about a half sphere of that volume; flatter bowls have more room)
  Slot 17 x 6 mm, 25 to 41 mm deep  DESIGN
  Foot 46 mm wide  DESIGN
Assumptions: five spoons of 10 to 35 g, taken off their ring, put in dry.
Loads: about 95 g of spoons with their weight in the bowls, 55 mm above the block; nothing presses on it.
Risks: a handle wider than 17 mm does not go in (change HANDLE_W); short handles sink until the bowl rests on the block.
Accept: all five spoons drop in and come out without touching each other; the stand stays upright when the big one is pulled out.
Print: as it stands, no supports.
"""

from build123d import *

from cadlib import *

# The spoons, front to back: name, bowl width, bowl depth, grams
SPOONS = [("1/8 tsp", 16.0, 7.0, 10), ("1/4 tsp", 20.0, 9.0, 12), ("1/2 tsp", 25.0, 11.0, 16), ("1 tsp", 31.0, 14.0, 22), ("1 Tbsp", 45.0, 20.0, 35)]
HANDLE_W, HANDLE_T = 15.0, 4.0
HANDLE_PLAY = 2.0        # slot is this much wider and thicker than the handle
BOWL_GAP = 4.0           # between a bowl and the handle in front of it
BOWL_LIFT = 3.0          # bowl above the block, at least

# Block
WALL = 4.0
FLOOR_T = 4.0
FRONT_H = 28.0
BACK_H = 46.0
CORNER_R = 4.0
TOP_CHAMFER = 0.8
FOOT_W = 46.0
FOOT_T = 4.0
FOOT_EDGE = 4.0          # foot in front of and behind the block

SLOT_W, SLOT_T = HANDLE_W + HANDLE_PLAY, HANDLE_T + HANDLE_PLAY
OFFSETS = [sum(depth + BOWL_GAP for _, _, depth, _ in SPOONS[1:i + 1]) for i in range(len(SPOONS))]
BODY_W = SLOT_W + 2 * WALL
BODY_L = OFFSETS[-1] + SLOT_T + 2 * WALL
SLOT_Y = [y - OFFSETS[-1] / 2 for y in OFFSETS]      # front = -Y


def top_z(y: float) -> float:
    return FRONT_H + (BACK_H - FRONT_H) * (y / BODY_L + 0.5)


def _spoon_probes(y: float, name: str, width: float, depth: float) -> list[dict]:
    """The real spoon: the handle down to the slot floor, the bowl (facing the front) above the block."""
    reach = (HANDLE_W - HANDLE_T) / 2
    z = top_z(y) + BOWL_LIFT + width / 2
    return [
        *[dict(kind="free", a=(x, y, top_z(y) + 20), b=(x, y, FLOOR_T + 0.1), d=HANDLE_T, what=f"{name} handle") for x in (-reach, 0, reach)],
        dict(kind="solid", a=(-SLOT_W / 2 - WALL / 2, y, 1), b=(-SLOT_W / 2 - WALL / 2, y, top_z(y) - 3), d=2.0, what=f"{name} side wall"),
        dict(kind="free", a=(0, y + HANDLE_T / 2, z), b=(0, y - depth, z), d=width, what=f"{name} bowl"),
    ]


META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, y - depth / 2, top_z(y) + 55), grams=grams) for y, (_, _, depth, grams) in zip(SLOT_Y, SPOONS)],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        *[p for y, (name, width, depth, _) in zip(SLOT_Y, SPOONS) for p in _spoon_probes(y, name, width, depth)],
        *[dict(kind="solid", a=(-SLOT_W / 2, (a + b) / 2, FLOOR_T + 2), b=(SLOT_W / 2, (a + b) / 2, FLOOR_T + 2), d=3.0, what="wall between slots")
          for a, b in zip(SLOT_Y, SLOT_Y[1:])],
    ],
)


def build() -> Part:
    half = BODY_L / 2
    side = Polygon((-half, 0), (half, 0), (half, BACK_H), (-half, FRONT_H), align=None)
    part = extrude(Plane.YZ * side, BODY_W / 2, both=True)
    part = fillet(part.edges().filter_by(Axis.Z), CORNER_R)
    part = chamfer(part.faces().sort_by(Axis.Z)[-1].edges(), TOP_CHAMFER)
    part += rounded_box(FOOT_W, BODY_L + 2 * FOOT_EDGE, FOOT_T, radius=8, top_radius=1)
    for y in SLOT_Y:
        part -= Pos(0, y, FLOOR_T) * extrude(RectangleRounded(SLOT_W, SLOT_T, 1.0), BACK_H)
    return part
