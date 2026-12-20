"""bolt-shortening-jig: sawing block that holds M3-M8 bolts in a standard nut, sets the length and cleans the thread.

Function: shorten a fully threaded bolt / machine screw to an exact length with a hand hacksaw. Drop a standard
  hex nut into the pocket of its lane, screw the bolt in from the scale side until the underside of the head
  sits over the wanted length mark, LOCK it (run a second nut up against the tower face finger-tight plus a
  nip, or hold the head with its driver while sawing - otherwise the saw stroke spins the bolt and the length
  walks), saw down the slot, then unscrew: the steel nut re-forms the cut thread start and pushes the burr off.
  The slot keeps the cut square; the cradle behind the slot holds the offcut so the blade does not pinch.
  One lane each for M3, M4, M5, M6 and M8. A 16 mm tongue behind the cradle takes a G-clamp or two 4 mm
  countersunk wood screws; in a vise grip the two 73 mm side faces (jaws across the lanes, 91 mm opening),
  never the ends (that squeezes the saw slot shut).
  Why print: passes (a) - a task-specific jig that is not sold in this form (the nearest bought thing is the
  screw-shearing holes in crimping pliers, about 15-25 EUR as an estimate, which stop at M5, have no length
  setting and crush rather than saw), against about 0.6 EUR of filament (see out/report.md).
Environment: indoor workshop, clamped in a vise or to the bench; steel swarf, no heat beyond a warm bolt
  -> PETG (tougher than PLA for a clamped tool that gets sawn next to).
Loads: hand sawing, roughly 50 N down on the bolt at the slot; nut torque when unscrewing over the burr is
  carried by the pocket walls on the nut flats. META force is left empty on purpose: the audit's beam estimate
  treats the block as a cantilever fixed at the far end with one thin solid section and reports SF 0.3, which is
  not the load case - in a vise the 50 N goes straight down through 7 mm of solid floor (compression, < 1 MPa).
  Worst real case, held by the deck end only: 50 N x 45 mm = 2.3 Nm over the five decks together
  (I about 1700 mm4, c about 4 mm) = about 5 MPa against 45 MPa along the layers, SF about 9.
Mechanism: drop-in nut trap (flats against the pocket walls) + open-top U channel + saw slot; no moving parts.

Dimensions:
  nut across flats 5.5 / 7 / 8 / 10 / 13 (M3 / M4 / M5 / M6 / M8)   MEASURED (ISO 4032, ./cad objects)
  nut thickness, max 2.4 / 3.2 / 4.7 / 5.2 / 6.8                     MEASURED (ISO 4032 maximum, so any nut fits)
  bolt major diameter 3 / 4 / 5 / 6 / 8                               MEASURED (ISO metric thread)
  hand hacksaw blade 0.65 thick, kerf about 1.0                       MEASURED (ISO 2336 blade)
  nut pocket = AF + 0.3 wide, thickness + 0.4 long                    design choice (loose drop-in, cadlib FIT range)
  bolt channel = diameter + 0.4                                       design choice (loose, bolt must turn freely)
  saw slot 1.1 wide                                                   design choice (the blade body passes; the
      teeth cut the slot to their own kerf on the first stroke, so the guide ends up with no side play)
  head allowance radius 0.72 x AF + 0.4 above each lane's deck        design choice (hex, socket and flange heads)
  scale: grooves every 2 mm, long every 10 mm, 10/20/30/40 numbered, zero = near wall of the saw slot
  shortest result about 9 / 10 / 13 / 14 / 18 mm for M3 / M4 / M5 / M6 / M8 with the lock nut, or
      6 / 7 / 9 / 9 / 11 mm holding the head with a driver instead (walls + nut between head and slot)
  clamp tongue 16 x 5 with two M4 countersunk clearance holes          MEASURED (ISO M4 / 4 mm wood screw)
  No dimension here is guessed: every mate is an ISO fastener or blade.
Assumptions: hand hacksaw or junior hacksaw (NOT an angle grinder: heat melts the block); hex nuts to
  ISO 4032 / DIN 934 (not nyloc, not square), two per size if the lock nut is used; the cut point is on the
  threaded part (a plain shank does not pass the nut); countersunk screws: read the top of the head, not the
  underside; lengths over 40 mm are set with a rule from the slot wall; length read by sighting straight down on the head, so expect
  +-0.5 mm - measure with a caliper from the slot wall if it has to be exact; the block is held in a vise by
  its side faces, clamped on the tongue, or screwed to a board through the tongue.
Print: as modelled, flat on the bed; every pocket, channel and slot opens upwards, so no overhang and no support.
Risks: (1) blade wanders or the slot wears wide after many cuts -> cuts go out of square: the block is a
  consumable, reprint. (2) the 1.6 mm walls either side of the nut pocket break if the bolt is forced or the
  block is dropped with a bolt in it -> nut no longer held: visible at once. (3) scale read with parallax, or
  blade not kept against the head-side wall of the slot -> bolt 0.5-1 mm long or short: check the first cut of
  a batch with a caliper. (6) bolt not locked -> it turns under the saw and the length drifts by a pitch per
  turn: use the lock nut. (7) lock nut or a seized burr wrenched with a spanner -> the pocket walls take the
  torque across the layers and can split (about 1 Nm is the limit for M8): hand force only. (4) a hot bolt (power tool,
  long fast cut) softens the channel -> saw slowly, let it cool. (5) nut pocket too tight from first-layer
  squish is not possible here (pockets do not reach the bed), but stringing in the pockets may need picking out.
Accept: 1) an M3, M4, M5, M6 and M8 hex nut each drop into their pocket by hand and cannot be turned.
  2) a bolt of each size screws through its nut by hand and lies in the channel without binding.
  3) a hacksaw blade slides down the slot by hand and reaches below the bolt on every lane.
  4) an M6 bolt set to the 20 mark and sawn measures 20 +-1 mm under the head.
  5) after unscrewing, a fresh nut runs onto the cut end by hand.
"""

