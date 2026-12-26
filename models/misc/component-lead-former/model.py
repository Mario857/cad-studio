"""component-lead-former: stepped bending block that forms axial resistor/diode leads to 0.1 in grid pitches.

Function: lay an axial part (resistor, diode, choke, axial capacitor) across the step whose digit is the wanted
  hole pitch, body hanging in the pocket, leads in the cross groove, and fold both leads down over the rounded
  groove ends. Every part then drops into perfboard / PCB holes without re-bending. Eight steps: digit 3..10 =
  pitch in grid units (x2.54 mm) = 7.62 / 10.16 / 12.70 / 15.24 / 17.78 / 20.32 / 22.86 / 25.40 mm.
  Hold it by the flat tab ("x2.54"), narrow end pointing away: the digits then read upright. The same digits
  are repeated on the underside (crisp first layer) for when a part covers the pocket.
  Why print: passes (b) worth the cost and (c) a tool that multiplies value - a bought lead-forming gauge
  ("Biegelehre") is roughly 5-9 EUR (estimate) against ~0.2 EUR of filament, and it forms every part alike.
Environment: indoor electronics bench, room temperature, dry, no load beyond finger force (bending a 0.6 mm
  copper lead is ~5 N, so no force= check is declared). Not near the soldering iron.
Material: PLA - indoor light duty, stiff, prints the sharpest steps and digits (docs/materials.md row 1).
Mechanism: none, one rigid block. Print flat as modelled, pockets up, no supports.

Dimensions:
  grid 2.54 mm (0.1 in)                MEASURED  standard PCB / perfboard grid (IEC 60097)
  pitches 3..10 x 2.54                 MEASURED  multiples of the grid
  step width = pitch - 0.7             MEASURED  taken at the bend line (where the groove roll-over meets the
                                                 side, 1.4 below the top): lead centres land on the pitch;
                                                 0.7 = middle of the standard lead diameters 0.45-0.86 (DIN
                                                 0204..0617, DO-35, DO-41), the +-0.2 spread disappears in
                                                 0.8-1.0 mm PCB holes (non-critical)
  pocket width = pitch - 3.06          MEASURED  at lead level; clears standard bodies with >= 0.25: DO-35
                                                 <= 4.25 on step 3 (4.56), DO-41 <= 5.2 and DIN 0207 6.3-6.8
                                                 on step 4 (7.10), DIN 0309 9.0 on step 5 (9.64), DIN 0414
                                                 ~12 on step 7 (14.72), DIN 0617 ~16.5 on step 9 (19.80)
  pocket 7.4 long x 3.6 deep           MEASURED  clears body diameters up to 6 mm (DIN 0617) hanging by its leads
  side undercut 5 deg                  design    sides lean in towards the bed so a lead can be pushed ~5 deg
                                                 past square and spring back to 90 (pocket walls lean with them:
                                                 land stays 1.25)
  groove 1.2 wide x 0.6 deep, ends R0.8 design   locates leads up to 0.86 mm; the groove floor rolls over R0.8
                                                 into the side, so the bend radius is >= 1 lead diameter
  land 1.25, webs / front wall 1.6     design    wall rule minimum; straight lead >= 0.4 before the bend
  block 87.6 x 24.8 x 10, steps 9 long design    no mating dimension
Assumptions: digits count grid units, not mm (a single digit is all that fits the narrow pockets); the tab
  carries the "x2.54" factor. A body that does not drop into a pocket needs the next wider step - that is
  also the smallest pitch the part can be mounted at.
Risks: (1) pockets print 0.1-0.2 mm small and the step width can be off by the printer's XY error: a body
  that binds goes one step wider; leads > 0.3 mm off need a nudge - both found with the first resistor on
  perfboard. (2) Digits in the 4.6 mm pocket may fill in - found on first look; underside digits are the
  backup, a paint-marker wipe adds contrast. (3) PLA is not ESD-safe: fine for resistors, diodes, chokes and
  capacitors, do not form MOSFET / IC leads on it. (4) The 1.25 mm lands (0.6 mm lower at the groove) can chip
  if dropped or if a thick (>= 1 mm) lead is levered against them - form heavy leads with pliers instead.
  (5) A short body on a wide step can slide sideways: legs come out unequal (cosmetic), centre it by eye.
Accept:
  - a 1/4 W resistor (DIN 0207) formed on step 4 drops into perfboard holes 4 apart without re-bending
  - a 1N4148 formed on step 3 drops into holes 3 apart; a 1N400x on step 4 into holes 4 apart
  - caliper across the widest point of a step (just under the rounded top edge) reads pitch - 0.57
    within +-0.15 (step 4: 9.59, step 10: 24.83)
  - digits 3..10 and "x2.54" are readable on top, 3..10 underneath; the block sits flat without rocking
  - 20 resistors formed in a row all fit the same footprint; no nick marks on the leads
Check WARN kept on purpose: `support` - the 0.7 cm2 are the ceilings of the 0.6 mm deep underside digits
  (strokes <= 1 mm); they bridge cleanly without supports, and supports there would only spoil the digits.
"""

