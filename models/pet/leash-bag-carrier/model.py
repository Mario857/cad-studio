"""leash-bag-carrier: hands-free carrier plate that hangs on a dog leash and holds 2 tied waste bags.

Spec (brief):
  Function: on a walk, a tied (used) dog-waste bag is pushed sideways into one of two keyhole slots and
    hangs there until the next bin, so nobody carries it by hand. The plate hangs from the leash handle,
    a belt loop or a backpack by any split key ring, small carabiner or a loop of cord through the top eye.
  Environment: outdoors, rain, sun, knocks; no heat, no food contact -> PETG (docs/materials.md: outdoor
    row; tougher than PLA, small part so no warp concern). ASA is a drop-in upgrade for all-year UV.
  Loads: one full bag ~0.1-0.3 kg, swinging while walking -> design load 10 N per slot (dynamic, 3x),
    thousands of cycles, pulling down (-Z) on the bottom of the seat pocket. Load runs in the plate plane
    = along the layers when printed flat. Hand check (the audit's beam estimate is not at a real section):
    web between the pockets 9.5 x 4 mm, 20 N + 160 N.mm offset bending -> ~3 MPa; eye ligament
    2 x 7 x 4 mm at 20 N -> < 1 MPa; PETG along layers ~45 MPa.
  Mechanism: gravity + shape-locked keyhole slot (no moving / flexing parts). Each slot opens on a SIDE
    edge and runs 60 deg down-and-inward through a 3 mm throat into a 6.5 mm round seat pocket near the
    centre line. The bag neck (a soft film bundle) is pulled through the throat as a ribbon and then sits
    in the pocket: it has to be re-flattened and lifted up-and-out to leave. Knot behind the plate, bag
    in front. Seats are only 8 mm off the centre line, so with ONE bag the plate tilts ~10 deg and the
    slot still falls ~50 deg toward the seat.

Dimensions (no rigid mating part anywhere; plate values are free design choices, tagged for the spec gate):
  plate 54 x 64 x 4.0, corner radius 10              MEASURED (design choice, no mate)
  top eye dia 12.0, 7 mm of plate above it           MEASURED (design choice; clears any key ring / carabiner
                                                      wire up to ~8 mm / cord, nothing is a fit)
  seat pocket dia 6.5 at x = +-8, z = 12 (8.7 mm of plate below, 9.5 mm web between pockets)   MEASURED (design choice)
  slot 60 deg, 3.0 wide at the pocket (throat, ~3.3 after the lip rounding) -> 6.0 at the side edge   MEASURED (design choice)
  lower jaw tip radius 3, throat lips radius 1.5, all edges chamfered 1.0 (film must not be cut; also the
    elephant-foot chamfer on the bed face); leaves a 2 mm land   MEASURED (design choice)
  waste-bag neck: film 10-25 um, bundle ~6-10 mm2 solid, knot > 7 mm   UNVERIFIED (from memory, NOT a rigid
    fit: the film reshapes to pass the 3 mm throat and the 33 mm2 pocket is > 3x the bundle, so no single
    value is critical)
  The spec WARN for that one item is accepted on purpose: there is no rigid mate to gauge, and this
    14 min / 8 g print is already coupon-sized - it is its own fit test (try your bags: Accept 2 and 4).

Assumptions:
  - Bag neck as tagged above. Very thick bags may need a firmer tug through the throat.
  - User has a key ring, carabiner or a piece of cord to hang it (none is printed).
  - Printed flat (plate face on the bed), zero supports.

Risks:
  - Retention is unproven on a real bag (status draft): the bag may bounce out when running or when the
    plate lies flat on a slack leash, or the throat may be too tight / too loose for one-handed use.
    User sees the bag drop or fights the slot. Tune THROAT_W (3.0) and POCKET_D (6.5), one-line edits.
  - Slot edge cuts thin film if the print has a burr or stringing (PETG strings): user sees a torn bag
    (worst outcome). Mitigation: 1.0 chamfers on every edge, r 1.5 lips, r 3.25 seat; remove strings and
    rub both slots with a fingernail before first use.
  - Side mouths (~22 mm tall funnel on each edge) can catch a sleeve, cord or the leash webbing.
    Mitigation: narrow 54 mm plate, r 3 tips, chamfers. Not eliminated.
  - Top eye wears from a steel carabiner after long use: visible whitening long before failure. Sun (UV)
    slowly embrittles PETG over years -> reprint in ASA.
  - Review idea not done: make the two slots different (e.g. throat 3 / 4) on print 1 to get two data points.

Accept:
  1. Prints flat without supports; running a fingernail along both slots finds no sharp burr.
  2. A tied bag neck pulled into ONE slot drops into the round seat; with the plate hanging freely from
     the eye it tilts only slightly (~10 deg) and the bag stays through 20 hard swings and 10 shakes.
  3. Same with a 0.5 kg load (bag with a full 0.5 l bottle), 20 swings: no crack, no whitening, film not cut.
  4. The bag comes out one-handed by lifting it up and outward; it does not come out by pulling down.
  5. A split key ring or small carabiner passes through the top eye and swings freely.
"""

