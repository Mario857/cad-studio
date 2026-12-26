"""guitar-jack-pot-spanners: 3 double-ended non-marring box spanners for guitar jack, pot and tuner nuts.

Function: hollow hex tube spanners that tighten the nuts that work loose on every guitar and amp (output
  jack, control pots, threaded tuner bushings, pedal jacks). The tube drops over the shaft / tuner post / jack
  bushing, so the nut is turned square from above instead of with pliers or an open spanner sliding across
  the finish. Two sizes per tube (small hex at one end, large at the other), size engraved next to its end.
  Why print: passes (b) worth the cost - the bought equivalents are steel guitar-tech wrench sets (StewMac
  Guitar Tech Wrench Set, same six sizes, $26.99; GrooveTech jack/pot wrench $16.95; both looked up) against
  well under 1 EUR of filament; and plastic is the better material here because it cannot chip lacquer or plating.
Environment: indoor hand tool, no heat, no wet -> PETG (tougher than PLA, good layer bond for torsion).
Loads: finger torque, 0.5 - 1 N.m (up to 80 N at the grip radius), a few hundred cycles; the hex grip also
  takes an adjustable spanner for a last eighth of a turn - limit about 2 N.m, this is not a breaker bar. Tube torsion shear at
  the smallest nose (ring 15.4 / 11.4 mm) is about 3 MPa, and the same 80 N taken as a side push at mid height
  bends that nose to about 8 MPa: safety factor > 3 even on the weak Z layer bond. META force= is left empty
  on purpose: the audit's beam estimate treats the three separate tubes as one 97 mm bar (it reported a peak
  inside tube B for a load on tube A), so it does not apply to this multi-part plate. What actually wears
  is the socket itself: 1 N.m on a 2 mm high nut loads the six plastic corners to roughly 15 - 30 MPa
  (near PETG yield), so the hex can round out with use - see Risks (3) and Accept 5.

Dimensions (hex sizes are across flats, AF):
  tube A  3/8 in (9.53) + 10 mm     MEASURED (standard AF; amp chassis / speaker nuts, threaded tuner bushings)
  tube B  7/16 in (11.11) + 12 mm   MEASURED (standard AF; control pots, locking studs)
  tube C  1/2 in (12.70) + 14 mm    MEASURED (standard AF; output jacks, pedal DC/audio jacks)
    -> the six sizes and their uses are those of the StewMac Guitar Tech Wrench Set (looked up, not guessed).
  HEX_CLEAR 0.30 on AF (cadlib "snug", 0.15 per side)   design choice, swept +-0.1
  nose wall 2.0 at the hex corners (>= 2 mm rule), 3.1 - 3.5 at the flats; the audit's "thinnest 1.4" is the
    first 0.4 mm at the bed, where the 0.4 elephant-foot chamfers (outer rim + hex mouth) meet
  hex mouths: 0.4 chamfer at the bed end, 0.5 lead-in chamfer at the top end (hex edges only)
  nose length 8.5, except the 1/2 in jack end of tube C: 14.0 (reach into jack cups); grip 14 long,
    hex AF 22 / 26 / 24
  nose outer diameter 15.4 .. 20.5 (1/2 in jack end: 19.0): needs a recess wider than the nose and no deeper
    than the nose length   UNVERIFIED (non-mating: no recess was measured; a narrow or deep jack cup,
    e.g. some Strat / Tele cups, may not admit tube C - then the jack plate has to come off as usual)
  through bore = the small hex of each tube (>= 9.8 mm): passes 6 / 6.35 mm pot shafts and tuner posts
    UNVERIFIED (non-mating: cadlib object guitar-pot-shaft d=6 is unverified, margin here is > 3.4 mm)
  lengths 38.8 / 41.3 / 42.5 mm, digits 5 mm tall, 0.6 deep

Check WARNs kept on purpose: spec (the two untested lines above are access / pass-through margins, not fits,
  so no gauge is needed). The 0.6 mm deep ceilings of the engraved digits bridge without support.
Assumptions: which of the six sizes fits which nut on a given guitar is not known in advance - try the
  ends until one drops on without slop. Knurled round nuts (Switchcraft toggle switches) and mini-toggle
  nuts (5/16 in / 8 mm) are not covered. Printed upright as modelled so all hex bores are vertical.
Risks: (1) socket too tight or too loose by ~0.1 mm from printer hole shrink, worst at the bed ends (elephant
  foot, brim burr inside the bore: pick it out with a blade) -> found on first try on a nut; HEX_CLEAR is
  one line, and tube A alone (delete two TUBES rows) is a ~20 min test. (2) rim of the nose rubs the finish while turning if the nut has no washer or plate
  under it -> lay a paper washer or masking tape round the nut first. (3) thin plated nuts are only 2 mm high:
  a loose fit or repeated hard use rounds the plastic hex (never the nut) -> use the tightest size that
  goes on (3/8 before 10, 7/16 before 12) and reprint a worn tube: it costs 15 cents. (4) tall narrow print (40 mm on a 15 mm foot) can be knocked off the bed -> brim is on.
  (5) a seized or cross-threaded nut needs a steel spanner; this is a snugging tool, and a nut that keeps
  working loose wants a lock washer, not more torque.
Accept: 1. every end drops over a matching steel nut (M6 nut = 10 AF is the easy test) by hand, wobble < 0.5 mm.
  2. a 6.35 mm (1/4 in) shaft or drill shank passes right through every tube.
  3. tube C tightens a loose output-jack nut finger-tight without the tool touching wood or lacquer.
  4. the engraved size next to each end is readable and matches the end it sits beside.
  5. after tightening 10 nuts as hard as fingers allow: no cracks at the nose and wobble still < 0.5 mm.
"""

