"""pet-food-scoop: 100 ml dry-kibble measuring scoop with a 50 ml inner mark and a flat hang-up handle.

Function: portion dry pet food by volume so every feed is the same size. Level with the brim = 100 ml,
  level with the apex of the ring ridge inside the cup = 50 ml. Convert once to grams for your food:
  weigh one level scoop on a kitchen scale and note it on the bag (kibble is roughly 0.35-0.50 g/ml).
Environment: indoors, dry food only, hand-washed in lukewarm water, hangs on a hook or lives in the food bin.
Material: PETG (docs/materials.md "indoor, tougher, mild heat"): survives warm water and knocks, PLA would do
  but softens in a dishwasher/hot car. Food-contact row applies: DRY kibble only, no wet food, wash + dry.
Loads: static 100 ml kibble (~50 g) in the cup; dynamic ~5 N (assume 10 N worst case) on the front rim while
  digging into a bag, held at the handle -> bending at the handle root, thousands of cycles. Handle prints
  flat so the bending runs along the layers (lessons.md).
Mechanism: none (one rigid piece, no fits, no fasteners).

Dimensions (no mating dimension anywhere; every value is a free design choice or a definition):
  brim volume 100 ml               MEASURED (definition, 1 ml = 1000 mm3; cup height is solved from it)
  half mark volume 50 ml           MEASURED (definition; ridge apex height is solved from it)
  inner floor radius 26.0          MEASURED (design choice)
  wall draft 6 deg, wall 1.6, floor 2.0   MEASURED (design choice; kibble releases, wall prints solid)
  handle 90 x 20 x 7 beyond the cup   MEASURED (design choice)
  hang slot 6.5 x 11 along the handle  MEASURED (design choice; long enough for an upturned 4-5 mm hook)
  50 ml ridge 0.8 proud, flanks 45 deg above / ~41 deg below   MEASURED (design choice, prints unsupported)
  root gusset 22 x 22 x 4          MEASURED (design choice)
  Guessed or product-derived dimensions: none.
Assumptions: 100/50 ml is a useful portion step (cats ~50 ml, small/medium dogs 100-300 ml per feed);
  printed brim volume is within about +-3 % of nominal (layer lines, elephant foot), far tighter than
  kibble packing variation. The 50 ml ridge is a by-eye guide only (expect +-15 %): shake level, read the
  ridge at the wall. Brim-level is the accurate measure.
Trade-offs (deliberate): the handle lies on the bed at floor level, not at the rim, so the part prints with
  zero supports and the handle bends along its layers. Use it side-on like a trowel (dip, tilt, lift, shake
  level); pick it up by pinching the 20 mm handle sides. A rim-height handle would need supports or a
  45 deg cantilever loaded across layers.
Strength (honest numbers): the check's safety factor ~3 for 10 N is a SOLID-section beam clamped at the very
  handle tip. Sliced at "standard" the handle is a shell with sparse infill (~60 % of the solid section
  modulus), so the same case is nearer 2; with a real grip (first finger ~30 mm behind the cup) the arm is
  ~90 mm and it is back to ~4-5. The handle root / gusset-to-wall junction is NOT covered by that estimate;
  only the scoop test under Accept: proves it. Loose kibble only, do not lever compacted or frozen food.
Risks: (1) handle root cracks, or the 4 mm gusset tears the 1.6 mm cup wall where it ends (~z 29), if the
  scoop is used to lever compacted food or is stepped on -> seen as a white stress line there; (2) PETG stringing or blobs inside the cup trap food dust ->
  inspect and pick clean before first use; (3) used for wet food or left damp, layer lines hold bacteria ->
  dry kibble only, replace if it smells or stains; (4) hot dishwasher (> ~70 C) warps the rim -> hand wash;
  (5) floor-level handle annoys you in a deep bag (knuckles in the kibble) -> log it as tweak, a raised
  handle is the next variant; (6) half portions by the ridge vary by +-15 % -> weigh if it matters.
Accept:
  - Filled with water to the brim on a kitchen scale it holds 100 g +-4 g; to the ridge apex 50 g +-3 g.
    (slow weeping at the seam is not a fail: it is a dry-food scoop.)
  - After a wipe the inside of the cup is free of strings and blobs; the ridge is a clean continuous ring.
  - Stands flat and stable on a table, empty and full, without rocking.
  - Holding only the handle end, 20 firm scoops into a full kibble bag: no crack or whitening at the root.
  - Hangs on a 4-5 mm hook or nail by the handle slot and lifts off with one hand.
"""

