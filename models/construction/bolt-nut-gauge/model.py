"""bolt-nut-gauge: flat sorting card that sizes metric bolts M3-M12, their nuts/heads (spanner size) and length.

Function: identify loose metric fasteners from the screw jar without calipers.
  - 7 go-holes M3 M4 M5 M6 M8 M10 M12: the bolt is the size of the SMALLEST hole it drops through
    WITHOUT TURNING (a bolt one size up can be screwed into the plastic - that is not a fit).
  - 9 open forks 5.5 7 8 10 13 16 17 18 19: the nut / hex head is the SMALLEST fork it enters; the
    number is the spanner size (16/18 = ISO 4032 M10/M12, 17/19 = the older DIN 934 M10/M12 still sold).
  - length scale along the top edge, zero = the square left end: hook the head over the end, shank along
    the edge; short tick every 5 mm, long tick every 10 mm, number every 20 mm (to 160).
  Why print: passes (b) worth the cost - a plastic bolt/nut gauge card is a ~6-12 EUR mail-order item
  (estimate, not looked up; DIY-shop aisle gauges are not for sale) against well under 1 EUR of filament,
  and this one adds the ISO-vs-DIN 16/17 and 18/19 forks for standard hex nuts and heads.
Environment: indoor workshop / toolbox, dry, may sit in a warm van -> PETG (tougher fork prongs than PLA,
  no softening at 60 C). No load, no mechanism: a go/no-go gauge with 1 mm (0.5 mm at M3) size steps.
Loads: none (hand gauge); force/loads left empty.

Dimensions (all standards, no object to measure):
  bolt nominal diameters 3 4 5 6 8 10 12                 MEASURED (ISO 261 coarse series)
  hex across flats 5.5 7 8 10 13 (M3-M8)                 MEASURED (ISO 4032, = cadlib m3..m8-nut af)
  hex across flats 16 / 18 (M10 / M12)                   MEASURED (ISO 4032 / ISO 4014)
  hex across flats 17 / 19 (M10 / M12)                   MEASURED (DIN 934 / DIN 933)
  scale pitch 5 mm, zero at left end face                MEASURED (by construction)
  HOLE_CLEAR 0.3 on diameter, FORK_CLEAR 0.3 on width    design choice: target printed size = nominal + 0.3.
    Holes are drawn another +0.2 larger (cadlib hole_d: vertical holes print small), forks are not.
    No coupon needed: even if a hole does not shrink at all and prints +0.15 large, the next size up
    still cannot drop in (M5 hole 5.65 max vs M6 bolt 5.79 min; M3 hole 3.65 vs M4 3.82; fork 16 at
    16.45 max vs a 17 nut 16.73 min). The tight side (true size must enter) is checked by Accept 1-2.
  card 170 x 62 x 3, text 5.8 mm caps engraved 0.6       design choice (no mate)
Assumptions: ISO/DIN hex and metric coarse fasteners only (no 12/14/15 mm forks: JIS, flange and
  automotive small-hex M8/M10 heads read one fork too large); thread pitch (fine vs coarse) is NOT gauged; length is read
  under the head (hex/socket/pan) - for countersunk screws put the head top flush with the end instead.
Risks:
  1. Over-extrusion / elephant foot closes the small holes: a true M3 or M4 then reads one size up.
     A seam blob inside a hole does the same. Found by Accept 1; fix with ./cad calibrate, or open the
     hole with a drill 0.3 over nominal (3.3 / 4.3 / 5.3 mm), never the nominal-size bit.
  2. Imperial look-alikes fool it (#8 = 4.17 mm passes as M4, 5/16" = 7.94 mm as M8, 1/2" AF as 13):
     it sorts metric stock, it does not prove a thread is metric.
  3. Same-colour engraving on glossy PETG is low contrast and stringing can fill the 0.8 mm ticks ->
     rub a paint marker or wax crayon into the engraving and wipe the face. Scale accuracy is print
     accuracy incl. PETG shrink (up to ~0.5 mm per 100 mm): fine for 5 mm bolt-length steps, not a ruler.
  4. Mixed ISO/DIN nuts: a worn 17 can feel loose yet still not enter 16 - always take the smallest fork.
  5. Wear / misuse: forcing or screwing steel threads through the holes cuts them oversize over time;
     re-run Accept 1 if readings start to disagree with a known bolt, and reprint (0.5 EUR).
Accept:
  1. An M6 bolt drops through hole M6 under its own weight and does not enter M5; an M4 does not enter M3.
  2. An M8 nut (13 AF) slides into fork 13 with visible play < 0.7 mm and does not enter fork 10.
  3. A 17 mm nut or bolt head does not enter fork 16 (ISO/DIN pair is separated).
  4. Tick "100" is 100.0 +-0.5 mm from the left end against a steel rule.
  5. Card lies flat (< 0.5 mm rock) and every label reads at 40 cm (after colour fill if needed).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation (card lying on the bench, text up), Z up, mm.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),  # flat, text up: holes and forks are vertical, zero supports
    supports="off",
    brim="auto",
)

# Parameters
CARD_L = 170.0          # X, also the scale length
CARD_W = 62.0           # Y
CARD_T = 3.0            # Z
CORNER_R = 3.0          # three corners; the top-left (scale zero) corner stays square
FOOT_CHAMFER = 0.4      # elephant-foot relief on every bottom edge incl. holes and forks

BOLT_SIZES = (3, 4, 5, 6, 8, 10, 12)          # nominal thread diameters (ISO 261)
HOLE_CLEAR = 0.3        # go-hole = nominal + this (diametral), then hole_d() print compensation
HOLE_ROW_Y = 28.5       # from the bottom edge
HOLE_X0 = 19.0
HOLE_PITCH = 22.0
HOLE_LABEL_Y = 40.5

FORK_AF = (5.5, 7, 8, 10, 13, 16, 17, 18, 19)  # across flats = spanner size
FORK_CLEAR = 0.3        # fork width = AF + this
FORK_DEPTH_K = 0.6      # fork depth = max(FORK_DEPTH_MIN, K * AF)
FORK_DEPTH_MIN = 5.0
FORK_LABEL_Y = 16.5

TICK_PITCH = 5.0
TICK_W = 0.8
TICK_SHORT = 3.5
TICK_LONG = 6.0
SCALE_NUM_EVERY = 20
SCALE_NUM_MAX = 160
SCALE_NUM_Y = 49.5

TEXT_SIZE = 8.0         # font size -> 5.8 mm cap height
ENGRAVE = 0.6


def _engrave(text: str, x: float, y: float) -> Part:
    """Text cutter centred on (x, y), sunk ENGRAVE into the top face."""
    t = label(text, size=TEXT_SIZE, depth=ENGRAVE + 0.2)
    bb = t.bounding_box()
    cx, cy = (bb.min.X + bb.max.X) / 2, (bb.min.Y + bb.max.Y) / 2
    return Pos(x - cx, y - cy, CARD_T - ENGRAVE) * t


def _fmt(v: float) -> str:
    return f"{v:g}"


def build() -> Part:
    # Plate with its lower-left corner at the origin (shifted to centre at the end).
    plate = Pos(CARD_L / 2, CARD_W / 2, 0) * Box(CARD_L, CARD_W, CARD_T, align=ON_BED)
    round_these = [
        e for e in plate.edges().filter_by(Axis.Z)
        if not (e.center().X < 1 and e.center().Y > CARD_W - 1)  # keep the scale-zero corner square
    ]
    plate = fillet(round_these, CORNER_R)

    # Go-holes
    for i, d in enumerate(BOLT_SIZES):
        x = HOLE_X0 + i * HOLE_PITCH
        r = hole_d(d + HOLE_CLEAR) / 2
        plate -= Pos(x, HOLE_ROW_Y, -1) * Cylinder(r, CARD_T + 2, align=ON_BED)

    # Nut forks, open to the bottom edge, evenly spaced
    widths = [af + FORK_CLEAR for af in FORK_AF]
    gap = (CARD_L - sum(widths)) / (len(widths) + 1)
    fork_x = []
    x = gap
    for w, af in zip(widths, FORK_AF):
        depth = max(FORK_DEPTH_MIN, FORK_DEPTH_K * af)
        plate -= Pos(x + w / 2, depth / 2 - 1, -1) * Box(w, depth + 2, CARD_T + 2, align=ON_BED)
        fork_x.append(x + w / 2)
        x += w + gap

    plate = chamfer(plate.edges().group_by(Axis.Z)[0], FOOT_CHAMFER)

    # Engraving (top face)
    cuts = []
    for i, d in enumerate(BOLT_SIZES):
        cuts.append(_engrave(f"M{d}", HOLE_X0 + i * HOLE_PITCH, HOLE_LABEL_Y))
    for cx, af in zip(fork_x, FORK_AF):
        cuts.append(_engrave(_fmt(af), cx, FORK_LABEL_Y))
    n = 1
    while n * TICK_PITCH < CARD_L - CORNER_R:
        mm = n * TICK_PITCH
        ln = TICK_LONG if n % 2 == 0 else TICK_SHORT
        cuts.append(Pos(mm, CARD_W - ln / 2 + 0.5, CARD_T - ENGRAVE)
                    * Box(TICK_W, ln + 1, ENGRAVE + 0.2, align=ON_BED))
        if mm % SCALE_NUM_EVERY == 0 and mm <= SCALE_NUM_MAX:
            cuts.append(_engrave(_fmt(mm), mm, SCALE_NUM_Y))
        n += 1
    for c in cuts:
        plate -= c

    return Pos(-CARD_L / 2, -CARD_W / 2, 0) * plate
