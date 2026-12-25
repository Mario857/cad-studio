"""invoice-inbox-wall: wall mail sorter with 3 cascading pockets labelled IN / TO PAY / PAID.

Spec: back plate screwed to the wall through 2 keyhole slots; three pockets step down toward the
front (back pocket highest). Each pocket takes DL / C5 envelopes and A4 folded in thirds
(210 x 99 mm) standing on the long edge; pocket floors are 45-degree V-bottoms (support-free)
so letters slide to the front corner. Raised labels on each pocket front.
Printed standing as in use (all walls vertical, floors 45 deg, no supports).
Keyholes: push the round opening over the screw head and slide the sorter 10 mm down. The narrow slot at the wall side then
sits behind the head; the head lies in the wide channel on the room side.

Dimensions:
  - Pocket 236 mm wide inside for C5 229 x 162 (3.5 mm per side) or DL 220 x 110  STANDARD ISO 269
  - Pocket 25 mm deep, front walls 70 mm high in 55 mm steps, walls 2.5, back 4.5 mm  DESIGN
  - Keyhole: opening 9 mm, slot 4.6 mm, for wood screws 4 mm with a head of at most 8.5 mm  UNVERIFIED
Assumptions: screws 160 mm apart, head left 3 mm off the wall; stack at most 20 mm per pocket.
Loads: 0.5 kg of mail per pocket (1.5 kg), permanent -> ABS.
Risks: a screw head over 8.5 mm does not go through the opening. The 240 mm tall ABS print can lift at the corners: brim on,
chamber closed and warm. An envelope wider than 235 mm does not go in.
Accept: the sorter drops onto both screws, cannot be pulled straight off the wall and does not rattle when full.
"""

from build123d import *

from cadlib import *

LABELS = ["IN", "TO PAY", "PAID"]   # back -> front

# Mail / fits
IN_W = 236.0             # inner pocket width (C5 229 mm + 3.5 mm per side)
POCKET_D = 25.0          # pocket depth (stack thickness)
POCKET_H = 70.0          # front wall top above the pocket's lowest floor point
STEP = 55.0              # front-wall top step between pockets
BACK_ABOVE = 55.0        # back plate above the back pocket front wall (keyholes)
T = 2.5                  # pocket walls / floors
BACK_T = 4.5
TEXT_SIZE = 9.0
TEXT_DEPTH = 0.6

# Keyholes (fits)
KH_HEAD_D = 9.0
KH_SLOT_W = 4.6
KH_SLOT_L = 10.0
KH_LIP = 2.5             # plastic between screw head and wall; the wide channel in front of it is open to the room
KH_X = 80.0
KH_TOP = 30.0            # opening below the top edge
MAIL_G = 500.0           # per pocket

N = len(LABELS)
OUT_W = IN_W + 2 * T
LIFT = T / 2 + T * 2 ** 0.5                                         # front pocket floor underside touches z = 0
TOPS = [LIFT + POCKET_H + (N - 1 - k) * STEP for k in range(N)]     # front wall tops
BACK_TOP = TOPS[0] + BACK_ABOVE
KH_Z = BACK_TOP - KH_TOP                                            # centre of the opening
SEAT_Z = KH_Z + KH_SLOT_L                                           # screw position when hung


def keyhole_probes() -> list[dict]:
    probes = []
    for x, side in ((-KH_X, "left"), (KH_X, "right")):
        beside = (KH_SLOT_W + KH_HEAD_D) / 4 + 0.1                  # under the head, next to the shank
        probes += [
            dict(kind="free", a=(x, -BACK_T - 40, KH_Z), b=(x, 1, KH_Z), d=8.5, what=f"{side} opening for the head"),
            dict(kind="slot", a=(x, -BACK_T - 1, SEAT_Z), b=(x, 1, SEAT_Z), d=4.0, what=f"{side} screw seat"),
            dict(kind="free", a=(x, -KH_LIP - 1, KH_Z), b=(x, -KH_LIP - 1, SEAT_Z), d=1.8, what=f"{side} slide path"),
            dict(kind="free", a=(x, -BACK_T - 40, SEAT_Z), b=(x, -KH_LIP - 0.1, SEAT_Z), d=8.5, what=f"{side} head room"),
            *[dict(kind="solid", a=(x + s * beside, -0.1, SEAT_Z), b=(x + s * beside, 0.1 - KH_LIP, SEAT_Z), d=1.5,
                   what=f"{side} lip behind the head") for s in (-1, 1)],
        ]
    return probes


