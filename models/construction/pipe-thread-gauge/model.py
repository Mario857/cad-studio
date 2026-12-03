"""pipe-thread-gauge: go/no-go plate that names a G (BSP) pipe thread, G1/8 to G1, male and female.

Function: plumbing threads are named by a nominal bore that matches nothing you can measure (a "1/2 inch"
  thread is 21 mm across). This plate has one HOLE (male threads) and one TAB (female threads) per size, with
  the size engraved under the hole. The rule is engraved on the plate:
    male thread   = the SMALLEST hole it passes through
    female thread = the LARGEST tab that enters it up to the engraved go-line (5 mm deep)
  Tabs point four ways (G1/8 left end, G1 right end, G1/2 top edge, G1/4 G3/8 G3/4 bottom edge, G3/4 8 mm
  longer) so the G1/8, G1/2, G3/4 and G1 tabs also reach ports that sit flush in a wall or manifold.
  Why print: passes (a) - a task-specific gauge that hardware shops do not stock in this form; the bought
  alternative is a BSP thread identification gauge/caliper card (roughly 8-15 EUR online, estimate) or calipers
  plus a lookup table. Also (b): about 0.4 EUR of filament.
Environment: indoor / toolbox / van, occasionally wet fittings, no load, no heat beyond a hot car.
Material: PETG - tolerates a hot toolbox or car better than PLA, does not mind water, and the thin tabs are
  tougher than in plain PLA. Neighbouring sizes differ by >= 2.8 mm, so PETG's accuracy is ample.
Loads: none in use (hand tool). Worst case is a tab levered sideways inside a fitting (see Risks).
Mechanism: none (rigid go/no-go gauge).

Dimensions (ISO 228-1, sizes G1/8, G1/4, G3/8, G1/2, G3/4, G1):
  major diameter d (male, max)    9.728 / 13.157 / 16.662 / 20.955 / 26.441 / 33.249   MEASURED (ISO 228-1)
  minor diameter D1 (female, min) 8.566 / 11.445 / 14.950 / 18.631 / 24.117 / 30.291   MEASURED (ISO 228-1)
  male tolerance on d   0 .. -0.214 / -0.250 / -0.250 / -0.284 / -0.284 / -0.360       MEASURED (ISO 228-1)
  female tolerance on D1 0 .. +0.282 / +0.445 / +0.445 / +0.541 / +0.541 / +0.640      MEASURED (ISO 228-1)
  hole = d + HOLE_CLEAR 0.8 (printed size; hole_d() adds the printer's hole shrink)     design choice, not validated
  tab diagonal = D1 - TAB_CLEAR 0.6; tab width = sqrt(diagonal^2 - T^2)                 design choice, not validated
  -> worst case the wrong neighbour is still refused by > 1.9 mm, the right size has 0.6-0.8 mm of room
  plate 164 x 51 x 3, tabs 10 long (G3/4: 18), go-line 5 from the tip, hole webs 6      design choice
  labels: 7 mm font (5.3 mm capitals), engraved 0.6 deep                                design choice
Assumptions: the thread being checked is a pipe thread of the G / R / Rp (BSP) family, which is what European
  taps, valves, hoses and fittings use. Nothing mates with a specific product; the two clearances are the only
  values not taken from the standard and are confirmed by the Accept tests on known fittings.
Risks:
  - It names the SIZE, not the thread family: NPT of the same nominal size and a few metric fine threads
    (M10x1 ~ G1/8, aerator M22/M24 fall between G1/2 and G3/4) give a plausible reading. User finds out when
    the fitting will not screw on by hand; pitch is not checked.
  - The rare sizes G5/8 and G7/8 have no column: male reads G3/4 / G1, female reads G1/2 / G3/4, with
    noticeably more play than a true fit (about 3.5 mm instead of < 1.5 mm).
  - A larger tab can sink 1-2 mm into the countersink of a smaller port: only count a tab that reaches its go-line.
  - Heavily over-extruded print: holes small / tabs wide, a correct thread is refused and reads one size up
    (male) or down (female). Found at the first Accept test with a known fitting.
  - Smallest tab (7.4 x 3 mm) can snap at the root if levered inside a fitting; the other five keep working.
  - PTFE-taped or painted male threads can read one size up; clean the thread first.
  - G1/4 and G3/8 tabs share an edge with the longer G3/4 tab, so they cannot reach a port flush in a large
    flat face (free-standing fittings, the usual case for these sizes, are fine).
  - Single-colour engraving is low-contrast: rub a paint marker over the text and wipe if it is hard to read.
Accept:
  - A washing-machine / garden hose nut (G3/4 female) goes over the "G3/4" tab to the go-line, not over "G1".
  - A standard tap-connector or basin-tap tail (G1/2 male) passes the "G1/2" hole and not the "G3/8" hole.
  - An angle-valve outlet (G3/8 male) passes the "G3/8" hole and not the "G1/4" hole.
  - Every label is readable at arm's length; plate lies flat (no corner lift > 0.5 mm).
  - No tab bends visibly under firm thumb pressure.
"""

from math import sqrt

from build123d import *

from cadlib import *

# Coordinates = print orientation: plate flat on the bed, labels on top. Hand tool, no in-use orientation.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),  # flat: labels up, holes vertical (round), tabs get full-width layers
    supports="off",
    brim="auto",
)

