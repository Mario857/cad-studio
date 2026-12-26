"""hex-key-t-handles: 4 clip-on T-handles that turn standard L hex keys (2.5/3/4/5 mm) into T-handle drivers.

Function: the long arm of an ordinary L-shaped hex key is threaded down through the slot hole in the middle
  of the handle; the short arm drops into the open-top channel and lies flush with the handle top. The palm
  then pushes on key + handle together and the channel walls turn the key: fast spinning and a comfortable
  grip for furniture assembly, bike and printer work. Lifting the handle lifts the key (short arm rests on the
  channel floor). Optional: one 2.5 mm cable tie in the groove makes it a permanent tool.
  Why print: passes (a) + (b): clip-on handles for the L keys you already own are not sold off the shelf; the
  bought alternative is a separate T-handle hex key set (estimate 10-25 EUR, price not looked up) against
  well under 1 EUR of filament for all four.
Environment: indoor workshop, hand torque, no heat/UV/food contact -> PETG (tough, good layer bond).
Loads: hand torque about the key shaft, reacted ONLY as a couple along the short arm: one channel wall
  near the shaft, the other near the arm tip (the slot hole is looser and only locates the shaft). Each
  loaded wall bends across the layers at its root. Design limit per handle: 2.5 mm 1.5 Nm, 3 mm 2.5 Nm,
  4 mm 4 Nm, 5 mm 5 Nm. Hand calc (lever 0.6 x arm, load on the end third of the arm, wall root in
  bending): 5.5 / 7.4 / 7.4 / 8.2 MPa against ~25 MPa assumed PETG layer-bond strength, SF ~3 or more.
  Above the limit use the bare key with its long arm as the lever. The audit's `force` check is not
  usable here (its beam estimate spans the 4 separate bodies), so this hand calc is the only strength check.

Dimensions (mating):
  hex key across flats 2.5 / 3 / 4 / 5 mm, tolerance -0.05/0            MEASURED (ISO 2936 / DIN 911)
  across corners = AF * 1.1547 (2.89 / 3.46 / 4.62 / 5.77)              MEASURED (geometry of the hexagon)
  key flats lie parallel to the plane of the L (key rests flat on a table) MEASURED (ISO 2936 form);
    5-second check before printing: lay each key on a table, it must rest on a flat, not on an edge
  short arm length 18 / 20 / 25 / 28 mm                                  MEASURED (ISO 2936), non-critical:
    the channel is open at the handle end, any length fits; it only sets where the tie groove sits
  cable tie 2.5 mm wide x ~1.1 thick (groove 3.4 x 1.2; 45 deg gable 5 x 2.5 on the bed side), optional
                                                                         MEASURED (standard 2.5 mm tie)
  inside bend radius of the key: not fixed by the standard, so it is NOT used as a mating dimension:
    a 45 deg relief of leg 1.0*AF under the channel floor clears any inside radius <= 1.7*AF
Dimensions (own, free): handles L x W x H = 50x12.5x8 / 56x14x9 / 64x17x10.5 / 74x19x12.5;
  channel = AF + 0.3 (drops in / light thumb push; deliberately not a press fit: rigid walls give no
  compliance, and a loose key is harmless while a tight one wastes the print), slot hole = AF + 0.5 wide,
  AC + 0.5 long; channel depth = across corners (key vertex flush with the top); walls beside the channel
  4.85 / 5.35 / 6.35 / 6.85 mm (3.65 mm minimum locally at the tie groove).
Assumptions: user owns standard metric L keys (IKEA-style keys with the same AF also fit the channel; the
  tie groove additionally needs a short arm of at least 12 / 13 / 15 / 17 mm); ball-end keys work (ball is
  on the long arm tip). Short-series and long-series keys both fit.
Risks: (1) over-torque splits a channel wall along a layer line at the channel floor, first at the open
  end: shows as a white line or crack beside the key. Nothing in the part limits torque (an M6 screw at
  full ~10 Nm is beyond the 5 mm handle): stay under the limits above. (2) One clearance decides all four
  channels: tight = key needs a firm push, loose = key rattles (cured by the cable tie); if unsure print
  the 4 mm handle alone first (~15 min) and tune CLEAR_CHANNEL. (3) A key bent with corners (not flats)
  in the L plane would not enter the channel: not seen on ISO keys; do the table check above before
  printing. (4) First-layer squish narrows the slot hole: handled by the 0.5 mm 45 deg lead-in on the
  bed side. (5) Without the tie only gravity and friction seat the key: the palm must rest on the flush
  key top when pushing, or the handle slides down the shaft. With the tie the strap stands ~1 mm proud
  over the key under the palm.
Accept: (a) each key's long arm passes through its slot hole by hand; (b) the short arm goes into the
  channel with at most light thumb force and sits flush (+-0.5 mm) with the top; (c) seated key rocks less
  than ~2 deg when the handle is twisted back and forth by hand; (d) lifting the handle lifts the key; with
  a 2.5 mm tie in the groove the key stays in when shaken; (e) the 4 mm handle runs an M5 screw down and
  snugs it one-handed (~3 Nm, below the 4 Nm limit) with no crack or whitening at the channel floor;
  (f) size numbers are legible.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm: handle top (palm side) at +Z, key shaft points down (-Z).
META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="strong",          # torque tool: more perimeters at the channel-wall roots
    standing=False,
    loads=[],
    force=[],                  # not declared: the audit's beam estimate spans all 4 separate bodies as one
                               # beam (meaningless here); hand calc of the channel-wall root is in Loads
    print_orientation=(0, 0, 0),   # flat on the bed, channel open upward: zero supports
    supports="off",
    brim="off",
)

# Parameters
SIZES = [  # (key AF, handle length, width, height) -- AF per ISO 2936
    (2.5, 50.0, 12.5, 8.0),
    (3.0, 56.0, 14.0, 9.0),
    (4.0, 64.0, 17.0, 10.5),
    (5.0, 74.0, 19.0, 12.5),
]
AC_K = 1.1547            # across corners / across flats
CLEAR_CHANNEL = 0.15   # = FIT["snug"], per side on the key flats (channel = AF + 0.3)
CLEAR_HOLE = 0.25      # = FIT["slide"], per side in the slot hole (long arm threads through freely)
RELIEF_K = 1.0           # bend relief leg = RELIEF_K * AF (clears inside bend radius <= 1.7 * AF)
MIN_LAND = 1.5           # straight hole wall left below the relief
LEAD_IN = 0.5            # V lead-in at the channel top (above the flats' contact zone)
FOOT = 0.5               # 45 deg lead-in of the slot hole on the bed side (elephant foot)
CORNER_R = 3.0
TOP_R = 1.5              # palm-side edge fillet
BOTTOM_CHAMFER = 1.2     # finger-side edge, 45 deg (prints without support)
GROOVE_W = 3.4           # cable-tie groove (2.5 mm tie)
GROOVE_D = 1.2
GABLE_W = 5.0            # bed-side groove: 45 deg gable, 5 wide x 2.5 high (tie sits ~flush, no bridge)
GROOVE_X0 = 5.0          # groove centre = GROOVE_X0 + 2 * AF from the shaft axis (inside the short arm)
LABEL_SIZE = 6.0
LABEL_D = 0.6
PART_SPACING = 6.0       # between handles on the plate


def handle(af: float, l: float, w: float, h: float) -> Part:
    ac = af * AC_K
    floor = h - ac                       # channel floor height
    ch_w = af + 2 * CLEAR_CHANNEL
    hole_w = af + 2 * CLEAR_HOLE
    xh = ac / 2 + CLEAR_HOLE             # half length of the slot hole (key corners point +-X)
    relief = min(RELIEF_K * af, floor - MIN_LAND)
    gx = GROOVE_X0 + 2 * af

    body = rounded_box(l, w, h, radius=CORNER_R, top_radius=TOP_R, bottom_chamfer=BOTTOM_CHAMFER)

    ch_len = l / 2 + 1 - xh
    xc = xh + ch_len / 2
    channel = Pos(xc, 0, floor + (ac + 1) / 2) * Box(ch_len, ch_w, ac + 1)
    s = (ch_w / 2 + LEAD_IN) * 2 ** 0.5
    lead = Pos(xc, 0, h) * Rot(45, 0, 0) * Box(ch_len, s, s)
    hole = Pos(0, 0, h / 2) * Box(2 * xh, hole_w, h + 2)
    foot = extrude(Rectangle(2 * xh + 2 * FOOT, hole_w + 2 * FOOT), FOOT, taper=45)
    relief_cut = extrude(
        Plane.XZ * Polygon((xh - 0.01, floor + 0.01), (xh + relief, floor + 0.01),
                           (xh - 0.01, floor - relief), align=None),
        hole_w / 2, both=True)
    # tie groove: square on the sides and top; on the bed side a 45 deg gable (no flat ceiling to bridge)
    ring = Pos(gx, 0, h / 2) * Box(GROOVE_W, w + 4, h + 4) - Pos(gx, 0, h / 2 - GROOVE_D / 2 - 2) * Box(
        GROOVE_W, w - 2 * GROOVE_D, h - GROOVE_D + 4)
    gable = extrude(
        Plane.XZ * Polygon((gx - GABLE_W / 2, -0.01), (gx + GABLE_W / 2, -0.01), (gx, GABLE_W / 2), align=None),
        w / 2 + 2, both=True)
    txt = Pos(-(l / 4 + xh / 2), 0, h - LABEL_D) * label(f"{af:g}", size=LABEL_SIZE, depth=LABEL_D + 0.01)

    return body - channel - lead - hole - foot - relief_cut - ring - gable - txt


def build() -> list:
    parts, y = [], 0.0
    for af, l, w, h in SIZES:
        parts.append(Pos(0, y + w / 2, 0) * handle(af, l, w, h))
        y += w + PART_SPACING
    return parts