import math

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm: the plate hangs vertically in the XZ plane, thickness along Y.
# Parameters
WIDTH = 54.0            # X
HEIGHT = 64.0           # Z
THICK = 4.0             # Y
CORNER_R = 10.0
HOLE_D = 12.0           # hanging eye
HOLE_Z = 51.0           # eye centre height (7 mm ligament above)
SEAT_X = 8.0            # seat pocket centre (mirrored in X)
SEAT_Z = 12.0
POCKET_D = 6.5          # round seat the bag neck rests in
THROAT_W = 3.0          # slot width where it enters the pocket
MOUTH_W = 6.0           # slot width where its axis crosses the side edge
SLOT_ANGLE = 60.0       # slot axis above horizontal (rises toward the outer edge)
TIP_R = 3.0             # rounding of the convex jaw tips at the mouths
LIP_R = 1.5             # rounding of the throat lips (must stay > EDGE_CHAMFER)
EDGE_CHAMFER = 1.0

META = dict(
    material="PETG",
    quality="standard",
    standing=False,                                   # hangs from the eye
    loads=[dict(at=(SEAT_X, 0, SEAT_Z), grams=300),
           dict(at=(-SEAT_X, 0, SEAT_Z), grams=300)],
    force=[dict(at=(SEAT_X, 0, SEAT_Z), newtons=10, dir=(0, 0, -1)),
           dict(at=(-SEAT_X, 0, SEAT_Z), newtons=10, dir=(0, 0, -1))],
    print_orientation=(90, 0, 0),                     # flat on the bed: load runs along the layers
    supports="off",
    brim="auto",
)


def _slot_sketch(sign: float):
    """Tapered slot cutter (2D, x = model X, y = model Z) from the seat centre out past the side edge."""
    a = math.radians(SLOT_ANGLE)
    ax, az = math.cos(a), math.sin(a)                 # slot axis, pointing outward and up
    nx, nz = -az, ax                                  # normal to the axis
    run = (WIDTH / 2 - SEAT_X) / ax                   # axis length from the seat to the side edge
    over = run + 10.0                                 # cut well past the edge
    w_far = THROAT_W + (MOUTH_W - THROAT_W) * over / run
    px, pz = SEAT_X, SEAT_Z
    qx, qz = px + ax * over, pz + az * over
    pts = [
        (px + nx * THROAT_W / 2, pz + nz * THROAT_W / 2),
        (qx + nx * w_far / 2, qz + nz * w_far / 2),
        (qx - nx * w_far / 2, qz - nz * w_far / 2),
        (px - nx * THROAT_W / 2, pz - nz * THROAT_W / 2),
    ]
    return Polygon(*[(sign * x, z) for x, z in pts], align=None)


def _opened(sketch, r):
    """Morphological opening: rounds convex corners to radius r, leaves concave ones alone."""
    return offset(offset(sketch, -r), r)


def build() -> Part:
    outline = Pos(0, HEIGHT / 2) * RectangleRounded(WIDTH, HEIGHT, CORNER_R)
    outline = outline - _slot_sketch(+1) - _slot_sketch(-1)
    outline = _opened(outline, TIP_R)                 # jaw tips at the mouths
    for sign in (+1, -1):
        outline -= Pos(sign * SEAT_X, SEAT_Z) * Circle(POCKET_D / 2)
    outline = _opened(outline, LIP_R)                 # throat lips where slot meets pocket
    profile = outline - Pos(0, HOLE_Z) * Circle(HOLE_D / 2)

    plate = extrude(Plane.XY * profile, THICK)
    edges = plate.edges().group_by(Axis.Z)[0] + plate.edges().group_by(Axis.Z)[-1]
    plate = chamfer(edges, EDGE_CHAMFER)

    # stand it up: sketch y -> model Z, thickness centred on Y
    return Pos(0, THICK / 2, 0) * Rot(90, 0, 0) * plate
