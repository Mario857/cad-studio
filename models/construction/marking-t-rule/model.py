"""marking-t-rule: T-square marking rule with a pencil hole at every millimetre from 5 to 150 mm.

Function: hook the fence over the edge of a board, tile or sheet, put a pencil tip in the hole for the
  distance you want and (a) dot it, or (b) slide the whole rule along the edge to draw a line parallel
  to that edge. The blade edges are square to the fence, so it also works as a small try square.
  Reading: the engraved number (cm) sits on the first hole row; that row carries 5, 10, 15 ... mm
  (a short engraved tick marks every x5 column between the numbers).
  Each following row is +1 mm (row digits 0-4 on the fence). Example: "7" column, row 3 = 73 mm.
  Why print: passes (b) worth the cost - bought equivalents (Incra-style precision T-rule with 1 mm
  marking holes) retail at roughly 10-30 EUR against about 0.5 EUR of filament; a tape + pencil cannot
  draw the parallel line in one stroke.
Environment: indoor workshop / building site, dry, hand tool, no heat, no food contact.
  Material PETG (docs/materials.md "indoor, tougher, mild heat"): survives a drop and a warm car better
  than PLA; stringing is irrelevant here. No mechanism, one piece.
Loads: none in use (blade lies on the workpiece). Handling: ~3 N on the blade tip when it is picked up
  by the fence or pressed down past an edge -> declared as `force`.

Dimensions:
  pencil lead diameters 0.5 / 0.7 / 0.9 mm          MEASURED (ISO 9177-2 lead sizes; 0.9 is the largest that
                                                     must pass the throat)
  THROAT_D 1.4                                      clearance hole for those leads, non-critical: works
                                                     printed anywhere from ~1.0 to 1.6 (a sharpened wooden
                                                     pencil marks through any of them); no product dimension
  hole pitch 1.0 mm, distances from fence face      MEASURED (definition of the scale)
  cone 30 deg half angle, 1.8 deep, top dia ~3.5    no mating dimension: funnel that guides the tip in; thin
                                                     0.5 mm sleeves drop into the throat (play ~+-0.15), thicker
                                                     sleeves and wooden pencils seat in the funnel
  BLADE 158 x 36 x 2.6, FENCE 12 x 72, LIP_H 6        free design choices (no mating part)
Assumptions (correctable one-liners): 150 mm range is enough; lip 6 mm so it still hooks an 8 mm tile
  without touching the bench; cm numbers, not inch; right- or left-hand use is symmetric.
Risks:
  1. Scale error: PETG shrink is proportional (0.1-0.3 % = up to ~0.45 mm at 150) and outer-wall growth
     adds a constant ~0.1. Found by the first Accept test; fix = SCALE_COMP (proportional, e.g. 1.002)
     and FENCE_COMP (constant), or ./cad calibrate. Uncorrected it is still a pencil-line-accurate tool.
  2. Throat holes print undersize/stringy and a 0.9 lead does not pass -> clear with a 1.2-1.5 mm drill
     by hand; 0.5 and 0.7 leads still pass. Found on first use.
  3. Blade snaps at the fence root if used as a lever (2.6 mm PETG, ~10 N at the tip; the strength line
     ignores the perforation, so holes start at 5 mm to keep the root solid) or the engraved numbers on
     the bed face come out faint on a textured plate (rub pencil/paint in to read them).
  4. Review notes kept as risks: pencil play in the throat adds ~+-0.15 mm; a 0.9 mm pencil needs ~1 mm
     of lead out; blobs around the throats on the work face (print top) or a warm car can lift the blade
     off the work (scrape flat with a blade); row digits are only on the fence, so count rows from the
     number lane (nearest row = +0).
  5. Cosmetic, known: the ~5 mm digits leave only ~0.3 mm between the row digits on the fence and ~0.5 mm
     to the blade edge, so neighbouring recesses may merge at their tips. If that hurts legibility set
     TEXT_SIZE = 6.0 (4.3 mm digits) and re-run ./cad check.
Accept:
  - Dots made through holes 10, 50, 100 and 150 measure 10/50/100/150 mm from the edge within +-0.3 up to
    50 and +-0.5 at 100/150 (steel rule); if not, set SCALE_COMP / FENCE_COMP and reprint once.
  - A 0.5 mm and a 0.7 mm mechanical pencil lead and a sharpened wooden pencil all mark through any hole.
  - Sliding the rule along a straight edge with the pencil in hole 50 draws one continuous line that is
    50 mm +-0.3 from the edge at both ends.
  - A line drawn along the blade edge is square to the board edge (flip test: flipped line coincides
    within 0.5 mm over 150 mm).
  - All 15 numbers, the x5 ticks and the 5 row digits are readable; no hole is blocked.
Print: top face (number side) down on the bed, fence lip up, no supports.
  WARN support (~2.5 cm2 with supports off) is accepted: it is only the ceilings of the 0.6 mm deep
  engraved digits and ticks on the bed face; each stroke is a < 1.5 mm bridge (limit 15 mm), supports would fuse in.
"""

