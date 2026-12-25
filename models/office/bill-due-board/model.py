"""bill-due-board: wall board with day pegs 1-31 and movable press-fit bill markers.

Spec: 7 x 5 calendar grid (days 1-31) with a raised day number and a Ø6 peg in each cell, header
"BILLS DUE", two keyhole slots for wall screws. 10 marker tags (RENT, POWER, ...) with a press-fit
hole slide onto the peg of the day the bill is due; pegs are long enough for 3 stacked markers.
Keyholes: push the round opening over the screw head, slide the board 10 mm down. The narrow slot at the wall side
then sits behind the head; the head lies in the wide channel on the room side, visible left and right of the header.
Modeled in print coordinates (board back on the bed, pegs up) and rotated to in-use (vertical
on the wall, pegs toward -Y) at the end; markers are laid out below the board, coplanar.

Dimensions:
  - Board 268 x 200 x 5 mm, cells 36 x 32 mm, pegs 6 x 11 mm  DESIGN
  - Keyhole: opening 9 mm, slot 4.6 mm, for wood screws 4 mm with a head of at most 8.5 mm  UNVERIFIED
  - Marker hole = printed peg + 0.15 mm, press fit  UNVERIFIED
Assumptions: screws 224 mm apart, head left 3 mm off the wall. Marker hole fit tuned by MARKER_FIT.
Loads: its own weight, about 0.2 kg on two screws; the markers weigh 1-2 g each.
Risks: markers too tight or loose on the pegs: print one marker first, tune MARKER_FIT. The big flat ABS board can lift at
the corners: brim on, chamber closed and warm. A screw head over 8.5 mm does not go through the opening.
Accept: the board drops onto both screws and cannot be pulled straight off the wall; a marker stays on its peg.
"""

from build123d import *

from cadlib import *

META = dict(
    material="ABS",
    quality="standard",              # large board; marker fit tuned via MARKER_FIT
    standing=False,
    loads=[],
    print_orientation=(-90, 0, 0),   # board back on the bed, pegs and text up
    supports="off",
    brim="on",                        # ABS, 268 x 200 mm flat board
)

MARKERS = ["RENT", "POWER", "WATER", "PHONE", "NET", "CARD", "LOAN", "INSUR", "TAX", "GAS"]

# Grid
COLS, ROWS = 7, 5
PITCH_X = 36.0
PITCH_Y = 32.0
MARGIN = 8.0
HEADER_H = 24.0
BOARD_T = 5.0
CORNER_R = 6.0
NUM_SIZE = 7.0
HEAD_SIZE = 10.0
TEXT_DEPTH = 0.6

# Pegs / markers (fits)
PEG_D = 6.0
PEG_L = 11.0           # 3 markers x 3 mm + 2 mm
PEG_DY = -7.0          # peg centre below cell centre
NUM_DY = 7.5           # number centre above cell centre
MARKER_FIT = 0.15      # snug press fit on the peg
MARKER_W = 34.0
MARKER_H = 13.0
MARKER_T = 3.0
MARKER_TEXT = 5.0
MARKER_HOLE_X = -11.0  # hole offset from marker centre

# Keyholes (fits)
KH_HEAD_D = 9.0
KH_SLOT_W = 4.6
KH_SLOT_L = 10.0
KH_LIP = 2.5           # plastic between screw head and wall; the wide channel is above it, open to the room
KH_EDGE = 22.0         # screw to board edge

BOARD_W = COLS * PITCH_X + 2 * MARGIN
BOARD_H = ROWS * PITCH_Y + HEADER_H + 2 * MARGIN
HEADER_Y = BOARD_H - MARGIN - HEADER_H / 2
KEYHOLES = [(sx * (BOARD_W / 2 - KH_EDGE), HEADER_Y - KH_SLOT_L / 2) for sx in (-1, 1)]   # opening; the slot goes up


def in_use(x: float, y: float, z: float) -> tuple:
    """Print coordinates -> in use, like Rot(90, 0, 0) at the end of build()."""
    return (x, -z, y)


