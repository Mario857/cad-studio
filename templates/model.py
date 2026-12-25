"""{{NAME}}: one-line description.

Spec: what it is for, key dimensions, what it mates with.
Dimensions: tag each one (see CLAUDE.md): MEASURED (user/print), STANDARD (source), DESIGN (free choice), UNVERIFIED (the rest).
  e.g.  rod diameter 19.0  MEASURED;  screw M4  STANDARD;  plate 5.0  DESIGN;  frame lip 4.5  UNVERIFIED
Assumptions: anything guessed (state it so it can be corrected).
Risks: what breaks first in real use, and how the user will find out (e.g. "snap arm may crack at the root").
Accept: 3-5 pass/fail tests on the real part (e.g. "slides onto the 19 mm rod by hand").
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",            # see config/printer.toml [materials]
    quality="standard",        # draft | standard | strong | fine
    standing=False,            # True if it must stand on its own in use (tip-over audit)
    loads=[],                  # extra masses in use: [dict(at=(x, y, z), grams=200)]
    force=[],                  # strength check: [dict(at=(x, y, z), newtons=20, dir=(0, 0, -1),
                               #   root=((x, y, z), (0, 1, 0)))]  root = point inside the loaded section + its normal
    # What it must DO, tested on the geometry. One `hole` per screw along its real axis, `free` for driver access,
    # `solid` across loaded roots: dict(kind="hole", a=(0, -1, 20), b=(0, 9, 20), d=4.0, what="wall screw")
    probes=[],
    print_orientation="auto",  # or (rx, ry, rz) degrees applied to the model before printing
    supports="auto",           # auto | on | off
    brim="auto",               # auto | on | off
    # Multi-part fits (build() returns a list): assembly=True means the parts are in USE positions
    # -> FAIL on overlaps > 0.5 mm3. mates WARN if the min gap leaves the band (indices into the list).
    # assembly=False,
    # mates=[dict(a=0, b=1, clearance=(0.2, 0.6))],
    # ./cad check <name> --sweep perturbs UPPER_CASE float params named *CLEAR*/*GAP*/*TOL* by +-0.1 mm.
)

# Parameters
WIDTH = 40.0
DEPTH = 30.0
HEIGHT = 10.0


def build() -> Part:
    part = rounded_box(WIDTH, DEPTH, HEIGHT, radius=3)
    return part