# Parameters
# (label, male major diameter d, female minor diameter D1, tab side, tab length) - diameters per ISO 228-1
TAB_LEN = 10.0      # how far a tab sticks out
TAB_LONG = 18.0     # G3/4 tab: 8 mm proud of its edge neighbours so it reaches flush ports
SIZES = [
    ("G1/8", 9.728, 8.566, "left", TAB_LEN),
    ("G1/4", 13.157, 11.445, "bottom", TAB_LEN),
    ("G3/8", 16.662, 14.950, "bottom", TAB_LEN),
    ("G1/2", 20.955, 18.631, "top", TAB_LEN),
    ("G3/4", 26.441, 24.117, "bottom", TAB_LONG),
    ("G1", 33.249, 30.291, "right", TAB_LEN),
]
T = 3.0             # plate thickness
HOLE_CLEAR = 0.8    # diametral clearance of a hole over the nominal male major diameter
TAB_CLEAR = 0.6     # diametral clearance of a tab diagonal under the nominal female minor diameter
HOLE_WEB = 6.0      # material between neighbouring holes
EDGE = 4.0          # material between holes and the plate ends
TOP_EDGE = 7.0      # material above the largest hole (room for two title lines above the G1/2 hole)
LABEL_BAND = 10.0   # strip under the holes that carries the size labels
TAB_LEAD = 0.5      # 45 deg lead-in on the tab tip corners
GO_DEPTH = 5.0      # go-line distance from the tab tip: the tab must enter this far to count
GO_LINE_W = 0.8
GO_LINE_D = 0.4
CORNER_R = 3.0
LABEL_SIZE = 7.0    # font size; capitals come out ~0.76 x = 5.3 mm tall
TITLE_SIZE = 7.0
TITLE_LINE_GAP = 2.5
TITLE_TOP = 3.5     # plate top edge to the top of the first title line
TEXT_DEPTH = 0.6
TITLES = ("MALE = SMALLEST HOLE", "FEMALE = LARGEST TAB")
BED_CHAMFER = 0.4

TAB_ROT = dict(bottom=0, top=180, left=-90, right=90)  # tab is modelled pointing -Y from the origin


def _centered_label(text: str, size: float):
    s = label(text, size=size, depth=TEXT_DEPTH + 0.1)
    c = s.bounding_box().center()
    return Pos(-c.X, -c.Y, 0) * s


def layout():
    """[(label, cx, cy, hole_d_model, tab_w, side, tab_len)], plate length, plate height."""
    cols, x = [], EDGE
    for name, d_major, d_minor, side, tab_len in SIZES:
        dh = hole_d(d_major + HOLE_CLEAR)
        diag = d_minor - TAB_CLEAR
        cols.append((name, x + dh / 2, LABEL_BAND + dh / 2, dh, sqrt(diag * diag - T * T), side, tab_len))
        x += dh + HOLE_WEB
    length = x - HOLE_WEB + EDGE
    height = LABEL_BAND + max(c[3] for c in cols) + TOP_EDGE
    return cols, length, height


def _tab_loc(side, cx, cy, length, height):
    x, y = dict(bottom=(cx, 0), top=(cx, height), left=(0, cy), right=(length, cy))[side]
    return Pos(x, y, 0) * Rot(0, 0, TAB_ROT[side])


def build() -> Part:
    cols, length, height = layout()

    # plate: lower-left corner at origin
    part = extrude(Pos(length / 2, height / 2) * RectangleRounded(length, height, CORNER_R), T)

    for name, cx, cy, dh, tab_w, side, tab_len in cols:
        tab = Polygon(
            (-tab_w / 2, 0.5),
            (-tab_w / 2, -tab_len + TAB_LEAD),
            (-tab_w / 2 + TAB_LEAD, -tab_len),
            (tab_w / 2 - TAB_LEAD, -tab_len),
            (tab_w / 2, -tab_len + TAB_LEAD),
            (tab_w / 2, 0.5),
            align=None,
        )
        part += _tab_loc(side, cx, cy, length, height) * extrude(tab, T)

    for name, cx, cy, dh, tab_w, side, tab_len in cols:
        part -= Pos(cx, cy, 0) * Cylinder(dh / 2, T, align=ON_BED)

    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)

    z_txt = T - TEXT_DEPTH
    for name, cx, cy, dh, tab_w, side, tab_len in cols:
        part -= Pos(cx, LABEL_BAND / 2, z_txt) * _centered_label(name, LABEL_SIZE)
        go = Pos(0, -tab_len + GO_DEPTH, T - GO_LINE_D) * Box(tab_w + 1, GO_LINE_W, GO_LINE_D + 0.1, align=ON_BED)
        part -= _tab_loc(side, cx, cy, length, height) * go

    # title block above the small holes (left aligned)
    y = height - TITLE_TOP
    for text in TITLES:
        s = _centered_label(text, TITLE_SIZE)
        w, cap = s.bounding_box().size.X, s.bounding_box().size.Y
        y -= cap / 2
        part -= Pos(EDGE + 1 + w / 2, y, z_txt) * s
        y -= cap / 2 + TITLE_LINE_GAP
    return part
