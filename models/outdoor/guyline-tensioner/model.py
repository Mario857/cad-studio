"""guyline-tensioner: line-lok style cam/wedge tensioner for 2-3 mm guyline, set of 8.

Spec: flat plate. Tent end: ATTACH slot for the tent's sewn loop / a cord loop (fixed).
Cord path: guyline from the stake runs under the plate, up through the WINDOW, over the
rounded CROSSBAR, and down into the WEDGE slot entered from the side edge. Under load the
loaded strand pins the tail into the tapering wedge (mouth CORD_D+0.6 -> CAM_GAP), so it
locks; lifting the TAB end (free end) tilts the plate and the cord slides to re-tension.
Tent end at x=0, stake/tab end at x=+46. Overall ~46 x 20 x 3.5 mm. Printed flat (in-use orientation) so line pull runs along layers.

Sizes:
- Plate 46 x 20 x 3.5 mm, crossbar 4 mm: DESIGN
- Cord 2-3 mm, wedge 3.6 mm at the mouth to 0.9 mm at its end: UNVERIFIED (nobody measured the cord)
Assumptions:
- Best with 3 mm cord: it jams half way down the wedge. 2 mm cord jams in the last third, where a smooth or hard (Dyneema)
  sheath may still creep: test it before you trust it. Below 2 mm: not suitable.
- Tent loop/webbing <= 9 mm wide x 3 mm thick fits ATTACH slot; a cord loop also works.
- Loaded sections (rails around window/slot, around attach slot) >= 2.5 mm wide x 3.5 mm thick.
- Cord-contact edges filleted (EDGE_R) to protect the line; bottom 0.4 mm chamfer.
- Tab has a lightening/finger hole; non-load material removed there.
- Min loaded section: crossbar 4 mm, rail under wedge ~8 mm, around attach slot ~3 mm (x 3.5 thick).
- Wedge cam edges left unfilleted (cut after fillet/chamfer) for grip.
- ABS is what the user has; it yellows and gets brittle after seasons of sun: ASA is better if available.
Risks: the cord creeps through the wedge, thin and smooth cord first (line goes slack: tie a stopper knot behind the plate or
use thicker cord), or cannot be freed (raise CAM_GAP);
the crossbar cracks first when overloaded.
Accept: print ONE, thread it with YOUR cord, mark the cord at the wedge and hang 5 kg on the line for 10 minutes, dry and wet:
the mark moves < 2 mm and lifting the tab frees it. Print the other seven only after that.
Loads: about 100 N line pull in a gust (assumed), on the crossbar, not permanent.
"""

from math import radians, tan

from build123d import *

from cadlib import *

# Parameters
CORD_D = 3.0          # max cord diameter
THIN_CORD_D = 2.0     # thinnest cord
CAM_GAP = 0.9         # narrow end of wedge slot: 2 mm cord squeezed to less than half; prints open down to about 0.6
WEDGE_MOUTH = CORD_D + 0.6
LENGTH = 46.0
WIDTH = 20.0
THICK = 3.5
CORNER_R = 4.0
EDGE_R = 0.8          # top-edge fillet (cord friendly)

ATTACH_X = 6.5        # centre of tent-end slot from tent end
ATTACH_L = 10.0       # slot length across plate (Y)
ATTACH_W = 3.6        # slot width (X)

WINDOW_X0 = 13.0      # cord window (through)
WINDOW_LEN = CORD_D + 3.0
WINDOW_W = 6.5         # was 10: narrower = stiffer rails, the 3 mm cord has room
BAR = 4.0             # crossbar width (X) cord wraps around

PULL_N = 100.0        # line pull in a gust

WEDGE_ANGLE = -15.0   # slot leans toward stake/tab end (deg from Y axis) so pull drags cord into taper
WEDGE_DEPTH = 11.0    # from +Y edge inward
TAB_HOLE_D = 6.0      # finger/lightening hole in tab
TAB_HOLE_X = LENGTH - 7.0

# wedge centre line: from the +Y edge (mouth) inward to CAM_GAP, leaning toward the stake end
WEDGE_X = WINDOW_X0 + WINDOW_LEN + BAR + WEDGE_MOUTH / 2
WEDGE_Y0, WEDGE_Y1 = WIDTH / 2 + 1.0, WIDTH / 2 - WEDGE_DEPTH
WEDGE_X1 = WEDGE_X - (WEDGE_Y0 - WEDGE_Y1) * tan(radians(WEDGE_ANGLE))
BAR_X = WINDOW_X0 + WINDOW_LEN + BAR / 2
WINDOW_X = WINDOW_X0 + WINDOW_LEN / 2


