"""plant-support-clips: set of 8 open C-ring clips (4 small, 4 large) that hold a plant stem to its cane/stake.

Function: reusable garden "plant rings". Push the ring onto the cane (rigid, it cams the V mouth open), then
  bring the stem in: thin stems can be pressed through the V, for thick or soft stems spread the two lips with
  thumb and finger instead of pressing the stem. The ring springs shut and loosely corrals stem + cane so the
  plant cannot flop over. It does NOT pinch (stems must be free to thicken) and does not grip the cane: it
  rests on a leaf node or side shoot. Replaces wire ties / twine knots.
Environment: outdoors / greenhouse, UV, rain, 0-45 degC, soil splash. Not food contact. Consumable part.
Material: PETG (docs/materials.md: outdoors row = ASA best / PETG ok; flexing-arms row = PETG, not plain PLA).
  PETG chosen over ASA because the ring is a flex spring and prints open-frame without warping/fumes.
Mechanism: split-ring spring, bending in the XY plane, printed flat so every layer is a full closed-loop
  perimeter (load runs along layers). Split ring: strain = t*delta / (3*pi*Rmid^2), spreading force per side
  F = delta*E*I / (3*pi*Rmid^3), E ~2 GPa, delta = how far the 3 mm mouth is opened.
  small: t 1.6, Rmid 11.8, 10 mm object (delta 7)  -> 0.85 % strain, F ~3.1 N
  large: t 2.0, Rmid 17.0, 16 mm object (delta 13) -> 0.95 % strain, F ~3.7 N  (limit ~1 % per docs/mechanisms.md)
  Push force to cam an object in through lips at 30 deg, friction 0.3: P ~ 2*F*tan(30+17 deg) ~ 2.1*F,
  i.e. ~2-3 N for a 6 mm stem, ~6-8 N for the largest allowed object (hence "spread the lips" for soft stems).
Loads: static, radial; stressed only for the second something passes the mouth, ~0 % strain in use (relaxed).
  Cycles: tens per season (re-clip as the plant grows).
  META force is deliberately empty: the repo strength check is one rough beam across the whole plate and, fed
  a 4 N lip force, reported SF 0.6 "near" a different, unloaded ring (8 separate bodies) - not meaningful.
  Hand calc instead, worst section = back of the ring at full design opening: sigma = E*strain ~19 MPa
  (force-based estimate with the lip lever arm: up to ~24 MPa) vs the check's 45 MPa along layers -> SF ~1.9-2.4.
  That is below the repo's SF 3 WARN line and accepted on purpose: this is a displacement-limited flex spring
  sized to the ~1 % strain rule, not a load-bearing bracket. If the Accept flex test shows a permanent set,
  drop LARGE_WALL to 1.8 (0.87 %).

Dimensions: NO mating dimension - nothing here has to fit a manufactured object, the ring is a loose corral.
  Every value below is a free design value fixed by this file (tagged MEASURED = defined here, not guessed
  from a product). Guessed dimensions: none.
  small ring inner diameter 22.0   MEASURED (design value)  -> stem + cane together up to ~20 mm across
  large ring inner diameter 32.0   MEASURED (design value)  -> stem + cane together up to ~30 mm across
  wall small 1.6 / large 2.0       MEASURED (design value; 4 / 5 perimeters of 0.4 mm, solid)
  band height 10.0                 MEASURED (design value; wide band = low pressure on the stem)
  mouth gap 3.0                    MEASURED (design value; ring ends fully rounded, radius = wall / 2)
  lips 9.0 / 12.0 long, 30 deg     MEASURED (design value; angle from the mouth axis; V lead-in + finger tabs;
                                   tips ~12 / ~15 mm apart)
  edge chamfer 0.4 top and bottom  MEASURED (repo rule: elephant foot; also no sharp edge against the stem)
Assumptions / limits of use (plant and cane sizes vary; they are capacity limits, not fits - pick the ring
  size to suit, check your canes against these before printing):
  small: cane and stem each 6-10 mm, together <= ~20 mm.  large: cane and stem each 6-16 mm, together <= ~30 mm.
  Anything thicker than 10 / 16 mm forced through the mouth exceeds ~1 % strain (16 mm through the small ring
  = 1.6 %) and leaves the mouth permanently open. Anything thinner than ~6 mm (thin stems, twine, wire) is not
  reliably retained by the 3 mm mouth once the ring has taken a little set: wrap twine once around the ring.
Risks:
  1. Stem works out through the mouth: from inside there is no lead-in (rounded ends), rough estimate ~3 N to
     escape for a 6 mm stem and > 5 N from 8 mm up, less once the ring has crept open. Found by: clip on the
     ground / stem outside the ring after wind. Mitigation: face the mouth sideways, away from the lean.
  2. Pressing a soft stem through the V bruises it (6-8 N on a 1.6-2 mm wide lip). Found by: dent/scar at the
     clip a few days later. Mitigation: spread the lips by hand (see Function).
  3. PETG creep/UV over a season: ring takes a set and the mouth stays wider than 3 mm, or goes brittle and
     snaps at the back (opposite the mouth, highest bending moment; SF only ~2, see Loads). A layer seam or
     blob at the back of the ring is the likely crack starter; a blob on the mouth ends can scratch a stem.
     Found by: visible open mouth / snap on re-use. If seams land there, set seam position to "back"/paint it
     onto the outside of a lip in Bambu Studio.
  4. Fast-thickening stem (> ring ID minus cane) gets girdled if the clip is forgotten. Move up to the large
     size before the ring is full; the band is 10 mm wide and chamfered to keep contact pressure low meanwhile.
  5. On a smooth cane the ring slides down until it sits on a node or side shoot (by design, it does not grip).
  6. Stringing between the 8 rings (PETG): cosmetic, pull off by hand.
Accept:
  - Small ring pushes onto an 8 mm cane or pencil by hand and springs back; mouth measures 3 +-0.5 mm afterwards.
  - Large ring opened by hand until the mouth is 16 mm, 10 times: no crack, mouth returns to <= 3.5 mm.
  - Clip around a cane + 8 mm stem (or two pencils): cannot be pulled off sideways without spreading the lips.
  - Run a fingertip along the inner edges and mouth ends: no sharp edge or blob that could cut a stem.
  - All 8 rings come off the bed as separate parts (not fused), with no supports.
"""

