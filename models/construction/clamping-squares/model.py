"""clamping-squares: pair of braced 100 mm positioning squares that hold two boards at 90 deg while glue sets or screws go in.

Function: lay one square in each inside corner of a carcass, drawer or frame, clamp each board to a leg
  (clamp jaw reaches through the window onto the leg's inner face), then glue / screw. The braced triangle keeps
  the corner square without a helper. The hypotenuse is a 45 deg face for checking mitres. Two plain 4.5 mm
  holes per square let it be screwed (pan-head / washer-head screws only) to a jig board as a fixed corner fixture.
  Why print: passes (b) worth the cost and (c) setting aid reused on every glue-up: bought clamping squares cost
  about USD 7-15 a pair (woodcraft.com, looked up Dec 2026: WoodRiver 3 in 4-pack 13.99, 4 in 4-pack 17.99,
  Milescraft 8 in pair 14.99) against under 1 EUR of filament for this pair, and DIY shops rarely stock them.
Environment: indoor workshop, room temperature, clamp pressure for hours -> PETG (docs/materials.md "indoor,
  tougher"; less creep under a clamp than PLA, not brittle when dropped). Glue: tape or wax the square where
  squeeze-out can reach it (PVA usually peels off PETG, PU glue bonds to it).
Loads: POSITIONING ONLY. Clamp 100-300 N static through a leg onto the board (pure compression of the 12 mm
  rim, backed by the board). Racking force from the boards: rated ~50 N at a leg tip while the other leg is
  clamped along its length. Hand estimate: brace force = racking * sqrt(2) on a 9 x 12 mm sparse-infill section
  (~43 mm2 effective) -> ~1.6 MPa and ~0.15 mm tip deflection at 50 N (~0.5 mm at 150 N: it will not pull a
  badly racked carcass square, use a diagonal clamp for that). Brace buckling >= ~480 N pinned -> SF >= 6 at 50 N.
  META force= is NOT declared: the audit's strength check is a cantilever beam estimate (it treats the far leg
  tip as the only support and reported SF 0.3 for 150 N), which is not how a truss held along one leg works.
Mechanism: none (rigid truss). Printed flat: both reference faces are vertical walls, so the 90 deg angle is the
  printer's XY squareness; uniform XY shrinkage does not change it.

Dimensions:
  angle between the two reference faces 90 deg      MEASURED (definition of the tool; verify with flip test)
  hypotenuse to either leg 45 deg                   MEASURED (geometry)
  screw hole 4.5 for 4 mm wood / chipboard screw    MEASURED (standard clearance hole)
  LEG 100, RIM 12, BRACE 9, THICK 12, TIP 8,
  RELIEF 5, WIN_R 3                                 MEASURED (free design choices: nothing mates with them)
  clamp jaw that must reach through the window      UNVERIFIED, but NOT a mating fit (no gauge needed):
                                                    window legs ~71 mm; two clamps fit at once if each jaw
                                                    is <= ~40 mm wide and <= ~15 mm deep (hand clamps: 20-40)
Assumptions: clamps have jaws within the envelope above (wider jaws: one clamp per square, or clamp over the
  top); the printer is square in XY (H2C factory calibration) - the flip test below proves it for this print.
Risks: (1) printer XY skew makes both squares wrong the same way -> flip test before first use; if it fails the
  cause is the printer (run its skew calibration and reprint), not the model. To risk only 19 g, delete one
  square from the plate and print one first. (2) Z-seam bump, elephant foot or a bowed leg holds the square off
  the board -> 0.4 mm chamfer on all face edges; fingernail + straightedge test; scrape any bump flat.
  (3) cranked-down clamp (> ~500 N) dents the 12 mm rim, and racking above ~50 N flexes it out of tolerance ->
  hand-tight only; the square positions, the clamp across the joint presses. (4) glue bonds square to work ->
  corner relief keeps it out of the corner glue line; tape or wax it. (5) a countersunk screw head wedges in the
  plain hole and splits the rim -> pan-head / washer-head screws only.
Accept:
  1. Flip test: butt one leg against a straight board edge, pencil a line along the other leg, flip the square
     over and repeat on the same spot: the two lines diverge <= 0.3 mm over 100 mm (i.e. error <= 0.15 mm).
  2. Stack the two squares, one of them flipped over, legs against a straight edge: free legs flush within 0.2 mm.
  3. Lies flat without rocking; no bump under a fingernail and no light gap > 0.1 mm under a straightedge on
     each of the four reference faces.
  4. Two hand clamps fit through one window at the same time; two 18 mm boards clamped hand-tight read square
     against a try square while still clamped.
  5. A 4 mm pan-head chipboard screw passes through each hole freely and the square releases without marks.
"""

from math import sqrt

from build123d import *

from cadlib import *

# Parameters (mm)
LEG = 100.0      # outside length of each reference face, from the theoretical corner
RIM = 12.0       # width of each leg (clamp is pressed across this)
BRACE = 9.0      # width of the diagonal brace, measured square to it
THICK = 12.0     # thickness = seat width for the clamp jaw
TIP = 8.0        # blunt flat at each leg end
RELIEF = 5.0     # corner cut-off that clears glue squeeze-out / un-eased board corners
WIN_R = 3.0      # window corner radius
SCREW_D = 4.5    # plain clearance hole for a 4 mm wood screw
EDGE_CH = 0.4    # chamfer on all top and bottom edges (elephant foot, burr clearance)
PAIR_GAP = 5.0   # bed spacing between the two squares (hypotenuse to hypotenuse)

# Coordinates = in-use orientation (lying flat in the corner), Z up, mm.
META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],  # see docstring "Loads": beam estimate does not apply to a braced triangle; hand calc there
    print_orientation=(0, 0, 0),  # flat: reference faces are vertical walls, loads run along the layers
    supports="off",
    brim="auto",
)


def _square() -> Part:
    s = LEG + TIP                                  # x + y = s is the outer hypotenuse
    outer = Polygon((RELIEF, 0), (LEG, 0), (LEG, TIP), (TIP, LEG), (0, LEG), (0, RELIEF), align=None)
    si = s - BRACE * sqrt(2)                       # x + y = si is the inner face of the brace
    a = RIM + WIN_R
    b = si - WIN_R * sqrt(2) - a
    window = offset(Polygon((a, a), (b, a), (a, b), align=None), WIN_R)
    part = extrude(Plane.XY * (outer - window), THICK)
    part = chamfer(part.edges().group_by(Axis.Z)[0], EDGE_CH)
    part = chamfer(part.edges().group_by(Axis.Z)[-1], EDGE_CH)
    hole = Cylinder(hole_d(SCREW_D) / 2, THICK + 2, align=(Align.CENTER, Align.CENTER, Align.MIN))
    for x, y in ((LEG / 2, RIM / 2), (RIM / 2, LEG / 2)):
        part -= Pos(x, y, -1) * hole
    return part


def build() -> list:
    """Two identical squares nested hypotenuse to hypotenuse (printed together, not an assembly)."""
    d = LEG + TIP + PAIR_GAP / sqrt(2)
    return [_square(), Pos(d, d, 0) * Rot(0, 0, 180) * _square()]