import math

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Cup axis = Z at the origin, handle along +X on the bed.
META = dict(
    material="PETG",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 22), grams=55)],             # level 100 ml of dense kibble
    force=[dict(at=(-32, 0, 40), newtons=10, dir=(0, 0, -1))],  # front rim pushed down while digging
    print_orientation=(0, 0, 0),   # as modelled: floor + handle on the bed, bending along the layers
    supports="off",
    brim="auto",
)

# Parameters
VOLUME_ML = 100.0        # level with the brim
MARK_ML = 50.0           # level with the inner ridge apex
R_FLOOR = 26.0           # inner radius at the floor
DRAFT_DEG = 6.0          # wall leans outwards
WALL = 1.6               # horizontal wall thickness
FLOOR = 2.0
CORNER = 2.5             # 45 deg inner floor corner (no dust trap, easy to wipe)
RIDGE = 0.8              # inward height of the 50 ml ring ridge (upper flank 45 deg)
RIDGE_LOW = 1.05         # height of the ridge's lower (overhanging) flank -> ~41 deg from vertical
RIM_CHAMFER = 0.3
BED_CHAMFER = 0.4
HANDLE_L = 90.0          # beyond the cup's outer wall at the bed
HANDLE_W = 20.0
HANDLE_T = 7.0
HANDLE_R = 8.0           # plan corner radius of the handle end
HANG_W = 6.5             # hang slot width
HANG_L = 11.0            # hang slot length along the handle (room for an upturned hook)
HANG_INSET = 11.0        # slot centre from the handle end
RIB_L = 22.0
RIB_H = 22.0
RIB_T = 4.0
TEXT = "100/50 ml"
TEXT_SIZE = 7.0
TEXT_DEPTH = 0.6

_TAN = math.tan(math.radians(DRAFT_DEG))


def _ri(z: float) -> float:
    """Inner wall radius at height z (ignoring corner and ridge)."""
    return R_FLOOR + (z - FLOOR) * _TAN


def _inner_profile(z_mark: float, z_top: float) -> list[tuple[float, float]]:
    """Inner wall (r, z) points from the floor up; z is strictly increasing."""
    return [
        (R_FLOOR - CORNER, FLOOR),
        (_ri(FLOOR + CORNER), FLOOR + CORNER),
        (_ri(z_mark - RIDGE_LOW), z_mark - RIDGE_LOW),
        (_ri(z_mark) - RIDGE, z_mark),
        (_ri(z_mark + RIDGE), z_mark + RIDGE),
        (_ri(z_top), z_top),
    ]


def _volume(points: list[tuple[float, float]], z_max: float) -> float:
    """Volume (mm3) of the solid of revolution inside the profile, up to z_max (stack of frustums)."""
    total = 0.0
    for (r0, z0), (r1, z1) in zip(points, points[1:]):
        if z0 >= z_max:
            break
        if z1 > z_max:
            r1 = r0 + (r1 - r0) * (z_max - z0) / (z1 - z0)
            z1 = z_max
        total += math.pi / 3 * (z1 - z0) * (r0 * r0 + r0 * r1 + r1 * r1)
    return total


