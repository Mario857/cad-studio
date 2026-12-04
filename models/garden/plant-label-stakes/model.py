"""plant-label-stakes: set of 6 flat write-on plant labels with a spined soil stake and a twine hole.

Function: marks what was sown/planted where (beds, pots, seed trays). Write on the plate with pencil or
  a paint marker, push the stake ~70 mm into the soil; or tie it to a trellis/branch through the hole.
Environment: outdoors, wet soil, sun, frost; no heat source, no food contact.
Material: PETG (docs/materials.md "Outdoors / UV / rain": ASA best, PETG ok). PETG chosen over ASA on
  purpose: the part is a 107 mm long, 1.8 mm thin flat strip - exactly the shape ASA warps on (lessons.md).
Loads: static push into soil ~25 N along the stake (hand on the plate top), a few insertions per season
  -> META force. Sideways knocks ~2 N at the plate are NOT in META: the audit's beam estimate clamps the
  part at the tip (z=0), but in use 70 mm is buried, so the real lever is 37 mm above the soil line:
  2 N x 37 mm = 74 N.mm on the T-section there (~10.7 x 1.8 + spine, I ~28 mm4, c ~2.2) = ~6 MPa, SF ~7.
Mechanism: none (one rigid piece, no fit, no snap).

Dimensions - the part mates with NOTHING (soil and twine are not fits), so nothing is guessed about a
real object; every size below is a free design choice, MEASURED in the sense "defined here":
  plate (writing area) 60 x 22            MEASURED (design choice, ~2 lines of 8 mm handwriting)
  stake length 85, ~70 in soil            MEASURED (design choice)
  stake width 12 at neck -> 2.4 at tip    MEASURED (design choice; tip >= 0.8 min feature)
  thickness 1.8 (9 layers @ 0.2)          MEASURED (design choice; >= 1.2 wall rule)
  back spine 3.0 wide x 2.0 high          MEASURED (design choice; T-section from 8 mm above the tip; Euler
                                          buckling ~35 N pushed at the plate top (107 mm free), ~55 N on 85 mm:
                                          only SF ~1.4 on the 25 N push - the audit SF is tip compression only)
  neck shoulders 4 x 45 deg               MEASURED (design choice; no sharp inside corner at the neck)
  twine hole 5.0                          MEASURED (design choice; loose for <= 3 mm garden twine, not a fit)
  total 107 long, 3.8 thick at the spine

Print: flat, writing face DOWN on the textured plate (matte face takes pencil/paint marker), spine up;
  0.4 bed chamfer, no overhangs, no supports. copies=6 on one plate. brim="auto" resolves to NO brim
  (keeps the writing-face edge clean); set brim="on" only if Accept 1 fails.
Assumptions: white or light filament and the textured PEI plate (pencil is invisible on dark PETG and
  does not take on a glossy smooth-plate face); user writes with pencil or oil-based paint marker
  (water-based felt pen washes off PETG); soil is normal potting/bed soil, not stony or baked hard.
Risks: (1) stake buckles/kinks just above the soil line when pushed into dry compacted or stony ground -
  seen at once while inserting; grip the stake low or pre-cut a slit with a trowel. (2) neck snaps if the
  plate is used as a lever to pull it out of frozen/hard soil - pull straight up. (3) PETG fades/chalks
  and gets more brittle after 2-3 summers in full sun (ASA would last longer but warps on this shape);
  marker ink fades before the plastic does. (4) corners lift on a dirty plate (thin 107 mm strip) -
  visible as a banana-shaped label; clean the plate, then brim="on". (5) frost heave: the stake is a smooth
  wedge with no barbs, freeze-thaw can jack it out over winter - re-seat in spring. (6) held rigidly by
  clay or frozen ground, a hard sideways bend (> ~3 mm at the plate top) whitens/snaps it at the soil line.
Accept:
  1. All 6 lie flat on a table, writing face down: no end lifts more than 0.5 mm.
  2. Pressing on the plate top pushes the stake 70 mm into moist potting soil with no kink or crack.
  3. Pencil and paint-marker text on the matte face is legible and survives a rub with a wet finger.
  4. Stuck 70 mm deep, bend the plate top 3 mm back with a finger and release: springs back, no white
     stress mark at the neck.
  5. 3 mm garden twine passes through the hole and the label hangs from it without tearing out.
"""

from build123d import *

from cadlib import *

# Parameters (mm)
PLATE_W = 60.0        # writing plate width
PLATE_H = 22.0        # writing plate height
CORNER_R = 3.0        # plate corner radius
STAKE_L = 85.0        # tip to plate bottom edge
NECK_W = 12.0         # stake width where it meets the plate
TIP_W = 2.4           # blunt tip width
SHOULDER = 4.0        # 45 deg shoulder between stake and plate
THICK = 1.8           # plate / stake thickness
SPINE_W = 3.0         # stiffening spine on the back
SPINE_H = 2.0
SPINE_START = 8.0     # from the tip (stake is 3.35 wide there)
SPINE_INTO_PLATE = 6.0
SPINE_RAMP = 4.0      # run-out length at both spine ends
HOLE_D = 5.0          # twine hole
HOLE_EDGE = 5.0       # hole centre to plate edges
BED_CHAMFER = 0.4
PUSH_N = 25.0         # insertion force along the stake

TOTAL_L = STAKE_L + PLATE_H

# Coordinates = in-use orientation: stuck in soil, tip at z=0, plate up, writing face = y=0 plane (+Y side),
# spine towards -Y. Printed flat: (-90, 0, 0) puts the writing face on the bed.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,            # held by the soil, does not stand on its own
    loads=[],
    force=[dict(at=(0, -THICK / 2, TOTAL_L), newtons=PUSH_N, dir=(0, 0, -1))],  # knock: see docstring
    print_orientation=(-90, 0, 0),
    supports="off",
    brim="auto",
    copies=6,
)


def _flat() -> Part:
    """Label lying flat: tip at the origin pointing -Y, writing face on z=0, spine on top."""
    hn, ht = NECK_W / 2, TIP_W / 2
    stake = Polygon(
        (-ht, 0), (ht, 0),
        (hn, STAKE_L - SHOULDER), (hn + SHOULDER, STAKE_L), (hn + SHOULDER, STAKE_L + 2),
        (-hn - SHOULDER, STAKE_L + 2), (-hn - SHOULDER, STAKE_L), (-hn, STAKE_L - SHOULDER),
        align=None,
    )
    plate = Pos(0, STAKE_L + PLATE_H / 2) * RectangleRounded(PLATE_W, PLATE_H, CORNER_R)
    body = extrude(plate + stake, THICK)
    body = chamfer(body.edges().group_by(Axis.Z)[0], BED_CHAMFER)

    y0, y1 = SPINE_START, STAKE_L + SPINE_INTO_PLATE
    side = Polygon(
        (y0, THICK - 0.2), (y1, THICK - 0.2), (y1, THICK),
        (y1 - SPINE_RAMP, THICK + SPINE_H), (y0 + SPINE_RAMP, THICK + SPINE_H), (y0, THICK),
        align=None,
    )
    body += extrude(Plane.YZ * side, SPINE_W / 2, both=True)

    hole = Pos(PLATE_W / 2 - HOLE_EDGE, TOTAL_L - HOLE_EDGE, THICK / 2) * Cylinder(HOLE_D / 2, THICK * 3)
    return body - hole


def build() -> Part:
    return Rot(90, 0, 0) * _flat()