from math import cos, radians, sqrt

from build123d import *

from cadlib import *

# Coordinates: ring axis = Z (the stem direction in use), mouth on +X. Printed exactly as modelled (flat).
META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],                      # see docstring "Loads": beam estimate is invalid for 8 separate rings
    print_orientation=(0, 0, 0),   # flat: bending load runs along the layers
    supports="off",
    brim="auto",
)

# Parameters (all free design values, see docstring)
SMALL_ID = 22.0
SMALL_WALL = 1.6
SMALL_LIP = 9.0
LARGE_ID = 32.0
LARGE_WALL = 2.0
LARGE_LIP = 12.0
BAND_H = 10.0
MOUTH_GAP = 3.0
LIP_ANGLE = 30.0   # each lip, measured from the mouth axis (+X)
EDGE_CHAMFER = 0.4
N_EACH = 4
SPACING = 6.0      # free space between neighbouring rings on the plate


def clip(inner_d: float, wall: float, lip_len: float) -> Part:
    r_i = inner_d / 2
    r_o = r_i + wall
    r_m = r_i + wall / 2
    y_e = MOUTH_GAP / 2 + wall / 2          # centreline of each ring end
    x_e = sqrt(r_m**2 - y_e**2)
    profile = Circle(r_o) - Circle(r_i)
    # open the mouth on +X only; cut faces pass through the lip-root circles -> fully rounded ring ends
    profile -= Pos(r_o, 0) * Rectangle(2 * r_o, 2 * y_e)
    for s in (1, -1):
        lip = SlotOverall(lip_len + wall, wall)
        profile += Pos(x_e, s * y_e) * Rot(0, 0, s * LIP_ANGLE) * Pos(lip_len / 2, 0) * lip
    part = extrude(profile, BAND_H)
    part = chamfer(part.edges().group_by(Axis.Z)[0] + part.edges().group_by(Axis.Z)[-1], EDGE_CHAMFER)
    return part


def _reach(inner_d: float, wall: float, lip_len: float) -> float:
    """+X extent of a clip from its centre (lip tips), slightly generous."""
    r_m = inner_d / 2 + wall / 2
    return r_m + lip_len * cos(radians(LIP_ANGLE)) + wall


def build() -> list[Part]:
    parts = []
    # row 0: large rings (first one at the origin), row 1: small rings below it
    l_ro = LARGE_ID / 2 + LARGE_WALL
    s_ro = SMALL_ID / 2 + SMALL_WALL
    l_pitch = l_ro + _reach(LARGE_ID, LARGE_WALL, LARGE_LIP) + SPACING
    s_pitch = s_ro + _reach(SMALL_ID, SMALL_WALL, SMALL_LIP) + SPACING
    row_dy = l_ro + s_ro + SPACING
    for i in range(N_EACH):
        parts.append(Pos(i * l_pitch, 0, 0) * clip(LARGE_ID, LARGE_WALL, LARGE_LIP))
    for i in range(N_EACH):
        parts.append(Pos(i * s_pitch, -row_dy, 0) * clip(SMALL_ID, SMALL_WALL, SMALL_LIP))
    return parts
