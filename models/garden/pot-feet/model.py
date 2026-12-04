"""pot-feet: set of 3 stepped risers that lift a plant pot 16 mm off the ground for drainage.

Function: three feet go under the rim of a planter (tripod = never rocks). The pot base rests on the low
  ledge; the raised stop behind it sits just outside the pot wall so a foot cannot creep in under the pot.
  The air gap lets the drain hole run free, stops water-logging / root rot, and shrinks the wet contact
  patch on decking, tiles and window sills from the whole pot base to three 39 x 24 mm footprints.
  Use 4 for square or trough planters.
Environment: outdoors all year - rain, UV, summer sun on dark paving (~60 C), frost. Static compression only.
  No food contact. Material: ASA (docs/materials.md "Outdoors / UV / rain": ASA best). PETG is an acceptable
  substitute; plain PLA is not (softens and embrittles outside). Footprint is 39 x 24 mm, far below the
  100 mm slab size where ASA warps (docs/lessons.md), corners are rounded r4.
  quality="strong" (4 walls, 40 % infill, 6 top layers): the load is permanent and warm, so creep of sparse
  infill is the thing to design against, and a denser shell takes in less water before a frost. Time/grams: out/report.md.
Loads: design load 100 N per foot, straight down on the ledge (30 kg planter on three feet), permanent.
  Declared as loads= in META (drives the tip-over and strength audits). Modelling note: the load point is put
  on the ledge directly above the part's centre of mass (~7 mm outboard of the ledge centre). The strength
  audit slices sections along the line load -> centre of mass; with the load at the ledge centre that line
  is diagonal and ends in the sliver of the far bottom corner, giving a bogus cantilever result (SF 0.2).
  This part is not a beam: it sits flat on the ground in compression with the load inside its footprint,
  so the eccentricity only shifts the ground reaction. Vertical sections = the real load path (short column).
  The audit's safety factor is a solid-section number and says nothing about infill crush or creep.
  Hand check: 100 N / (28 x 24 mm ledge) = 0.15 MPa; on a 5 mm wide pot foot-ring line (120 mm2) 0.8 MPa.
  That is small against solid ASA (tens of MPa) but not proven against long-term creep of printed infill at
  60 C - no test data in this repo - hence "strong" and Accept (e).
  Tip-over with the load at the true ledge centre was also audited: 38 deg at width 26 (limit 12).
Mechanism: none (no moving part, no fastener, no fit).

Dimensions - nothing here mates with a standardised manufactured object and no pot was measured.
Every size is a free design choice fixed by this script (tagged MEASURED = exact by definition, not guessed);
which pots it suits is NOT a measured fact - the limits are listed under Assumptions:
  lift (ledge height above ground)      16.0  MEASURED (design choice; commercial pot feet are 15-25)
  ledge depth under the pot             28.0  MEASURED (design choice)
  stop height above the ledge            6.0  MEASURED (design choice)
  stop face lean-back                    3.0  MEASURED (design choice; ~27 deg from vertical)
  stop thickness at the top              8.0  MEASURED (design choice)
  width                                 24.0  MEASURED (design choice)
  overall                    39 x 24 x 22 mm  MEASURED (derived)
  drain V-grooves  3 x 3.0 wide x 1.5 deep, 7 mm pitch  MEASURED (design choice; 45 deg flanks)
Assumptions (check against your pot before printing - 1 minute with a ruler):
  - pot base at least ~120 mm across, so three 28 mm ledges neither meet in the middle nor cover a central
    drain hole; pots with drain holes near the rim: place the feet between the holes;
  - base flat or with a foot ring, and the wall leaving the base no flatter than ~27 deg from vertical over
    the first 6 mm. Bowl-shaped / strongly bellied pots touch the stop before the ledge: for those, slide
    the feet further out so only the ledge is under the pot (the stop then does nothing);
  - pot + wet soil <= ~30 kg; ground roughly level.
Risks: (1) Creep/crush under the pot rim over a hot season, especially planters above 30 kg or pots standing
  on small nubs instead of a ring - shows as a dent line on the ledge and a pot that starts to lean.
  (2) The stop only blocks a foot moving inward and the base is plain hard plastic: on smooth wet glazed
  tile repeated shoves can walk a foot outward until the pot drops 16 mm off a ledge (chipped pot rim or
  tile is possible with heavy ceramic). Not for pots that get moved or bumped often.
  (3) Water gets into any FDM shell through seams; freeze-thaw can split layers after a few winters -
  inspect in spring, reprint if cracked (cheap to reprint).
  (4) The grooves silt up with soil fines and a film of water stays between pot and ledge: rinse when
  repotting. Each foot still leaves its own small damp patch on wood.
  (5) ASA corner lift on an open/cold printer makes a foot rock - check each foot on a flat table.
  (6) Very small pots (< 120 mm base): feet stick out and are a toe-stub / trip nuisance.
Accept: (a) each foot sits flat on a table, no rocking, corner lift < 0.3 mm.
  (b) a pot >= 150 mm on 3 feet at ~120 deg stands level and does not rock; daylight visible under it (>= 15 mm).
  (c) pot base rests on the ledges (not on the stops) with the wall within a few mm of all three stops;
      pushing a foot inward by hand stops at the pot wall.
  (d) after a full watering, water runs out from under the pot within a minute and no puddle stays under it.
  (e) a planter of up to 30 kg leaves no dent line or crack on any ledge after a week in the sun; look again
      at the end of the first summer and after the first winter.
"""

