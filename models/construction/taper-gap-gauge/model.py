"""taper-gap-gauge: 1:10 measuring wedge that reads gaps and joints from 1 to 20 mm.

Function: push the wedge into a gap until it stops and read the gap width in mm at the tick where the gap
  edge meets the sloped edge. Uses: gap under a straightedge / spirit level (floor and wall flatness), frame
  to wall joints before picking shims (frame-shim-set), door and worktop gaps, open (through) joints.
  Needs room to enter: insertion depth = 10 x (gap - 1) mm, so a blind 3 mm tile joint needs 20 mm of depth
  and cannot be read; open or through gaps only.
  The flat base edge is the reference; the sloped edge rises 1 mm per 10 mm of length, so 0.5 mm of gap is
  5 mm of travel and is easy to read. Scale is engraved on one side face: tick every 1 mm (longer at 10, 15,
  20), short tick every 0.5 mm (from 2.5), numerals 5..20 just right of their tick. The tip end is 1.0 mm.
Why print: passes (b) worth the cost: a plastic or steel measuring wedge (Messkeil) retails for roughly
  5-15 EUR (estimate, not looked up) against about 0.3 EUR of filament; nothing custom is needed to use it.
Environment: indoor and building site, hand tool, dust and damp, no heat, no food contact.
Material: PETG (docs/materials.md "tougher, mild heat": the 1 mm tip must not snap like plain PLA would).
Loads: none in use beyond light hand pressure (no force= declared). Never hammer it in.
Mechanism: none (single rigid part, no fits, no fasteners).

Dimensions (no mating dimension at all; every value is a design definition printed into the part itself):
  slope 1:10 (rise 1 mm per 10 mm)            MEASURED (design definition, check with calipers, see Accept)
  range 1.0 .. 20.0 mm, tip end 1.0 mm thick  MEASURED (design definition)
  tick pitch 10 mm = 1 mm of gap, half 5 mm   MEASURED (follows from the slope)
  body width 12 mm, handle 30 x 20 mm         MEASURED (design choice, not critical)
  hang hole 5 mm                              MEASURED (design choice, not critical)
  overall 220 x 20 x 12 mm

Assumptions:
  - Modelled lying on its side = print orientation (a hand tool has no fixed in-use pose). The wedge profile
    is in the XY plane on purpose: its accuracy then comes from the printer's XY accuracy (about 0.1 mm), not
    from 0.2 mm layer steps. Do not re-orient it standing on the base edge.
  - Scale on the top face only; the bed face keeps the 0.4 mm elephant-foot chamfer, so the bottom 0.4 mm of
    the 12 mm wide slope does not touch the work. Read with the engraved side towards you.
  - Ticks run out through the sloped edge as 0.8 x 0.6 mm nicks so the reading point is unambiguous; they
    stop 0.8 mm short of the base edge, which stays an unbroken reference.
  - Brim is forced on: with the bed chamfer the tip's first layer is only 0.2 mm wide and would not stick.
    The brim joins inside the chamfer recess, so its remnant stays clear of both measuring edges.
  - READ_OFFSET (default 0) shifts the whole scale: if the drill-shank test reads 0.1 mm high on your
    printer, set READ_OFFSET = 0.1 and reprint (0.1 mm of error = 1 mm of tick shift).
  - Numerals use the house minimum text size 5 (glyphs about 3.7 mm tall); bigger ones do not fit at 5..8.

Risks:
  - Printer XY scale error or over-extrusion shifts every reading by the same 0.1-0.2 mm; found with the
    drill-shank test in Accept, corrected with READ_OFFSET. Good for building tolerances (0.5 mm), not for
    machinist work.
  - The Z seam may land on one of the two sharp tip corners; a 0.1-0.2 mm seam bump is a 10-20 % error at
    1-2 mm. Check the seam in the slicer preview and paint it onto the handle end if it sits on the slope.
  - The 1 mm tip bends or chips if the wedge is levered or forced; readings below 2 mm are then off.
    Found by the tip no longer measuring 1.0 mm. Push with fingers only.
  - PETG stringing or blobs on the sloped edge add to the reading; scrape the slope clean after printing.
  - A long thin PETG part can lift at the ends; the side face then rocks on a table (the base edge stays
    straight, readings are barely affected). Found by laying it on its side on a flat table.
  - Engraved numerals are small (3.7 mm) and fill with site dust; rub pencil or paint marker in and wipe
    for contrast. If still hard to read, count ticks from the longer 10 / 15 / 20 ones.

Accept:
  - Primary: a 6 mm and a 10 mm drill shank, each lying on a flat table under a straightedge: the wedge slid
    under next to the shank reads 6 and 10 +-0.25 mm (same sign of error on both = set READ_OFFSET).
  - Calipers at the 10 and 20 ticks, using the thin jaw tips with their uphill edge on the tick (flat jaws
    ride on their thick-side edge of a taper): 10.0 / 20.0 +-0.2 mm.
  - Tip end measures 1.0 +-0.2 mm and survives being pushed by hand into a 1.5 mm gap ten times.
  - Base edge on a flat table: no visible light gap over 0.3 mm; slope edge straight on a steel rule.
  - All ticks and the numerals 5..20 are legible at arm's length (after a pencil rub if needed).
"""

