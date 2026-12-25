"""{{NAME}}: graded-size fit gauge for one feature (scaffold from `./cad coupon`).

Feature under test: {{FEATURE}}
Prints COUNT test blocks, size = NOMINAL + (i - (COUNT-1)/2) * STEP, numbered 1..COUNT. Print once, find the
number that fits, then put that size into the real model.
Sizes are the modelled diameters (no extra compensation added): that is what the gauge measures.
TODO (agent): replace test_cutter() with the real mating feature (slot, nut trap, snap, ...), let the range cover the
whole doubt about the size, keep the gauge small (<= 10 g, <= 15 min) and list the number -> size table here.
Dimensions: block 16 x 16 x 6, strip 1.2  DESIGN; the size under test is what this print measures.
Assumptions: the mate is at hand and at room temperature.
Loads: none, hand pressure only.
Risks: a number is misread, or the mate is dirty: try the neighbours of the best size too.
Accept: one block fits as wanted, the next smaller is too tight and the next larger too loose. No such pair: the range is wrong.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",   # use the family and quality of the real part: the fit depends on both
    quality="standard",
    standing=False,
    loads=[],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="off",
)

NOMINAL = 6.0     # centre size of the sweep (mm)
STEP = 0.1        # size increment between blocks (mm)
COUNT = 6         # number of test blocks
BLOCK_W = 16.0
BLOCK_H = 6.0
DEPTH = 4.5       # test cut depth from the top face
PITCH = 18.0
STRIP_T = 1.2
STRIP_W = 22.0
NUM_SIZE = 7.0
NUM_H = 0.6


def sizes():
    return [round(NOMINAL + (i - (COUNT - 1) / 2) * STEP, 3) for i in range(COUNT)]


def test_cutter(size):
    """Cutter for one block, pointing down from z=0. TODO: replace with the real feature."""
    return Pos(0, 0, -DEPTH) * Cylinder(size / 2, DEPTH, align=ON_BED)


def block(size):
    b = Box(BLOCK_W, BLOCK_W, BLOCK_H, align=ON_BED)
    b = chamfer(b.edges().group_by(Axis.Z)[0], 0.4)
    return b - Pos(0, 0, BLOCK_H) * test_cutter(size)


def build() -> Part:
    part = Pos((COUNT - 1) * PITCH / 2, -3.0, 0) * Box(COUNT * PITCH, STRIP_W, STRIP_T, align=ON_BED)
    for i, size in enumerate(sizes()):
        x = i * PITCH
        part += Pos(x, 0, 0) * block(size)
        t = label(str(i + 1), size=NUM_SIZE, depth=NUM_H)
        bb = t.bounding_box()
        part += Pos(x - (bb.min.X + bb.max.X) / 2, -BLOCK_W / 2 - 3.0 - (bb.min.Y + bb.max.Y) / 2, STRIP_T) * t
    return part


# Once the cutter is final, prove every block (use kind="hole" if the feature goes through):
# META["probes"] = [dict(kind="blind", a=(i * PITCH, 0, BLOCK_H + 1), b=(i * PITCH, 0, BLOCK_H - DEPTH + 0.1), d=size - 0.2,
#                        what=f"block {i + 1}") for i, size in enumerate(sizes())]