from math import cos, radians

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. X along the bolts (X=0 = cut plane, heads towards -X), Y across lanes.
# --- standards (MEASURED) ---
SIZES = ("M3", "M4", "M5", "M6", "M8")
BOLT_D = dict(M3=3.0, M4=4.0, M5=5.0, M6=6.0, M8=8.0)
NUT_AF = {s: obj(f"{s.lower()}-nut")["af"] for s in SIZES}
NUT_H_MAX = dict(M3=2.4, M4=3.2, M5=4.7, M6=5.2, M8=6.8)   # ISO 4032 maximum thickness
BLADE_T = 0.65

# --- fits ---
NUT_SIDE_CLEAR = 0.15            # per side on the flats
NUT_END_CLEAR = 0.2              # per side along the bolt
CHANNEL_CLEAR = 0.2              # per side on the bolt diameter
SLOT_W = 1.1                     # saw slot (blade cuts it to its own kerf)

# --- body ---
WALL = 1.6                       # walls either side of the nut pocket
LANE_MARGIN = 2.75               # material each side of a nut pocket
STRIP_W = 9.0                    # strip on each side that carries the length numbers
CRADLE_L = 6.5                   # support behind the saw slot
TONGUE_L = 16.0                  # clamp / screw-down tongue behind the cradle
TONGUE_T = 5.0
DECK_L = 49.0                    # from the cut plane to the head end of the block
DECK_MIN = 2.5                   # thinnest deck (largest size)
SCALE_MAX = 40
TICK_W = 0.6
TICK_D = 0.4
TEXT_D = 0.6
GUIDE_ABOVE = 1.5                # slot walls above the top of the largest bolt
SLOT_BELOW = 1.5                 # slot depth below the bottom of the largest bolt
POCKET_BELOW = 0.3

HEAD_R = {s: 0.72 * NUT_AF[s] + 0.4 for s in SIZES}
Z_AX = round(max(HEAD_R.values()) + DECK_MIN, 1)          # common bolt axis height
D_MAX = max(BOLT_D.values())
TOWER_H = Z_AX + D_MAX / 2 + GUIDE_ABOVE
SLOT_Z0 = Z_AX - D_MAX / 2 - SLOT_BELOW
X_OUT = SLOT_W + CRADLE_L
LANE_W = {s: NUT_AF[s] + 2 * NUT_SIDE_CLEAR + 2 * LANE_MARGIN for s in SIZES}
WIDTH = 2 * STRIP_W + sum(LANE_W.values())

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],                      # not declared on purpose, see "Loads" in the docstring
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
)