META = dict(
    material="ABS",
    quality="standard",
    standing=False,
    # mail in pocket k pulls on the back plate where the rear pocket's floor meets it
    loads=[dict(at=(0, -BACK_T - k * (POCKET_D + T) - POCKET_D / 2, TOPS[k]), grams=MAIL_G,
                root=((0, -BACK_T - 1.0, TOPS[0] - POCKET_H + POCKET_D), (0, 1, 0))) for k in range(N)],
    print_orientation=(0, 0, 0),
    supports="off",          # only raised-letter undersides (0.6 mm) flag; they print fine
    brim="on",               # ABS, tall 241 mm wide part
    probes=keyhole_probes(),
)


def build() -> Part:
    # pocket k = 0 (back) .. N-1 (front); front-wall outer face y_f[k] (wall at y = 0, front = -Y)
    y_in = [-BACK_T - k * (POCKET_D + T) - POCKET_D for k in range(N)]  # inner face of front wall k
    s2 = T * 2 ** 0.5
    tops = TOPS
    lows = [t - POCKET_H for t in tops]

    shapes = [Pos(-BACK_T / 2, BACK_TOP / 2) * Rectangle(BACK_T, BACK_TOP)]
    for k in range(N):
        yf, yb = y_in[k] - T, y_in[k] + POCKET_D        # front wall outer, back wall face
        wall_bot = lows[k + 1] + POCKET_D + T - s2 + 0.3 if k + 1 < N else 0.0  # buried in the 45 deg floor below
        shapes.append(Pos(yf + T / 2, (tops[k] + wall_bot) / 2) * Rectangle(T, tops[k] - wall_bot))
        # 45-degree floor: top surface from (yf + T, low) up to the back wall
        y0, z0 = yf + T / 2, lows[k] - T / 2
        L = yb + T - y0
        shapes.append(Polygon((y0, z0), (y0 + L, z0 + L), (y0 + L, z0 + L - s2), (y0, z0 - s2), align=None))
    body = extrude(Plane.YZ * shapes[0], OUT_W / 2, both=True)
    for s in shapes[1:]:
        body += extrude(Plane.YZ * s, OUT_W / 2, both=True)

    # stepped side walls
    pts = [(0, 0), (0, tops[0])]
    for k in range(N):
        yf = y_in[k] - T
        pts += [(yf, tops[k])]
        if k + 1 < N:
            pts += [(yf, tops[k + 1])]
    pts += [(y_in[-1] - T, 0)]
    side = Polygon(*pts, align=None)
    for sx in (-1, 1):
        body += Pos(sx * (OUT_W / 2 - T / 2), 0, 0) * extrude(Plane.YZ * side, T / 2, both=True)

    # labels on pocket fronts
    for k, text in enumerate(LABELS):
        yf = y_in[k] - T
        txt = label(text, size=TEXT_SIZE, depth=TEXT_DEPTH + 0.4)
        z = tops[k] - TEXT_SIZE - 6
        body += Pos(0, yf + 0.4, z) * Rot(90, 0, 0) * txt

    # keyholes: teardrop opening, shank slot with teardrop top, head channel with 45 deg top on the room side
    w = KH_HEAD_D + 0.4
    channel = Polygon((-KH_LIP, KH_Z - w / 2), (-KH_LIP, SEAT_Z + w / 2), (-BACK_T - 1, SEAT_Z + w / 2 + BACK_T + 1 - KH_LIP),
                      (-BACK_T - 1, KH_Z - w / 2), align=None)
    for x in (-KH_X, KH_X):
        cut = Pos(x, 0, KH_Z) * teardrop_hole(KH_HEAD_D, BACK_T * 3, along="Y")
        cut += Pos(x, 0, SEAT_Z) * teardrop_hole(KH_SLOT_W, BACK_T * 3, along="Y")
        cut += Pos(x, 0, (KH_Z + SEAT_Z) / 2) * Box(KH_SLOT_W, BACK_T * 3, KH_SLOT_L)
        cut += Pos(x, 0, 0) * extrude(Plane.YZ * channel, w / 2, both=True)
        body -= cut
    return body