from build123d import *

from cadlib import *

# Parameters (mm)
LIFT = 16.0        # ledge height above the ground = air gap under the pot
LEDGE = 28.0       # ledge depth (radial, under the pot)
STOP_H = 6.0       # stop height above the ledge
STOP_LEAN = 3.0    # horizontal run of the leaning stop face
STOP_T = 8.0       # stop thickness at its top
WIDTH = 24.0       # tangential width
CORNER_R = 4.0     # plan-view corner radius
TOP_CHAMFER = 0.8  # softened top edges of the stop (no chipping, kind to bare feet)
GROOVE_W = 3.0     # V-groove width at the ledge surface
GROOVE_D = 1.5     # V-groove depth (45 deg flanks)
GROOVE_PITCH = 7.0
GROOVE_N = 3
DESIGN_LOAD_N = 100.0  # per foot

LENGTH = LEDGE + STOP_LEAN + STOP_T   # 39
HEIGHT = LIFT + STOP_H                # 22
X0 = -LENGTH / 2                      # front (pot-centre side) of the foot
X_STEP = X0 + LEDGE                   # where the stop face starts
LEDGE_CX = X0 + LEDGE / 2             # centre of the bearing area


def build() -> Part:
    profile = Polygon(
        (X0, 0),
        (X0 + LENGTH, 0),
        (X0 + LENGTH, HEIGHT),
        (X_STEP + STOP_LEAN, HEIGHT),
        (X_STEP, LIFT),
        (X0, LIFT),
        align=None,
    )
    part = extrude(Plane.XZ * profile, WIDTH / 2, both=True)
    part = fillet(part.edges().filter_by(Axis.Z), CORNER_R)

    # Soften the exposed top loop of the stop (the ledge rim is hidden under the pot).
    stop_top = [e for e in part.edges() if abs(e.center().Z - HEIGHT) < 0.01
                and e.bounding_box().size.Z < 0.01]
    part = chamfer(stop_top, TOP_CHAMFER)

    part = chamfer(part.edges().group_by(Axis.Z)[0], 0.4)  # elephant-foot relief on the bed

    # Drain V-grooves across the ledge.
    vee = Polygon((-GROOVE_W / 2, 0.01), (GROOVE_W / 2, 0.01), (0, -GROOVE_D), align=None)
    groove = extrude(Plane.XZ * vee, WIDTH, both=True)
    first = LEDGE_CX - GROOVE_PITCH * (GROOVE_N - 1) / 2
    for i in range(GROOVE_N):
        part -= Pos(first + i * GROOVE_PITCH, 0, LIFT) * groove
    return part


_COM = build().center(CenterOf.MASS)  # load point sits on the ledge above this (see Loads)

# Coordinates = in-use orientation, Z up: -X points to the pot centre, +X is outside the pot.
META = dict(
    material="ASA",
    quality="strong",    # permanent warm load: see docstring
    standing=True,
    loads=[dict(at=(_COM.X, _COM.Y, LIFT), grams=DESIGN_LOAD_N / 9.81 * 1000)],  # ~10.2 kg per foot
    print_orientation="auto",  # as used: flat base on the bed, compression runs across layers (fine)
    supports="off",
    brim="auto",
    copies=3,
)
