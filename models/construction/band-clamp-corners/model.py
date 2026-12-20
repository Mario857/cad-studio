"""band-clamp-corners: set of 4 corner jaws that turn any 25 mm ratchet / cam strap into a frame band clamp.

Function: glue-up aid for picture frames, mitred boxes, drawers and small carcasses. One jaw goes on each
  outside corner, one strap runs around all four in the lipped channel; tightening the strap pulls every
  joint closed at once with equal pressure. An 8 mm ledge under the work lifts the frame so the strap pull
  (centre line 18 mm above the bench) lands inside the thickness of the stock instead of above it, and
  squeeze-out stays off the bench. A relief bore at the inside corner clears sharp mitre tips and lets glue
  escape; a 1 x 1 mm groove where ledge meets face lets the lower arris of the work seat past any blob.
  Why print: passes (b) worth the cost, and partly (a): a 4-corner band clamp costs roughly 10-25 EUR
  (estimate, not looked up) and the corner jaws alone are rarely sold separately, while most households
  already own a 25 mm ratchet strap; the four jaws are well under 1 EUR of filament.
Environment: indoor workshop, room temperature, PVA wood glue, short clamping periods (30-60 min).
Material: PETG - tough in compression, does not creep like PLA under a strap left on for an hour, and cured
  PVA peels off it. No snap or flexing feature, so no mechanism row applies (plain compression block).
Loads: static. Design strap tension 300 N (firm hand pull, not a fully cranked ratchet) -> resultant about
  425 N on the outer radius, pushing the jaw diagonally into the work corner (declared in META force); the
  work pushes back with 300 N on each leg. Fully seated this is pure compression (about 1 MPa).
  Worst case is a work corner slightly under 90 deg that touches only the leg ends: each leg is then a
  20 mm cantilever and the corner section behind the relief bore (11.9 mm thick x 36 high) sees about
  6.3 Nm -> 7 MPa as a solid section, about 18 MPa in the 2-wall skins as actually printed (SF about 2.5
  vs 45 MPa along layers; the jaw cracks at roughly 750 N strap tension in that worst case). Legs are kept
  short (20 mm) and the wall thick (15 mm) for exactly this case. Printed upright (as modelled) so every
  load path runs along the layers.
  Check WARN strength (SF about 1.6, target 3) is accepted: the rough beam estimate takes the jaw as a free
  beam along its diagonal and peaks where its slices only graze the rounded leg ends (the reported peak sits
  1.4 mm inside the leg ends and moved with them when LEG changed), a section that carries no load in use
  because the legs are backed by the work. The hand numbers above are the real margins.

Dimensions (mm):
  strap width 25                 MEASURED (standard 25 mm / 1 in lashing webbing; channel is 27, non-critical:
                                 narrower straps and cord also work)
  channel width 27, depth 3.0    MEASURED (free design choice, mates only with the strap above)
  inside angle 90 deg            MEASURED (definition of the task)
  leg length 20, wall 15         MEASURED (free design choice, no mate; wall 12 at the channel floor)
  outer corner radius 8          MEASURED (free design choice; strap bends over r 5 at the channel floor)
  height 36 (1.5 lip + 3 chamfer + 27 channel + 3 chamfer + 1.5 lip)   MEASURED (derived)
  ledge 14 x 14 triangle, 8 high MEASURED (free design choice; work sits at 8 mm, strap centre at 18 mm)
  relief bore dia 6, seat groove 1 x 1   MEASURED (free design choice)
Assumptions: user owns a 25 mm strap (ratchet or cam buckle); its webbing is under 3 mm thick so it sits
  below the lips (not critical: tension keeps a thicker strap in the channel anyway); hooks, buckle and
  stitched ends are kept on a straight run between two jaws, never on a jaw. Stock is 12 mm or thicker
  (best 15-30 mm, exactly centred at 20 mm); thinner stock must be packed up on the ledges.
Risks: (1) printer XY skew makes the inside angle not exactly 90 deg -> mitres open on one side; found by
  holding a try square in the jaw (Accept 4). (2) a ratchet can exceed 1 kN: over-tightening bruises soft
  wood at the leg ends or, on a corner under 90 deg, cracks the jaw through the relief bore -> tighten only
  until the joints close (300 N is plenty for PVA). (3) stock thinner than 12 mm sits below the strap
  centre line and the jaws lean in. (4) PU or epoxy glue bonds to PETG -> put packing tape on the inner
  faces for those glues. (5) four loose jaws shift while the strap is still slack -> snug the strap by hand,
  seat each jaw, then tension. Cautious first print: delete three copies in the slicer and try one jaw
  (about 12 min) on a strap before printing the set.
Accept:
  1. A 25 mm strap lies flat in the channel of all four jaws and does not ride over a lip when tensioned.
  2. A frame of 12 mm or thicker stock rests on the four ledges without rocking on a flat bench.
  3. Tightened by hand, each jaw sits on both faces of its corner with no visible gap and does not lean.
  4. A try square held in the jaw shows no light gap on either inner face (90 deg), before and after loading.
  5. After a PVA glue-up the cured squeeze-out releases from the jaw by hand, jaw undamaged.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Work corner at the origin, work occupies x >= 0, y >= 0.
META = dict(
    material="PETG",
    quality="standard",
    standing=True,             # stands on the bench while the strap is threaded
    loads=[],
    # applied load = strap resultant on the channel floor at the corner; the work's reactions on the legs
    # are supports, not loads (declaring them as loads makes the beam estimate treat the leg ends as free)
    force=[dict(at=(-10.5, -10.5, 18.0), newtons=425, dir=(0.707, 0.707, 0.0))],
    print_orientation=(0, 0, 0),  # upright: strap load runs along the layers
    supports="off",
    brim="auto",
    copies=4,
)

# Parameters
STRAP_W = 25.0       # MEASURED standard webbing width
STRAP_CLEAR = 2.0    # total side play of the strap in the channel
CH_DEPTH = 3.0       # channel depth = lip height; lip flanks are 45 deg (no supports)
LIP_H = 1.5          # flat part of each lip
LEG = 20.0           # inner face length of each leg (short: limits the worst-case lever)
WALL = 15.0          # leg thickness at the lips
CORNER_R = 8.0       # outer corner radius at the lips
TIP_R = 1.5          # rounding of the leg ends (no dents in the work)
LEDGE = 14.0         # ledge triangle leg length
LEDGE_H = 8.0        # ledge height: lifts the work so the strap centre line falls inside the stock
RELIEF_R = 3.0       # relief bore radius at the inside corner
GROOVE = 1.0         # seat groove where ledge meets inner face
FOOT = 0.4           # bed chamfer

CH_W = STRAP_W + STRAP_CLEAR
Z1 = LIP_H
Z2 = Z1 + CH_DEPTH
Z3 = Z2 + CH_W
Z4 = Z3 + CH_DEPTH
HEIGHT = Z4 + LIP_H


def _profile(wall: float, radius: float):
    """L section; inner faces on the +X and +Y axes, outer corner rounded, leg ends rounded."""
    sk = Polygon((-wall, -wall), (LEG, -wall), (LEG, 0), (0, 0), (0, LEG), (-wall, LEG), align=None)
    outer = [v for v in sk.vertices() if v.X < -wall + 0.01 and v.Y < -wall + 0.01]
    sk = fillet(outer, radius)
    tips = [v for v in sk.vertices() if v.X > LEG - 0.01 or v.Y > LEG - 0.01]
    return fillet(tips, TIP_R)


def build() -> Part:
    full = _profile(WALL, CORNER_R)
    core = _profile(WALL - CH_DEPTH, CORNER_R - CH_DEPTH)

    body = extrude(full, Z1)
    body += loft([Plane.XY.offset(Z1) * full, Plane.XY.offset(Z2) * core])
    body += Pos(0, 0, Z2) * extrude(core, CH_W)
    body += loft([Plane.XY.offset(Z3) * core, Plane.XY.offset(Z4) * full])
    body += Pos(0, 0, Z4) * extrude(full, LIP_H)

    body += extrude(Polygon((0, 0), (LEDGE, 0), (0, LEDGE), align=None), LEDGE_H)
    groove_z = LEDGE_H - GROOVE
    body -= Pos(0, 0, groove_z) * Box(LEDGE, GROOVE, GROOVE, align=(Align.MIN, Align.MIN, Align.MIN))
    body -= Pos(0, 0, groove_z) * Box(GROOVE, LEDGE, GROOVE, align=(Align.MIN, Align.MIN, Align.MIN))
    body -= Cylinder(RELIEF_R, HEIGHT, align=ON_BED)
    body = chamfer(body.edges().group_by(Axis.Z)[0], FOOT)
    return body
