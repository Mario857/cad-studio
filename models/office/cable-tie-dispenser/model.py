"""cable-tie-dispenser: wall-mounted 3-compartment organizer for bundled cable ties (zip ties).

Spec: three bins side by side, open at the top, for small (100 mm), medium (200 mm) and large (300 mm) cable ties standing
      upright. The back plate rises above the bins and takes two countersunk wood screws, open from the front.
Dimensions:
  Small bin 20 x 20, medium 25 x 25, large 30 x 30 mm inside, 58 mm deep   DESIGN (loose bundles; 30-50 ties each, not counted)
  Bin walls and floor 2 mm, back plate 4 mm, 84 mm tall                    DESIGN
  Screws 4 mm countersunk wood, head 8 mm        STANDARD (DIN 7505), holes 60 mm apart, 73 mm above the bottom  DESIGN
Assumptions: ties stand with the heads up. The longer ones cover the screw heads: mount first, fill afterwards.
Loads: 300 g of ties, permanent; a hand pressing 20 N on the front edge.
Risks: 300 mm ties lean forward out of the 58 mm deep bin when only a few are left.
Accept: a full bundle drops into each bin and a single tie can be pulled out; both screw heads end flush.
"""

from build123d import *

from cadlib import *

BINS = [(20.0, 20.0), (25.0, 25.0), (30.0, 30.0)]        # inside width, depth: small, medium, large
HEIGHT = 60.0
WALL_THICK = 2.0
BOTTOM_THICK = 2.0
BACK_THICK = 4.0
BACK_HEIGHT = 84.0
CORNER_R = 3.0
BACK_R = 8.0
SCREW_SIZE = "W4"
SCREW_SPACING = 60.0
SCREW_Z = 73.0
BED_CHAMFER = 0.4

TOTAL_WIDTH = sum(w for w, _ in BINS) + WALL_THICK * (len(BINS) + 1)
BIN_X = [-TOTAL_WIDTH / 2 + WALL_THICK + sum(w + WALL_THICK for w, _ in BINS[:i]) + BINS[i][0] / 2 for i in range(len(BINS))]
BIN_NAMES = list(zip(BIN_X, BINS, ("small", "medium", "large")))
MAX_DEPTH = max(d for _, d in BINS)
SCREWS = [(SCREW_SIZE, (s * SCREW_SPACING / 2, -BACK_THICK, SCREW_Z), "+Y", BACK_THICK) for s in (-1, 1)]   # wall at y = 0, room at -Y
PLATE_ROOT = ((0, -BACK_THICK / 2, HEIGHT + 1), (0, 0, 1))

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=(0, -BACK_THICK - MAX_DEPTH / 2, HEIGHT / 2), grams=300, root=PLATE_ROOT)],
    force=[dict(at=(BIN_X[2], -BACK_THICK - MAX_DEPTH, HEIGHT), newtons=20, dir=(0, 0, -1), root=PLATE_ROOT)],
    probes=[
        *[p for s, name in zip(SCREWS, ("left screw", "right screw")) for p in screw_probes(*s, what=name)],
        *[dict(kind="free", a=(x, -BACK_THICK - d / 2, HEIGHT + 1), b=(x, -BACK_THICK - d / 2, BOTTOM_THICK + 0.1), d=min(w, d) - 0.5,
               what=f"{name} bin") for x, (w, d), name in BIN_NAMES],
        *[dict(kind="solid", a=(x, -BACK_THICK - d / 2, BOTTOM_THICK - 0.1), b=(x, -BACK_THICK - d / 2, 0.1), d=min(w, d) - 0.5,
               what=f"{name} bin floor") for x, (w, d), name in BIN_NAMES],
        *[dict(kind="solid", a=(x, -BACK_THICK - d - WALL_THICK / 2, HEIGHT - 1), b=(x, -BACK_THICK - d - WALL_THICK / 2, 1), d=WALL_THICK - 0.4,
               what=f"{name} bin front") for x, (w, d), name in BIN_NAMES],
    ],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
)


def build() -> Part:
    part = Box(TOTAL_WIDTH, BACK_THICK, BACK_HEIGHT, align=(Align.CENTER, Align.MAX, Align.MIN))
    part = fillet(part.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1], BACK_R)
    for x, (w, d) in zip(BIN_X, BINS):
        shell = Box(w + 2 * WALL_THICK, BACK_THICK + d + WALL_THICK, HEIGHT, align=(Align.CENTER, Align.MAX, Align.MIN))
        part += Pos(x, 0, 0) * fillet(shell.edges().filter_by(Axis.Z).group_by(Axis.Y)[0], CORNER_R)
    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    for x, (w, d) in zip(BIN_X, BINS):
        part -= Pos(x, -BACK_THICK, BOTTOM_THICK) * Box(w, d, HEIGHT, align=(Align.CENTER, Align.MAX, Align.MIN))
    for screw in SCREWS:
        part -= wall_screw(*screw)
    return part