def keyhole_probes() -> list[dict]:
    probes = []
    for (x, y0), side in zip(KEYHOLES, ("left", "right")):
        seat = y0 + KH_SLOT_L
        beside = (KH_SLOT_W + KH_HEAD_D) / 4 + 0.1        # under the head, next to the shank
        probes += [
            dict(kind="free", a=in_use(x, y0, BOARD_T + 1), b=in_use(x, y0, -1), d=8.5, part=0, what=f"{side} opening for the head"),
            dict(kind="slot", a=in_use(x, seat, BOARD_T + 1), b=in_use(x, seat, -1), d=4.0, part=0, what=f"{side} screw seat"),
            dict(kind="free", a=in_use(x, y0, KH_LIP + 1), b=in_use(x, seat, KH_LIP + 1), d=1.8, part=0, what=f"{side} slide path"),
            dict(kind="free", a=in_use(x, seat, BOARD_T + 1), b=in_use(x, seat, KH_LIP + 0.1), d=8.5, part=0,
                 what=f"{side} head room"),
            *[dict(kind="solid", a=in_use(x + s * beside, seat, 0.1), b=in_use(x + s * beside, seat, KH_LIP - 0.1), d=1.5,
                   part=0, what=f"{side} lip behind the head") for s in (-1, 1)],
        ]
    return probes


META["probes"] = keyhole_probes()


def make_board() -> Part:
    board = Pos(0, BOARD_H / 2, 0) * rounded_box(BOARD_W, BOARD_H, BOARD_T, radius=CORNER_R)
    board = fillet(board.edges().group_by(Axis.Z)[-1], 1.0)
    top = BOARD_T
    board += Pos(0, HEADER_Y, top - 0.01) * label("BILLS DUE", size=HEAD_SIZE, depth=TEXT_DEPTH)
    for d in range(31):
        r, c = divmod(d, COLS)
        x = (c - (COLS - 1) / 2) * PITCH_X
        y = BOARD_H - MARGIN - HEADER_H - (r + 0.5) * PITCH_Y
        board += Pos(x, y + NUM_DY, top - 0.01) * label(str(d + 1), size=NUM_SIZE, depth=TEXT_DEPTH)
        peg = Pos(x, y + PEG_DY, top - 0.01) * Cylinder(PEG_D / 2, PEG_L, align=ON_BED)
        board += chamfer(peg.edges().group_by(Axis.Z)[-1], 0.6)

    for x, y0 in KEYHOLES:
        opening = Pos(x, y0, -1) * Cylinder(KH_HEAD_D / 2, BOARD_T + 2, align=ON_BED)
        shank = Pos(x, y0 + KH_SLOT_L / 2, -1) * Rot(0, 0, 90) * extrude(
            SlotOverall(KH_SLOT_L + KH_SLOT_W, KH_SLOT_W), BOARD_T + 2)
        channel = Pos(x, y0 + KH_SLOT_L / 2, KH_LIP) * Rot(0, 0, 90) * extrude(
            SlotOverall(KH_SLOT_L + KH_HEAD_D + 0.4, KH_HEAD_D + 0.4), BOARD_T)
        board -= opening + shank + channel
    return board


def make_marker(text: str) -> Part:
    m = rounded_box(MARKER_W, MARKER_H, MARKER_T, radius=MARKER_H / 2 - 0.5)
    m -= Pos(MARKER_HOLE_X, 0, MARKER_T + 1) * pin_hole(PEG_D + MARKER_FIT, MARKER_T + 2)
    x_txt = (MARKER_HOLE_X + PEG_D / 2 + 1.5 + MARKER_W / 2 - 2) / 2   # centre of the area right of the hole
    m += Pos(x_txt, 0, MARKER_T - 0.01) * label(text, size=MARKER_TEXT, depth=TEXT_DEPTH)
    return m


def build():
    parts = [make_board()]
    for i, t in enumerate(MARKERS):
        r, c = divmod(i, 5)
        x = (c - 2) * (MARKER_W + 6)
        y = -12 - r * (MARKER_H + 6)
        parts.append(Pos(x, y, 0) * make_marker(t))
    return [Rot(90, 0, 0) * p for p in parts]      # print coords -> in-use (vertical, pegs to -Y)