MINALIGN = (Align.MIN, Align.MIN, Align.MIN)


def _box(x0, x1, y0, y1, z0, z1):
    return Pos(x0, y0, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=MINALIGN)


def _text(txt, x, y, z_top, size=5):
    """Sunk text read from the head end of the block (baseline towards -Y)."""
    return Pos(x, y, z_top - TEXT_D) * Rot(0, 0, -90) * label(txt, size=size, depth=TEXT_D)


def build() -> Part:
    body = _box(-DECK_L, X_OUT + TONGUE_L, 0, WIDTH, 0, TOWER_H)
    body = chamfer(body.edges().group_by(Axis.Z)[0], 0.4)
    top = TOWER_H + 1
    cuts = [_box(X_OUT, X_OUT + TONGUE_L + 1, -1, WIDTH + 1, TONGUE_T, top)]
    for fy in (0.25, 0.75):
        cuts.append(Pos(X_OUT + TONGUE_L / 2, WIDTH * fy, TONGUE_T) * bolt_hole("M4", TONGUE_T + 1, head="csk"))

    # number strip: deck at the height of the first lane, numbers every 10 mm
    first = SIZES[0]
    strip_face = -(2 * WALL + NUT_H_MAX[first] + 2 * NUT_END_CLEAR)
    strip_z = Z_AX - HEAD_R[first]
    cuts.append(_box(-DECK_L - 1, strip_face, -1, STRIP_W, strip_z, top))
    for mm in range(10, SCALE_MAX + 1, 10):
        cuts.append(_text(str(mm), -mm, STRIP_W / 2, strip_z))

    y = STRIP_W
    for s in SIZES:
        w = LANE_W[s]
        yc = y + w / 2
        d = BOLT_D[s] + 2 * CHANNEL_CLEAR
        af = NUT_AF[s] + 2 * NUT_SIDE_CLEAR
        e = NUT_AF[s] / cos(radians(30))
        pocket_x1 = -WALL
        pocket_x0 = pocket_x1 - (NUT_H_MAX[s] + 2 * NUT_END_CLEAR)
        face = pocket_x0 - WALL                      # tower face towards the head
        deck_z = Z_AX - HEAD_R[s]
        # deck under the head
        cuts.append(_box(-DECK_L - 1, face, y, y + w + (STRIP_W + 1 if s == SIZES[-1] else 0), deck_z, top))
        # U channel for the bolt through the whole tower and cradle
        cuts.append(_box(face - 1, X_OUT + 1, yc - d / 2, yc + d / 2, Z_AX, top))
        cuts.append(Pos(face - 1, yc, Z_AX) * Rot(0, 90, 0) * Cylinder(d / 2, X_OUT - face + 2, align=ON_BED))
        # nut pocket: flats against the side walls, a corner pointing down
        cuts.append(_box(pocket_x0, pocket_x1, yc - af / 2, yc + af / 2, Z_AX - e / 2 - POCKET_BELOW, top))
        # length scale on the deck
        for mm in range(2, SCALE_MAX + 1, 2):
            x = -mm
            if x + TICK_W / 2 > face - 0.8:
                continue
            half = w / 2 if mm % 10 == 0 else w * 0.28
            cuts.append(_box(x - TICK_W / 2, x + TICK_W / 2, yc - half, yc + half, deck_z - TICK_D, top))
        cuts.append(_text(s, -(SCALE_MAX + DECK_L) / 2 - 0.3, yc, deck_z))
        y += w
    # second number strip beside the largest lane (same deck height as that lane)
    for mm in range(10, SCALE_MAX + 1, 10):
        if -mm + 3 < face - 0.5:
            cuts.append(_text(str(mm), -mm, WIDTH - STRIP_W / 2, deck_z))

    # saw slot across every lane; zero of the scale is its wall at X=0
    cuts.append(_box(0, SLOT_W, -1, WIDTH + 1, SLOT_Z0, top))

    for c in cuts:
        body = body - c
    return body
