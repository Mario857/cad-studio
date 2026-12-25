"""phone-card-holder: stick-on card holder for the back of a phone case, 2 cards, <= 4 mm thick.

Spec: flat base (adhesive face at z=0) with a dovetail pocket: the pocket walls lean in at 45 deg,
so they overlap the card edges by 0.6 mm on three sides while the part prints flat with no supports. The pocket is
wide enough at the TOP edge of the second card. At the open +X end a 1.3 mm stop with a 45 deg ramp stands across the
pocket; the last 25 mm of the side walls do not reach over the cards. So the cards are locked by the stop, and a push with
the thumb (about 2 N for one card, 4 N for two) bends their free end up the ramp and out. Card long axis along the phone's.

Dimensions:
  - Bank card 85.6 x 54 x 0.76 mm  STANDARD ISO/IEC 7810 ID-1
  - Play around two cards 0.6 mm in width, 0.6 mm in length  DESIGN
  - Stop 1.3 mm high: above the first card and 0.5 mm of the second; cards free over the last 25 mm  DESIGN
  - Outside 92.0 x 60.8 x 3.9 mm; base 1 mm (not 1.2) to stay below 4 mm, hence the wall WARN  DESIGN
Assumptions: phone case back flat and at least 61 mm wide; two cards without raised digits (0.5 mm higher: one card).
Loads: none (two cards weigh 10 g).
Risks: the push needed is calculated, not tried: too loose or too stiff, change STOP_H by 0.2 or FREE_L by 5 mm. Tape lets go on silicone cases.
Accept: cards slide in over the stop and click down; one card alone and two cards both stay when the holder is shaken open
end down; both come out with one thumb.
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
STOP_H = 1.3            # stop at the open end
STOP_T = 1.4            # flat top of the stop, behind its 45 deg ramp
FREE_L = 25.0           # the cards can bend up over this length: nothing above them
RAIL_W = 1.6            # solid rail beside the pocket (at pocket floor)
CORNER_R = 4.0          # outer corner radius
TOP_R = 0.6             # top edge round

STACK_T = CARDS * CARD_T
POCKET_L = CARD_L + CLEAR_L + STACK_T            # at the pocket floor; the walls lean in 45 deg above it
POCKET_W = CARD_W + CLEAR_W + 2 * STACK_T
POCKET_H = STACK_T + CLEAR_W / 2 + OVERLAP       # pocket floor to the blunt edge
OUT_L = POCKET_L + RAIL_W + STOP_H + STOP_T
STOP_X = OUT_L / 2 - STOP_H - STOP_T              # foot of the ramp: the card ends lie here
FREE_W = CARD_W + 2 * CLEAR_W                     # straight walls beside the free ends
OUT_W = POCKET_W + 2 * RAIL_W
OUT_H = BASE_T + POCKET_H + EDGE_T
assert OUT_H <= 4.0


def _probes() -> list[dict]:
    """The corners of the card stack, and the walls over the card edges."""
    x0 = -OUT_L / 2 + RAIL_W + STACK_T + CLEAR_L / 2            # closed end of the stack
    z = BASE_T + STACK_T - 0.15                                 # top edge of the upper card
    y = CARD_W / 2
    end = x0 + CARD_L                                            # open end of the stack
    lifted = BASE_T + STOP_H + STACK_T                          # top of the stack when its end is on the stop
    return [
        *[dict(kind="free", a=(x0, s * (y - 0.1), z), b=(end, s * (y - 0.1), z), d=0.2, what="card edge, whole length")
          for s in (-1, 1)],
        dict(kind="free", a=(x0 + 0.1, -y, z), b=(x0 + 0.1, y, z), d=0.2, what="card edge, closed end"),
        dict(kind="free", a=(x0 + 1, 0, BASE_T + STACK_T / 2), b=(end, 0, BASE_T + STACK_T / 2), d=STACK_T - 0.1, what="card stack"),
        *[dict(kind="solid", a=(-30, s * (y - 0.2), OUT_H - 0.25), b=(STOP_X - FREE_L - 1, s * (y - 0.2), OUT_H - 0.25), d=0.2,
               what="wall reaches over the card") for s in (-1, 1)],
        # one card alone, and the upper one of two, run against the stop
        dict(kind="solid", a=(end + 2, -CARD_W / 4, BASE_T + CARD_T / 2), b=(end + 2, CARD_W / 4, BASE_T + CARD_T / 2), d=CARD_T,
             what="stop for the lower card"),
        dict(kind="solid", a=(end + 2.2, -CARD_W / 4, BASE_T + CARD_T + 0.25), b=(end + 2.2, CARD_W / 4, BASE_T + CARD_T + 0.25), d=0.4,
             what="stop for the upper card"),
        # and with the end bent up nothing is in the way of the 54 mm wide cards
        *[dict(kind="free", a=(end - FREE_L / 3, s * (y - 0.3), h), b=(OUT_L / 2 + 5, s * (y - 0.3), h), d=0.4, what="way out over the stop")
          for s in (-1, 1) for h in (BASE_T + STOP_H + 0.25, lifted - 0.2)],
    ]


META["probes"] = _probes()


def build() -> Part:
    body = rounded_box(OUT_L, OUT_W, OUT_H, radius=CORNER_R, top_radius=TOP_R)
    x0 = -OUT_L / 2 + RAIL_W                 # closed end of the pocket floor
    roof_end = STOP_X - FREE_L               # from here on the cards can bend up
    z0, z1 = BASE_T, BASE_T + POCKET_H
    length = roof_end - x0
    bot = Plane.XY.offset(z0) * Pos(x0 + length / 2, 0) * Rectangle(length, POCKET_W)
    top_l = length - POCKET_H
    top_w = POCKET_W - 2 * POCKET_H
    top = Plane.XY.offset(z1) * Pos(x0 + POCKET_H + top_l / 2, 0) * Rectangle(top_l, top_w)
    body -= loft([bot, top])                 # 45 deg dovetail pocket
    body -= Pos(x0 + POCKET_H + top_l / 2, 0, z1 - 0.01) * Box(top_l, top_w, EDGE_T + 1, align=ON_BED)
    # open end: straight walls, floor with ramp and stop
    far = OUT_L / 2 + 1
    end = Polygon((roof_end - 0.01, z0), (STOP_X, z0), (STOP_X + STOP_H, z0 + STOP_H), (far, z0 + STOP_H), (far, OUT_H + 1),
                  (roof_end - 0.01, OUT_H + 1), align=None)
    body -= extrude(Plane.XZ * end, FREE_W / 2, both=True)
    return body
