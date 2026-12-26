"""coaster-holder: 4 round drink coasters with a holder, stacked on a centre post.

Spec: Four 95 mm coasters for glasses, mugs and bottles; each has a shallow pool (1.2 mm) with 8 radial ribs that carry the
glass, so condensation stays in the coaster and air gets under the glass. A collar around the centre hole keeps the water
off the table. The holder is a 100 mm foot with a 15 mm post; a finger notch in the coaster edge helps lifting one off.

Dimensions:
  Coaster diameter 95.0 mm, thickness 4.0 mm, 2.8 mm floor under the pool  DESIGN
  Pool: radius 11 to 42.5 mm, about 5 ml  DESIGN
  Holder foot diameter 100.0 mm, post 15.0 x 90 mm  DESIGN (post could be 40 mm: 4 coasters are 16 mm high)
  Coaster hole = post + 0.5 mm slide fit  DESIGN (both parts come from the same printer)

Assumptions: 4 coasters (typical set). Printed flat side by side: stacked on the post they would need supports and fuse.
  The holder stands on its own; `standing` is off only because the five parts are laid out on the bed.
Loads: none worth checking: a glass on a flat plate; the post carries nothing and only gets knocked sideways.
Risks: PLA softens near 55-60 degC: no pans or teapots, a hot mug may leave a dent. Post snaps off if someone
  carries the holder with something heavy on it.
Accept: coasters drop over the post without force; a spoon of water on a coaster does not reach the table.
"""

from build123d import *

from cadlib import *

# Parameters
COASTER_COUNT = 4
COASTER_D = 95.0
COASTER_T = 4.0
POOL_R = 42.5
POOL_DEPTH = 1.2
COLLAR_R = 11.0
RIB_COUNT = 8
RIB_W = 3.0
NOTCH_W = 20.0
NOTCH_D = 3.0

HOLDER_D = 100.0
HOLDER_H = 4.0
POST_D = 15.0
POST_H = 90.0
POST_TIP = 1.5
HOLE_D = clearance(POST_D, "slide")

# Layout on the bed: holder in the middle, a coaster at each corner (at least 3 mm between parts)
LAYOUT_X = 50.0
LAYOUT_Y = 87.0
SPOTS = [(sx * LAYOUT_X, sy * LAYOUT_Y) for sx in (-1, 1) for sy in (-1, 1)]

META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=[
        dict(kind="solid", a=(0, 0, 0.5), b=(0, 0, HOLDER_H + POST_H - 2), d=POST_D - 4, part=0, what="post joined to foot"),
        *[dict(kind="hole", a=(x, y, -1), b=(x, y, COASTER_T + 1), d=POST_D + 0.3, part=i + 1, what=f"post hole {i + 1}")
          for i, (x, y) in enumerate(SPOTS)],
        *[dict(kind="solid", a=(x + HOLE_D / 2 + 1.5, y, 0.5), b=(x + HOLE_D / 2 + 1.5, y, COASTER_T - 0.1), d=1.0, part=i + 1,
               what=f"collar {i + 1}") for i, (x, y) in enumerate(SPOTS)],
        dict(kind="free", a=(SPOTS[0][0] + COASTER_D / 2 - NOTCH_D / 2, SPOTS[0][1], -1),
             b=(SPOTS[0][0] + COASTER_D / 2 - NOTCH_D / 2, SPOTS[0][1], COASTER_T + 1), d=2.0, part=1, what="finger notch"),
    ],
)


def make_holder() -> Part:
    foot = Cylinder(HOLDER_D / 2, HOLDER_H, align=ON_BED)
    foot = chamfer(foot.edges().filter_by(GeomType.CIRCLE), 0.4)
    post = Cylinder(POST_D / 2, HOLDER_H + POST_H, align=ON_BED)
    post = chamfer(post.edges().group_by(Axis.Z)[-1], POST_TIP)
    return foot + Pos(0, 0, 0.4) * (post & Box(50, 50, HOLDER_H + POST_H - 0.4, align=ON_BED))


def make_coaster() -> Part:
    pool = Cylinder(POOL_R, POOL_DEPTH + 1, align=ON_BED) - Cylinder(COLLAR_R, POOL_DEPTH + 1, align=ON_BED)
    for i in range(RIB_COUNT):
        pool -= Rot(0, 0, 360 * (i + 0.5) / RIB_COUNT) * Pos(COLLAR_R - 2, 0, 0) * Box(
            POOL_R, RIB_W, POOL_DEPTH + 1, align=(Align.MIN, Align.CENTER, Align.MIN))
    disc = Cylinder(COASTER_D / 2, COASTER_T, align=ON_BED)
    disc -= Pos(COASTER_D / 2 - NOTCH_D, 0, -1) * Box(
        2 * NOTCH_D, NOTCH_W, COASTER_T + 2, align=(Align.MIN, Align.CENTER, Align.MIN))
    disc = chamfer(disc.edges().group_by(Axis.Z)[0], 0.4)
    disc -= Pos(0, 0, COASTER_T - POOL_DEPTH) * pool
    return disc - Pos(0, 0, COASTER_T + 1) * Cylinder(hole_d(HOLE_D) / 2, COASTER_T + 2, align=(Align.CENTER, Align.CENTER, Align.MAX))


def assembled() -> list[Part]:
    """Use pose: all coasters stacked on the post, 0.1 mm apart."""
    coaster = make_coaster()
    return [make_holder()] + [Pos(0, 0, HOLDER_H + 0.1 + i * (COASTER_T + 0.1)) * coaster for i in range(COASTER_COUNT)]


def assembled_probes() -> list[dict]:
    top = HOLDER_H + COASTER_COUNT * (COASTER_T + 0.1)
    return [
        dict(kind="solid", a=(0, 0, 0.5), b=(0, 0, top), d=POST_D - 4, part=0, what="post reaches through the stack"),
        dict(kind="free", a=(COASTER_D / 2 - NOTCH_D / 2, 0, HOLDER_H + 0.2), b=(COASTER_D / 2 - NOTCH_D / 2, 0, top + 30),
             d=2.0, what="finger reaches the lowest coaster"),
    ]


def build() -> list[Part]:
    coaster = make_coaster()
    return [make_holder()] + [Pos(x, y, 0) * coaster for x, y in SPOTS]