def _wedge_at(y: float) -> tuple[float, float]:
    """(middle, width) of the wedge slot at this y."""
    t = (y - WEDGE_Y1) / (WEDGE_Y0 - WEDGE_Y1)
    return WEDGE_X1 + t * (WEDGE_X - WEDGE_X1), CAM_GAP + t * (WEDGE_MOUTH - CAM_GAP)


# a cord may go in until the wedge is 60 % of its diameter: there both jaws must stand, with slot left behind it
GRIP_Y = [(d, WEDGE_Y1 + (0.6 * d - CAM_GAP) / (WEDGE_MOUTH - CAM_GAP) * (WEDGE_Y0 - WEDGE_Y1)) for d in (THIN_CORD_D, CORD_D)]


def _through(x, y, d, what, kind="hole") -> dict:
    out = -1.0 if kind == "solid" else 1.0
    return dict(kind=kind, a=(x, y, -out), b=(x, y, THICK + out), d=d, what=what)


META = dict(
    material="ABS",
    quality="standard",
    standing=False,
    loads=[],
    # the line pulls the crossbar toward the stake; each rail beside the window holds its half of the bar
    force=[dict(at=(BAR_X, s * WINDOW_W / 4, THICK / 2), newtons=PULL_N / 2, dir=(1, 0, 0),
                root=((WINDOW_X, s * (WINDOW_W + WIDTH) / 4, THICK / 2), (1, 0, 0))) for s in (1, -1)],
    print_orientation=(0, 0, 0),  # flat: guyline pull along X runs along layers
    supports="off",
    brim="auto",
    copies=8,
    probes=[
        _through(WINDOW_X, 0, WINDOW_LEN - 0.3, "cord window"),
        _through(ATTACH_X, 0, ATTACH_W - 0.6, "tent loop slot", "slot"),
        _through(WEDGE_X1, WEDGE_Y1, 0.9 * CAM_GAP, "wedge, narrow end", "free"),
        dict(kind="free", a=(WEDGE_X, WEDGE_Y0, THICK / 2), b=(WEDGE_X1, WEDGE_Y1, THICK / 2), d=0.9 * CAM_GAP,
             what="wedge, way in from the edge"),
        *[_through(_wedge_at(y)[0], y, 0.55 * d, f"{d:g} mm cord reaches its grip", "free") for d, y in GRIP_Y],
        *[_through(_wedge_at(y - 1.0)[0] + s * (0.3 * d + 0.4), y - 1.0, 0.7, f"jaw for {d:g} mm cord", "solid")
          for d, y in GRIP_Y for s in (1, -1)],
        dict(kind="solid", a=(BAR_X, -WINDOW_W / 2, THICK / 2), b=(BAR_X, WINDOW_W / 2, THICK / 2), d=1.8,
             what="crossbar"),
        _through(TAB_HOLE_X, 0, TAB_HOLE_D - 0.5, "tab hole"),
    ],
)


def build() -> Part:
    plate = extrude(RectangleRounded(LENGTH, WIDTH, CORNER_R), THICK)
    plate = Pos(LENGTH / 2, 0, 0) * plate

    attach = Pos(ATTACH_X, 0, 0) * Rot(0, 0, 90) * extrude(SlotOverall(ATTACH_L, ATTACH_W), THICK)
    window = Pos(WINDOW_X0 + WINDOW_LEN / 2, 0, 0) * extrude(
        RectangleRounded(WINDOW_LEN, WINDOW_W, 1.2), THICK)

    # counter-clockwise, else extrude goes down and the slot misses the plate
    wedge = extrude(Polygon(
        (WEDGE_X1 - CAM_GAP / 2, WEDGE_Y1), (WEDGE_X1 + CAM_GAP / 2, WEDGE_Y1),
        (WEDGE_X + WEDGE_MOUTH / 2, WEDGE_Y0), (WEDGE_X - WEDGE_MOUTH / 2, WEDGE_Y0), align=None), THICK)
    wedge_end = Pos(WEDGE_X1, WEDGE_Y1, 0) * Cylinder(CAM_GAP / 2, THICK, align=ON_BED)

    tab_hole = Pos(TAB_HOLE_X, 0, 0) * Cylinder(TAB_HOLE_D / 2, THICK, align=ON_BED)

    part = plate - attach - window - tab_hole
    part = fillet(part.edges().group_by(Axis.Z)[-1], EDGE_R)
    part = chamfer(part.edges().group_by(Axis.Z)[0], 0.4)
    # wedge cut last: its narrow cam edges stay sharp-ish for grip (no chamfer/fillet)
    return part - wedge - wedge_end
