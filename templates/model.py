"""{{NAME}}: one-line description.

Spec: what it is for, what it mates with, where it is used (heat, UV, wet, food).
Dimensions (one per line, each with a tag from CLAUDE.md):
  plate 5.0  DESIGN
Assumptions: anything guessed (state it so it can be corrected).
Loads: what it carries, where, permanent or not; or "none". Declare the same in META.
Risks: what breaks first in real use, and how the user will find out (e.g. "snap arm may crack at the root").
Accept: 3-5 pass/fail tests on the real part (e.g. "slides onto the 19 mm rod by hand").
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Parameters come first: META builds its points from them.
WIDTH = 40.0
DEPTH = 30.0
HEIGHT = 10.0

META = dict(
    material="PLA",            # family only: PLA PLA-MATTE PLA-TOUGH PETG ABS ASA TPU PC
    quality="standard",        # draft | standard | strong | fine
    standing=False,            # True if it must stand on its own in use (tip-over audit)
    loads=[],                  # weights it carries: [dict(at=(x, y, z), grams=200, root=...)]
    force=[],                  # [dict(at=(x, y, z), newtons=20, dir=(0, 0, -1), root=((x, y, z), (0, 1, 0)))]
                               #   root = point inside the loaded section + its normal
    # What it must DO, tested on the geometry. Screws: one tuple S = (size, at, into, thickness) above META feeds both
    # wall_screw (the cut, in build) and *screw_probes(*S, what="top screw") (here). The rest by hand:
    #   dict(kind="hole", a=(0, -1, 20), b=(0, 9, 20), d=4.0, what="hinge pin")   also: blind | free | solid
    probes=[],
    print_orientation="auto",  # or (rx, ry, rz) degrees applied to the model before printing
    supports="auto",           # auto | plate (from the bed only) | on | off
    brim="auto",               # auto | on | off
    # build() returns a list: assembly=True means the parts are in USE positions, mates check their gaps.
    # assembly=False,
    # mates=[dict(a=0, b=1, clearance=(0.2, 0.6))],
)


def build() -> Part:
    part = rounded_box(WIDTH, DEPTH, HEIGHT, radius=3)
    return part
