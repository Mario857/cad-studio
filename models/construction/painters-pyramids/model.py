"""painters-pyramids: set of 6 nesting point-contact stand-offs for painting / varnishing / oiling workpieces.

Function: stand a door, shelf, board or small part on 4+ cone tips so both the face and the edges can be
  coated in one session, drips fall clear of the bench, and the wet underside touches only Ø2.4 mm points.
  Two diagonal holes let a cone be screwed to a scrap batten (fixed drying rack, or tips that cannot skid).
  The 6 cones nest into one 52 mm tall stack for the drawer.
  Why print: passes (b) worth the cost - bought painter's pyramids are roughly EUR 8-12 per 10-pack
  (estimate, not looked up) against well under EUR 1 of filament for this set; also (c)-like: printed once,
  reused for every finishing job. Bought ones do not nest this flat and rarely have screw-down holes.
Environment: indoor workshop, room temperature, wet with water-based paint, oil, PU varnish, white spirit.
  Material PETG (docs/materials.md "indoor, tougher"): tip dents instead of chipping, cured finish pops off,
  tolerates white spirit / alcohol. NOT for acetone, nitro thinner or 2K lacquer solvents (soften PETG).
Loads: static compression, straight down on the tip. Rated 3 kg per cone (30 N, declared in META).
  A rigid panel sits on ~3 points whatever the count, so plan with half the cones: 4 cones -> 6 kg,
  6 cones -> 9 kg (flexible sheet goods share better); a heavy door needs a second set (8+). No cycling, no side load except when dragging the work.
Mechanism: none (docs/mechanisms.md not needed) - hollow cone shell on a square foot, free-standing.

Dimensions (no mating dimension with any measured object; all are free design choices unless tagged):
  cone base Ø34, height 32, half-angle ~27 deg (prints as a self-supporting shell)   DESIGN
  cone wall 1.3 normal to surface (1.45 in the layer plane), top 4 mm solid                                      DESIGN
  tip flat Ø2.4 -> 4.5 mm2 contact, 6.6 MPa at the 30 N rating (SF ~3.3 vs 22 MPa across layers)                         DESIGN
  foot 40 x 40 x 1.6, corner radius 3 (does not roll, packs in a grid)                DESIGN
  2 screw holes Ø3.6 + 0.8 x 45 deg countersink, one diagonal, 3.0-3.5 mm chipboard screws  MEASURED (standard screw size, non-critical)
  nesting pitch 4.0 (lower tip seats on the upper's solid top): 6 cones stack to 32 + 5 x 4 = 52 mm;
    wall-to-wall gap when nested ~0.5 normal, bore lip chamfered 0.4 against elephant foot   DESIGN DESIGN
Assumptions: 6 pieces is one useful set (4 under a panel + 2 spare / mid-span, keeps the print under 1 h; META copies); 32 mm lift is enough to brush edges
  and get fingers under a panel (commercial ones are ~50 mm; height is a one-line edit, H).
Risks:
  1. Tip marks: a Ø2.4 point at the full 3 kg (6.6 MPa, double on an uneven panel) can dent softwood and
     prints into soft, uncured film -> use on the back / hidden face, coat the show face last; user sees a
     pin dimple if overloaded. More cones = less mark; softwood stays dent-free to ~1 kg per cone (estimate).
  2. Tip blunts or mushrooms under > 3 kg per cone or a dropped panel -> still usable, just a bigger dot.
  3. Skids on a smooth bench when the work is pushed sideways (light part, hard foot) -> screw it down
     through the foot holes or put it on a rubber mat; cones can also topple if the work is dragged.
  4. The last layers are Ø2.4-3 mm islands: PETG strings / a nub on the tip, tip heights can differ a few
     0.1 mm -> print the full plate of 6 (layer cooling time), dress tips with one stroke on sandpaper.
     Screw heads: stop at contact, the 1.6 mm foot cracks if a countersunk head is driven hard.
  5. Strong solvents (acetone, nitro, 2K) soften the tip and can glue it to the work -> water/oil/PU only.
  6. Nested cones may stick if packed away with wet finish on them -> let them dry before stacking.
Accept:
  - All 6 stand flat, do not rock, are equal in height within 0.3 mm, and nest into a stack about 52 mm
    tall that falls apart when lifted by the top cone.
  - 4 cones carry a 6 kg rigid board for 24 h with no visible tip flattening (tip flat still <= ~3 mm).
  - A 3.5 mm chipboard screw passes through a foot hole and the head clamps the foot without cracking it.
  - A planed softwood offcut rested (not dropped) on 4 tips under its own weight shows no dent after an hour.
  - Dried water-based varnish flakes off the cone surface with a fingernail.
"""

import math

from build123d import *

from cadlib import *

# Parameters
H = 32.0             # total height, bed to tip
BASE_D = 34.0        # cone outer diameter at z=0
TIP_D = 2.4          # flat on the tip (contact point)
WALL = 1.3           # cone shell thickness, measured normal to the surface
TIP_SOLID = 4.0      # solid height below the tip (= nesting pitch)
LIP_CH = 0.4         # chamfer on the bore lip at the bed (elephant foot would eat the nesting gap)
CSK = 0.8            # countersink depth on the screw holes (45 deg)
FOOT = 40.0          # square foot side
FOOT_T = 1.6         # foot thickness
FOOT_R = 3.0         # foot corner radius
SCREW_D = 3.6        # through hole for 3.0-3.5 mm chipboard screws
SCREW_XY = 15.4      # hole offset from centre on both axes (one diagonal)
RATED_N = 30.0       # rated load per cone (3 kg)

# Coordinates = in-use orientation = print orientation: foot on z=0, tip up.
META = dict(
    material="PETG",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, H), grams=3000)],
    force=[dict(at=(0, 0, H), newtons=RATED_N, dir=(0, 0, -1))],
    print_orientation=(0, 0, 0),   # tip up: self-supporting shell, load in compression across layers
    supports="off",
    brim="off",
    copies=6,
)


def build() -> Part:
    r_base, r_tip = BASE_D / 2, TIP_D / 2
    # radial thickness of a wall that is WALL thick normal to the cone surface
    k = WALL / math.cos(math.atan((r_base - r_tip) / H))
    z_in = H - TIP_SOLID
    r_in_top = r_base - (r_base - r_tip) * z_in / H - k

    outer = revolve(Plane.XZ * Polygon((0, 0), (r_base, 0), (r_tip, H), (0, H), align=None), Axis.Z, 360)
    inner = revolve(
        Plane.XZ * Polygon((0, -1), (r_base - k + (r_base - r_tip) / H, -1), (r_in_top, z_in), (0, z_in), align=None),
        Axis.Z, 360,
    )
    foot = rounded_box(FOOT, FOOT, FOOT_T, radius=FOOT_R, bottom_chamfer=0.4)
    r_bore = r_base - k
    lip = revolve(
        Plane.XZ * Polygon((0, -1), (r_bore + LIP_CH, -1), (r_bore + LIP_CH, 0),
                           (r_bore - LIP_CH * (r_base - r_tip) / H, LIP_CH), (0, LIP_CH), align=None),
        Axis.Z, 360,
    )
    part = foot + outer - inner - lip
    hole = Pos(0, 0, -1) * Cylinder(SCREW_D / 2, FOOT_T + 2, align=ON_BED)
    hole += Pos(0, 0, FOOT_T - CSK) * Cone(SCREW_D / 2, SCREW_D / 2 + CSK + 0.2, CSK + 0.2, align=ON_BED)
    for s in (1, -1):
        part -= Pos(s * SCREW_XY, s * SCREW_XY, 0) * hole
    return part