from math import radians, tan

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Lies flat on the bench, pockets up; long axis = X.
META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    loads=[],
    force=[],                       # finger force only (~5 N to fold a 0.6 mm lead), see docstring
    print_orientation=(0, 0, 0),    # flat as modelled: pockets and digits face up, zero supports
    supports="off",
    unsupported="0.6 mm deep digits on the bed face; supports would spoil them",
    brim="auto",
)

# Parameters
GRID = 2.54                         # MEASURED standard 0.1 in grid
STEPS = (3, 4, 5, 6, 7, 8, 9, 10)   # pitches in grid units
LEAD_ALLOW = 0.7                    # step width at the bend line = pitch - this (mid standard lead diameter)
STEP_L = 9.0                        # length of each step along X
NOSE = 1.6                          # wall in front of the first pocket
TAB_L = 14.0                        # grip tab behind the widest step
THICK = 10.0                        # block height = length of the folded-down lead
UNDERCUT_DEG = 5.0                  # sides lean in towards the bed: over-bend room for springback
LAND = 1.25                         # wall between pocket and step side
WEB = 1.6                           # wall between neighbouring pockets
POCKET_D = 3.6                      # pocket depth (>= body radius of a 6 mm part)
EDGE_R = 0.6                        # comfort radius on the top side edges
GROOVE_W = 1.2                      # lead locating groove across each step
GROOVE_D = 0.6
GROOVE_R = 0.8                      # bend radius where the groove floor rolls into the side
TEXT_SIZE = 6.5                     # glyphs ~4.9 mm tall x 3.2 wide: fills the pocket of step 3
TEXT_DEPTH = 0.6
TAB_TEXT = "x2.54"


def step_width(n: int) -> float:
    """Width at the bend line, GROOVE_D + GROOVE_R below the top."""
    return n * GRID - LEAD_ALLOW


def top_width(n: int) -> float:
    return step_width(n) + 2 * (GROOVE_D + GROOVE_R) * tan(radians(UNDERCUT_DEG))


def _profile(w_top: float, z0: float, z1: float, top_r: float = 0.0):
    """Cross-section in (y, z): w_top wide at z=THICK, sides leaning in by UNDERCUT_DEG towards the bed."""
    t = tan(radians(UNDERCUT_DEG))
    h0, h1 = w_top / 2 - (THICK - z0) * t, w_top / 2 - (THICK - z1) * t
    prof = Polygon((-h0, z0), (h0, z0), (h1, z1), (-h1, z1), align=None)
    if top_r:
        prof = fillet(prof.vertices().group_by(Axis.Y)[-1], top_r)
    return prof


def _bar(prof, x0: float, x1: float) -> Part:
    return extrude(Plane.YZ.offset(x0) * prof, x1 - x0)


def _engraving(text: str) -> Part:
    """Centred text cutter, baseline along +Y, glyph tops towards -X (read from the tab end)."""
    lab = label(text, size=TEXT_SIZE, depth=TEXT_DEPTH + 0.2)
    c = lab.bounding_box().center()
    return Rot(0, 0, 90) * (Pos(-c.X, -c.Y, 0) * lab)


def build() -> Part:
    body = None
    spans = []
    x = -NOSE
    for i, n in enumerate(STEPS):
        w = top_width(n)
        first, last = i == 0, i == len(STEPS) - 1
        x1 = x + STEP_L + (NOSE if first else 0) + (TAB_L if last else 0)
        xc = (0.0 if first else x) + STEP_L / 2
        full = _profile(w, 0, THICK, EDGE_R)
        low = _profile(w, 0, THICK - GROOVE_D, GROOVE_R)      # groove: lower top, R0.8 roll-over
        for seg in (_bar(full, x, xc - GROOVE_W / 2),
                    _bar(low, xc - GROOVE_W / 2, xc + GROOVE_W / 2),
                    _bar(full, xc + GROOVE_W / 2, x1)):
            body = seg if body is None else body + seg
        spans.append((n, w, xc))
        x = x1
    x_end = x
    body = chamfer(body.edges().group_by(Axis.Z)[0], 0.4)

    floor = THICK - POCKET_D
    for n, w, xc in spans:
        pocket = _profile(w - 2 * LAND, floor, THICK + 1)
        body -= _bar(pocket, xc - (STEP_L - WEB) / 2, xc + (STEP_L - WEB) / 2)
        body -= Pos(xc, 0, floor - TEXT_DEPTH) * _engraving(str(n))
        body -= Pos(xc, 0, TEXT_DEPTH) * (Rot(180, 0, 0) * _engraving(str(n)))   # underside copy

    body -= Pos(x_end - TAB_L / 2, 0, THICK - TEXT_DEPTH) * _engraving(TAB_TEXT)
    return body
