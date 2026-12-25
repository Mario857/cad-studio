"""kitchen-funnel: pouring funnel with air ribs and a tapered spout for bottle necks.

Spec: Top opening 110 mm, 50 mm cone, 30 mm spout that tapers from 20 to 13.5 mm outside, so it enters narrow and wide
necks and rests where it gets tight. Four ribs along the spout stand 1.2 mm proud radially and run into the cone: air
leaves the bottle between them, no glugging. Flat tab at the rim with a 10 mm hole for hanging and holding.
Prints upside down (rim and tab on the bed) in one piece without supports.

Dimensions:
  Bottle neck bore 18.5 mm  STANDARD (EN 12726, cork finish: wine; many oil and spirit bottles)
  Spout 13.5 to 20 mm outside, 1.8 mm wall, ribs 1.2 x 2 mm  DESIGN (the old straight 20 mm spout could not enter a wine bottle)
  Cone 110 mm, wall 2.4 mm measured flat (about 1.8 mm across the slope), tab 24 x 20 x 4 mm, hole 10 mm  DESIGN
Assumptions: Any neck wider than 16.5 mm inside works: the taper takes up the difference, no size has to match. Thin cold or warm liquids; for jam or rice the 10 mm outlet is too small.
Loads: 300 g of liquid for seconds, funnel held by the tab in the worst case; otherwise it sits in the neck.
Risks: Spout snaps off along a layer if the full funnel is tipped sideways in the neck (crack at the cone). PETG softens near
  70-75 degC: no boiling oil or water. Food contact: brief pouring only, wash by hand right away, layer lines hold residue.
Accept: stands 10 mm or more deep in an empty wine bottle; half a litre of water runs through without glugging; hangs
  on a 5 mm hook.
"""

from build123d import *

from cadlib import *

# Parameters
TOP_D = 110.0
CONE_H = 50.0
CONE_WALL = 2.4  # horizontal
SPOUT_H = 30.0
SPOUT_OD = 20.0  # where it meets the cone
SPOUT_TIP_OD = 13.5
SPOUT_WALL = 1.8
RIB_PROUD = 1.2
RIB_W = 2.0
RIB_COUNT = 4
RIB_START = 3.0
TAB_W = 24.0
TAB_L = 20.0
TAB_T = 4.0
TAB_HOLE_D = 10.0

HEIGHT = SPOUT_H + CONE_H
TAB_HOLE_X = TOP_D / 2 + TAB_L - TAB_W / 2


def spout_r(z: float) -> float:
    return (SPOUT_TIP_OD + (SPOUT_OD - SPOUT_TIP_OD) * z / SPOUT_H) / 2


META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    force=[dict(at=(0, 0, HEIGHT - 15), newtons=3, dir=(0, 0, -1), root=((TOP_D / 2 + 1, 0, HEIGHT - TAB_T / 2), (1, 0, 0)))],
    print_orientation=(180, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        dict(kind="hole", a=(TAB_HOLE_X, 0, HEIGHT + 1), b=(TAB_HOLE_X, 0, HEIGHT - TAB_T - 1), d=TAB_HOLE_D - 0.3, what="hanging hole"),
        dict(kind="solid", a=(TOP_D / 2 - 1.8, 0, HEIGHT - 2), b=(TAB_HOLE_X - TAB_HOLE_D / 2 - 0.3, 0, HEIGHT - 2), d=2.0, what="tab joined to rim"),
        dict(kind="free", a=(0, 0, -1), b=(0, 0, HEIGHT + 1), d=SPOUT_TIP_OD - 2 * SPOUT_WALL - 0.3, what="bore"),
        dict(kind="free", a=(0, 0, SPOUT_H + 0.2), b=(0, 0, HEIGHT + 1), d=SPOUT_OD - 2 * SPOUT_WALL - 0.2, what="cone empty inside"),
        *[dict(kind="solid", a=(x * (spout_r(15) + RIB_PROUD - 0.55), y * (spout_r(15) + RIB_PROUD - 0.55), 14.5),
               b=(x * (spout_r(15) + RIB_PROUD - 0.55), y * (spout_r(15) + RIB_PROUD - 0.55), 15.5), d=0.8, what=f"rib {n}")
          for x, y, n in ((1, 0, "+X"), (0, 1, "+Y"), (-1, 0, "-X"), (0, -1, "-Y"))],
    ],
)


def build() -> Part:
    tip, top, rim = SPOUT_TIP_OD / 2, SPOUT_OD / 2, TOP_D / 2
    wall = Polygon(
        (tip - SPOUT_WALL, 0), (tip, 0), (top, SPOUT_H), (rim, HEIGHT), (rim - CONE_WALL, HEIGHT), (top - SPOUT_WALL, SPOUT_H),
        align=None)
    funnel = revolve(Plane.XZ * wall, Axis.Z, 360)

    # Ribs: radial, from the outside of the spout up into the cone wall (not through it)
    rib_shape = Polygon(
        (spout_r(RIB_START) - 0.5, RIB_START), (spout_r(RIB_START + 2 * RIB_PROUD) + RIB_PROUD, RIB_START + 2 * RIB_PROUD),
        (top + RIB_PROUD, SPOUT_H), (top + RIB_PROUD, SPOUT_H + 2), (top + 0.5, SPOUT_H + 2), (top - 0.5, SPOUT_H), align=None)
    rib_solid = extrude(Plane.XZ * rib_shape, RIB_W / 2, both=True)
    for i in range(RIB_COUNT):
        funnel += Rot(0, 0, 360 * i / RIB_COUNT) * rib_solid

    # Tab: flat in the rim plane, flush with the bed when printed
    tab = Pos((rim + TAB_L - TAB_W / 2) / 2, 0) * Rectangle(rim + TAB_L - TAB_W / 2, TAB_W) + Pos(TAB_HOLE_X, 0) * Circle(TAB_W / 2)
    tab = extrude(Plane.XY.offset(HEIGHT - TAB_T) * tab, TAB_T)
    tab -= Pos(0, 0, SPOUT_H) * Cone(top - 0.6, rim - 0.6, CONE_H, align=ON_BED)
    funnel += tab
    return funnel - Pos(TAB_HOLE_X, 0, HEIGHT + 1) * Cylinder(TAB_HOLE_D / 2, TAB_T + 2, align=(Align.CENTER, Align.CENTER, Align.MAX))