def _solve(fn, lo: float, hi: float, target: float) -> float:
    for _ in range(60):
        mid = (lo + hi) / 2
        if fn(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


# Ridge apex height for MARK_ML, then brim height for VOLUME_ML (both solved, not guessed).
Z_MARK = _solve(lambda z: _volume(_inner_profile(z, z + 50), z), FLOOR + CORNER + RIDGE_LOW, 80, MARK_ML * 1000)
Z_TOP = _solve(lambda z: _volume(_inner_profile(Z_MARK, z), z), Z_MARK + RIDGE, 120, VOLUME_ML * 1000)
RO_BED = R_FLOOR - FLOOR * _TAN + WALL      # outer radius at z=0
RO_TOP = _ri(Z_TOP) + WALL


def _revolved(points: list[tuple[float, float]]) -> Part:
    return revolve(Plane.XZ * Polygon(*points, align=None), Axis.Z, 360)


def build() -> Part:
    outer = _revolved([
        (0, 0),
        (RO_BED - BED_CHAMFER, 0),
        (RO_BED + BED_CHAMFER * _TAN, BED_CHAMFER),
        (RO_TOP - RIM_CHAMFER * _TAN, Z_TOP - RIM_CHAMFER),
        (RO_TOP - RIM_CHAMFER, Z_TOP),
        (0, Z_TOP),
    ])

    inner = _inner_profile(Z_MARK, Z_TOP)
    r_rim = inner[-1][0]
    cavity = _revolved(
        [(0, FLOOR)] + inner[:-1]
        + [(r_rim, Z_TOP - RIM_CHAMFER), (r_rim + RIM_CHAMFER, Z_TOP), (r_rim + RIM_CHAMFER, Z_TOP + 1), (0, Z_TOP + 1)]
    )

    # Handle: starts under the cup floor (merges with it), runs along +X flat on the bed.
    x0 = R_FLOOR - 10
    x1 = RO_BED + HANDLE_L
    handle = Pos((x0 + x1) / 2, 0, 0) * rounded_box(x1 - x0, HANDLE_W, HANDLE_T, radius=HANDLE_R, top_radius=1.0)
    gusset = Pos(RO_BED - 0.6, 0, HANDLE_T - 0.2) * rib(RIB_L, RIB_H, RIB_T)

    part = outer + handle + gusset - cavity

    # Hang slot (long axis X), chamfered at the bed like every other bed edge.
    hx = x1 - HANG_INSET
    part -= Pos(hx, 0, HANDLE_T + 1) * slot(HANG_L, HANG_W, HANDLE_T + 2)
    half = (HANG_L - HANG_W) / 2
    r, c = HANG_W / 2, BED_CHAMFER
    wedge = extrude(Plane.YZ * Polygon((-r - c, 0), (r + c, 0), (r, c), (-r, c), align=None), half, both=True)
    for sx in (-half, half):
        wedge += Pos(sx, 0, 0) * Cone(r + c, r, c, align=ON_BED)
    part -= Pos(hx, 0, 0) * wedge

    # Engraved capacity text on the handle top, between gusset and hang hole.
    txt = label(TEXT, size=TEXT_SIZE, depth=TEXT_DEPTH)
    bb = txt.bounding_box()
    zone0 = RO_BED + RIB_L + 2
    zone1 = hx - HANG_L / 2 - 3
    assert bb.size.X < zone1 - zone0, f"text {bb.size.X:.1f} mm does not fit {zone1 - zone0:.1f} mm"
    c = bb.center()
    part -= Pos((zone0 + zone1) / 2 - c.X, -c.Y, HANDLE_T - TEXT_DEPTH - bb.min.Z) * txt

    # Self-check: the modelled cavity really holds the nominal volume.
    vol = (_revolved([(0, FLOOR)] + inner + [(0, Z_TOP)])).volume
    assert abs(vol - VOLUME_ML * 1000) < 0.01 * VOLUME_ML * 1000, f"cavity {vol / 1000:.1f} ml"
    return part