from math import cos, radians

from build123d import *

from cadlib import *

# Parameters
INCH = 25.4
# (small AF, large AF, small label, large label, grip AF, small-end nose length)
# small hex prints at the bottom, large at the top
TUBES = [
    (3 / 8 * INCH, 10.0, "3/8", "10", 22.0, 8.5),
    (7 / 16 * INCH, 12.0, "7/16", "12", 26.0, 8.5),
    (1 / 2 * INCH, 14.0, "1/2", "14", 24.0, 14.0),   # long 1/2 in nose: output jacks sit in cups
]
HEX_CLEAR = 0.30      # added to AF (snug fit on a steel nut)
NOSE_WALL = 2.0       # wall outside the hex corners
NOSE_LEN = 8.5        # straight thin nose at the large (top) end
GRIP_LEN = 14.0       # full-width hex grip between the 45 deg cones
GRIP_CORNER_CUT = 1.0  # grip hex corners are turned down by this much (comfort)
BED_CHAMFER = 0.4
MOUTH_CHAMFER = 0.5
TEXT_SIZE = 6.8       # font size -> digits 5.1 mm tall
TEXT_DEPTH = 0.6
TEXT_ROW = 3.6        # label centre above / below the grip middle
PITCH = 36.0          # spacing of the three tubes on the bed

META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="draft",                # thicker layers: hex bores are vertical, so fit is set in XY; keeps the plate < 1 h
    standing=False,
    loads=[],
    force=[],                      # see Loads: beam estimate is not valid for 3 separate tubes; hand calc instead
    print_orientation=(0, 0, 0),   # upright: vertical hex bores, no supports, torsion shear spread over full rings
    supports="off",
    brim="on",                     # 37-41 mm tall on a 15-19 mm foot
)


def _hex_r(af: float) -> float:
    """Circumradius of a hexagon with the given across-flats size."""
    return af / 2 / cos(radians(30))


def _engrave(text: str, grip_af: float, z: float) -> Part:
    """Text cutter on the -Y grip flat, reading left to right with the tube upright, centred at height z."""
    t = label(text, size=TEXT_SIZE, depth=TEXT_DEPTH + 0.2)
    bb = t.bounding_box()
    t = Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, 0) * t   # extra 0.2 ends up outside the flat
    return Pos(0, -grip_af / 2 + TEXT_DEPTH, z) * Rot(90, 0, 0) * t


def _tube(af_small: float, af_large: float, txt_small: str, txt_large: str, grip_af: float, nose_small: float) -> Part:
    hs, hl = af_small + HEX_CLEAR, af_large + HEX_CLEAR
    r_b = _hex_r(hs) + NOSE_WALL            # bottom (small) nose radius
    r_t = _hex_r(hl) + NOSE_WALL            # top (large) nose radius
    r_g = _hex_r(grip_af) - GRIP_CORNER_CUT
    z1 = nose_small
    z2 = z1 + (r_g - r_b)                   # 45 deg cone up to the grip
    z3 = z2 + GRIP_LEN
    z4 = z3 + (r_g - r_t)                   # 45 deg cone down to the top nose
    z5 = z4 + NOSE_LEN
    z_mid = (z2 + z3) / 2

    profile = Polygon((0, 0), (r_b, 0), (r_b, z1), (r_g, z2), (r_g, z3), (r_t, z4), (r_t, z5), (0, z5), align=None)
    body = revolve(Plane.XZ * profile, Axis.Z, 360)
    body = body & extrude(RegularPolygon(_hex_r(grip_af), 6), z5)

    body -= extrude(RegularPolygon(_hex_r(hs), 6), z_mid)
    body -= Pos(0, 0, z_mid) * extrude(RegularPolygon(_hex_r(hl), 6), z5 - z_mid)

    body = chamfer(body.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    body = chamfer(body.edges().group_by(Axis.Z)[-1].filter_by(GeomType.LINE), MOUTH_CHAMFER)  # hex lead-in only

    for rz in (0, 180):  # same labels on two opposite flats
        body -= Rot(0, 0, rz) * _engrave(txt_small, grip_af, z_mid - TEXT_ROW)
        body -= Rot(0, 0, rz) * _engrave(txt_large, grip_af, z_mid + TEXT_ROW)
    return body


def build() -> list:
    return [Pos(i * PITCH, 0, 0) * _tube(*t) for i, t in enumerate(TUBES)]
