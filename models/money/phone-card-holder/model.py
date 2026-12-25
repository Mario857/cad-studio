"""phone-card-holder: stick-on card holder for the back of a phone case, 2 cards, <= 4 mm thick.

Spec: flat base (adhesive face at z=0) with a dovetail pocket: the pocket walls lean in at 45 deg,
so they overlap the card edges by 0.6 mm on three sides while the part prints flat with no supports. The pocket is
wide enough at the TOP edge of the second card. The face is an open window: push the cards out of the open +X end
with the thumb. Card long axis along the phone's long axis.

Dimensions:
  - Bank card 85.6 x 54 x 0.76 mm  STANDARD ISO/IEC 7810 ID-1
  - Play around two cards 0.6 mm in width, 0.6 mm in length  DESIGN
  - Outside 89.3 x 60.8 x 3.9 mm; base 1 mm (not 1.2) to stay below 4 mm, hence the wall WARN  DESIGN
Assumptions: phone case back flat and at least 61 mm wide; two cards without raised digits (0.5 mm higher: one card).
Loads: none (two cards weigh 10 g).
Risks: nothing but friction closes the open end: one card alone can slide out when shaken; carry two, or a paper shim.
Tape lets go on silicone cases.
Accept: two cards slide in without force, stay when the phone is held open end down, and come out with the thumb.
Hardware: 3M VHB double-sided tape (e.g. 4910/5952), ~50 x 80 mm, or 2 strips 15 mm wide.
"""

from build123d import *

from cadlib import *

META = dict(
    material="ABS",
    quality="fine",
    standing=False,
    loads=[],
    print_orientation=(0, 0, 0),  # adhesive face on the bed (flattest face for the tape)
    supports="off",
    brim="on",                    # large thin flat ABS part
)

# Parameters
CARD_L, CARD_W, CARD_T = 85.6, 54.0, 0.76
CARDS = 2
CLEAR_L = 0.6           # length clearance
CLEAR_W = 0.6           # width clearance, total
BASE_T = 1.0            # adhesive base
OVERLAP = 0.6           # walls reach this far over the card edges
EDGE_T = 0.5            # blunt edge of the walls, no knife edge
RAIL_W = 1.6            # solid rail beside the pocket (at pocket floor)
CORNER_R = 4.0          # outer corner radius
TOP_R = 0.6             # top edge round

STACK_T = CARDS * CARD_T
POCKET_L = CARD_L + CLEAR_L + STACK_T            # at the pocket floor; the walls lean in 45 deg above it
POCKET_W = CARD_W + CLEAR_W + 2 * STACK_T
POCKET_H = STACK_T + CLEAR_W / 2 + OVERLAP       # pocket floor to the blunt edge
OUT_L = POCKET_L + RAIL_W
OUT_W = POCKET_W + 2 * RAIL_W
OUT_H = BASE_T + POCKET_H + EDGE_T
assert OUT_H <= 4.0


def _probes() -> list[dict]:
    """The corners of the card stack, and the walls over the card edges."""
    x0 = -OUT_L / 2 + RAIL_W + STACK_T + CLEAR_L / 2            # closed end of the stack
    z = BASE_T + STACK_T - 0.15                                 # top edge of the upper card
    y = CARD_W / 2
    return [
        *[dict(kind="free", a=(x0, s * (y - 0.1), z), b=(OUT_L / 2 + 5, s * (y - 0.1), z), d=0.2, what="card edge, whole length")
          for s in (-1, 1)],
        dict(kind="free", a=(x0 + 0.1, -y, z), b=(x0 + 0.1, y, z), d=0.2, what="card edge, closed end"),
        dict(kind="free", a=(x0 + 1, 0, BASE_T + STACK_T / 2), b=(OUT_L / 2 + 5, 0, BASE_T + STACK_T / 2), d=STACK_T - 0.1,
             what="card stack"),
        *[dict(kind="solid", a=(-30, s * (y - 0.2), OUT_H - 0.25), b=(30, s * (y - 0.2), OUT_H - 0.25), d=0.2,
               what="wall reaches over the card") for s in (-1, 1)],
    ]


META["probes"] = _probes()


def build() -> Part:
    body = rounded_box(OUT_L, OUT_W, OUT_H, radius=CORNER_R, top_radius=TOP_R)
    x0 = -OUT_L / 2 + RAIL_W                 # closed end of the pocket floor
    ext = 30.0                               # pocket runs out through the open end
    z0, z1 = BASE_T, BASE_T + POCKET_H
    bot = Plane.XY.offset(z0) * Pos(x0 + (POCKET_L + ext) / 2, 0) * Rectangle(POCKET_L + ext, POCKET_W)
    top_l = POCKET_L + ext - POCKET_H
    top_w = POCKET_W - 2 * POCKET_H
    top = Plane.XY.offset(z1) * Pos(x0 + POCKET_H + top_l / 2, 0) * Rectangle(top_l, top_w)
    body -= loft([bot, top])                 # 45 deg dovetail pocket
    body -= Pos(x0 + POCKET_H + top_l / 2, 0, z1 - 0.01) * Box(top_l, top_w, EDGE_T + 1, align=ON_BED)
    return body