from build123d import *

from cadlib import *

# Modelled as printed (lying on its side); see Assumptions.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),  # wedge profile in XY: accuracy from XY, scale face up
    supports="off",
    brim="on",                    # tip first layer is 0.2 mm wide: see Assumptions
)

# Parameters (X = length from the virtual apex, Y = measured gap, Z = body width)
SLOPE = 10.0          # mm of length per mm of rise
RANGE_MIN = 1.0       # tip end thickness = smallest reading
RANGE_MAX = 20.0      # largest reading
READ_OFFSET = 0.0     # calibration: reading error found with the drill-shank test (+ = reads high)
WIDTH = 12.0          # body width (print height)
HANDLE_L = 30.0       # constant-height grip after the last tick
HANDLE_R = 4.0        # corner radius at the handle end
HANG_D = 5.0          # hang hole
BED_CHAMFER = 0.4     # elephant-foot chamfer on the bed face

ENGRAVE = 0.6         # depth of ticks and numerals
TICK_W = 0.8
TICK_FIVE = 7.0       # tick length at 10, 15, 20 (5 is limited by the body height)
TICK_ONE = 4.0        # tick length at whole mm
TICK_HALF = 1.5       # tick length at half mm
HALF_FROM = 2.5       # first half-mm tick
NUM_FROM = 5          # first numeral
NUM_SIZE = 5.0
NUM_DX = 1.4          # numeral left edge, right of its tick centre
NUM_Y = 0.7           # numeral bottom above the base edge
TICK_BASE_GAP = 0.8   # ticks stop this far above the base edge
UNIT_SIZE = 6.0


def _engraved(text: str, size: float, x_left: float, y_bottom: float) -> Part:
    """Text cutter with its lower-left corner at (x_left, y_bottom), sunk into the top face."""
    t = label(text, size=size, depth=ENGRAVE + 0.1)
    b = t.bounding_box()
    return Pos(x_left - b.min.X, y_bottom - b.min.Y, WIDTH - ENGRAVE) * t


def _tick(value: float, length: float) -> Part:
    """Groove at gap reading `value`, running from the sloped edge towards the base."""
    x = (value - READ_OFFSET) * SLOPE
    top = x / SLOPE  # body height at the tick
    length = min(length, top - TICK_BASE_GAP)
    over = 0.3  # run out through the sloped edge
    return Pos(x, top - length / 2 + over / 2, WIDTH - ENGRAVE) * Box(
        TICK_W, length + over, ENGRAVE + 0.1, align=(Align.CENTER, Align.CENTER, Align.MIN)
    )


def build() -> Part:
    x0 = RANGE_MIN * SLOPE
    x1 = RANGE_MAX * SLOPE
    x2 = x1 + HANDLE_L
    profile = Polygon(
        (x0, 0), (x2, 0), (x2, RANGE_MAX), (x1, RANGE_MAX), (x0, RANGE_MIN), align=None
    )
    part = extrude(Plane.XY * profile, WIDTH)

    # Round the handle end, then chamfer the bed face (before any cuts).
    end_edges = [e for e in part.edges().filter_by(Axis.Z) if e.center().X > x2 - 0.1]
    part = fillet(end_edges, HANDLE_R)
    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)

    cutters = []
    n_min = int(RANGE_MIN) + 1  # the tip end itself is RANGE_MIN
    for n in range(n_min, int(RANGE_MAX) + 1):
        cutters.append(_tick(n, TICK_FIVE if n % 5 == 0 else TICK_ONE))
        if n >= NUM_FROM:
            cutters.append(_engraved(str(n), NUM_SIZE, (n - READ_OFFSET) * SLOPE + NUM_DX, NUM_Y))
    v = HALF_FROM
    while v < RANGE_MAX:
        cutters.append(_tick(v, TICK_HALF))
        v += 1.0

    # Handle: unit text and hang hole.
    unit = _engraved("mm", UNIT_SIZE, x1 + 9.0, RANGE_MAX / 2 - 1.6)
    hole = Pos(x2 - 7.0, RANGE_MAX / 2, 0) * Cylinder(
        hole_d(HANG_D) / 2, WIDTH, align=ON_BED
    )
    cutters += [unit, hole]

    for c in cutters:
        part = part - c
    return part