import math

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Lip bottom at z=0, blade lies on the workpiece at z=LIP_H.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[dict(at=(158.0, 0.0, 8.6), newtons=3, dir=(0, 0, -1))],  # handling load on the blade tip
    print_orientation=(180, 0, 0),  # number side on the bed: flat, cones open downwards, zero supports
    supports="off",
    unsupported="0.6 mm deep digits on the bed face, strokes under 1.5 mm; supports would fuse in",
    brim="off",
)

# Parameters
BLADE_L = 158.0       # from fence face (x=0) to blade tip
BLADE_W = 36.0
BLADE_T = 2.6
FENCE_T = 12.0        # fence thickness along x (x = -FENCE_T .. 0)
FENCE_W = 72.0
LIP_H = 6.0           # fence lip below the blade (hooks the workpiece edge)
FENCE_COMP = 0.0      # + moves every hole away from the fence (constant scale offset, see Risks 1)
SCALE_COMP = 1.000    # multiplies every hole distance (proportional shrink compensation, see Risks 1)

D_MIN = 5             # first hole distance, mm (root stays solid)
D_MAX = 150           # last hole distance, mm
ROWS = 5              # row r carries distances with d % 5 == r
ROW_PITCH = 5.5
ROW0_Y = -8.0
LANE_Y = -14.5        # centre line of the cm number lane

THROAT_D = 1.4        # passes 0.5/0.7/0.9 leads (ISO 9177-2)
CONE_H = 1.8
CONE_HALF_ANGLE = 30.0
TEXT_SIZE = 7.0       # font size -> ~5 mm tall digits
TEXT_DEPTH = 0.6
TICK_W = 0.8
TICK_L = 3.0
NOTCH = 1.0           # burr / corner relief at the fence-blade inside corner
CORNER_R = 3.0

TOP = LIP_H + BLADE_T


def _pencil_hole() -> Part:
    """Cutter pointing down from z=0: funnel then straight throat through the blade."""
    r0 = THROAT_D / 2
    r1 = r0 + CONE_H * math.tan(math.radians(CONE_HALF_ANGLE))
    prof = Polygon((0, 0.01), (r1, 0.01), (r1, 0), (r0, -CONE_H), (r0, -BLADE_T - 0.1), (0, -BLADE_T - 0.1),
                   align=None)
    return revolve(Plane.XZ * prof, Axis.Z, 360)


def _mark(text: str) -> Part:
    """Engraving solid for one number, glyph box centred on the origin in XY."""
    t = label(text, TEXT_SIZE, TEXT_DEPTH + 0.01)
    c = t.bounding_box().center()
    return Pos(-c.X, -c.Y, 0) * t


def build() -> Part:
    blade = Pos(BLADE_L / 2, 0, LIP_H) * Box(BLADE_L, BLADE_W, BLADE_T, align=ON_BED)
    fence = Pos(-FENCE_T / 2, 0, 0) * Box(FENCE_T, FENCE_W, TOP, align=ON_BED)
    part = blade + fence

    # Round the outer vertical corners (not the reference face x=0).
    outer = [e for e in part.edges().filter_by(Axis.Z)
             if e.center().X < -FENCE_T + 0.1 or e.center().X > BLADE_L - 0.1]
    part = fillet(outer, CORNER_R)
    # Elephant-foot chamfer on the bed face (= top face in use).
    part = chamfer(part.edges().group_by(Axis.Z)[-1], 0.4)

    # Relief notch at the inside corner so a burr or the printed corner radius cannot hold the fence off.
    tri = Polygon((0.01, LIP_H + 0.01), (-NOTCH, LIP_H + 0.01), (0.01, LIP_H - NOTCH), align=None)
    part -= extrude(Plane.XZ * tri, BLADE_W / 2 + 0.5, both=True)

    # Pencil holes: one per millimetre, five staggered rows.
    hole = _pencil_hole()
    cutters = [Pos(d * SCALE_COMP + FENCE_COMP, ROW0_Y + (d % ROWS) * ROW_PITCH, TOP) * hole
               for d in range(D_MIN, D_MAX + 1)]
    part -= cutters

    # Engraved scale: cm numbers above the first row, row digits (+mm) on the fence.
    marks = [Pos(10 * n * SCALE_COMP + FENCE_COMP, LANE_Y, TOP - TEXT_DEPTH) * _mark(str(n))
             for n in range(1, D_MAX // 10 + 1)]
    marks += [Pos(-FENCE_T / 2, ROW0_Y + r * ROW_PITCH, TOP - TEXT_DEPTH)
              * _mark(str(r)) for r in range(ROWS)]
    # Half-centimetre ticks between the numbers (x5 columns of the first row).
    marks += [Pos((10 * n + 5) * SCALE_COMP + FENCE_COMP, LANE_Y, TOP - TEXT_DEPTH)
              * Box(TICK_W, TICK_L, TEXT_DEPTH + 0.01, align=ON_BED) for n in range(0, D_MAX // 10)]
    part -= marks
    return part
