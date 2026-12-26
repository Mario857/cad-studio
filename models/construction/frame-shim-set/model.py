"""frame-shim-set: 8 horseshoe (U-slot) packing shims, 2 each of 1/2/3/5 mm, notch-coded by thickness.

Function: pack the gap between a window/door frame, cabinet or batten and the wall/floor. A shim is slid
  sideways around the fixing screw (open U-slot), shims are stacked to the needed thickness, then the screw
  is tightened through the stack. Thickness is read by counting notches on the closed end, by eye or touch.
Environment: building shell, indoors or behind an exterior frame; can sit in sun-warmed frames (50-60 degC),
  damp masonry, long-term static compression for years. No UV once covered by trim/sealant.
Material: PETG. PLA softens at ~55-60 degC and creeps under a sustained clamp load; PETG keeps stiffness
  to ~70 degC and tolerates damp. Printed flat, so compression acts through the layers (strong direction
  for this load case; no layer is loaded in tension or bending).
Loads: compression only, hand calculation (no META force/loads on purpose: the repo strength check is one
  beam estimate across the whole plate and is meaningless for 8 separate bodies).
  Bearing area per shim = 50 x 32 minus slot, corners, notches = ~1310 mm2.
  Example: 100 kg frame on 2 shims = ~500 N per shim / 1310 mm2 = ~0.4 MPa.
  Screw clamp, e.g. 2 kN on one shim = ~1.5 MPa. PETG compressive yield is roughly 50 MPa (datasheet-class
  value, not tested here), so short-term margin is large; the open question is long-term creep, see Risks.
Mechanism: plain flat plate with an open U-slot (horseshoe). No moving parts, no snap, no thread.
  Slot is 9.0 mm wide = M8 clearance hole 8.6 mm (cadlib METRIC table / objects m8-screw) + 0.4 mm free play.
Dimensions:
  plate length 50.0 MEASURED (free design value fixed by this file)
  plate width 32.0 MEASURED (free design value)
  corner radius 3.0 MEASURED (free design value)
  thicknesses 1.0 / 2.0 / 3.0 / 5.0, two shims of each MEASURED (free design values)
  slot width 9.0 MEASURED (free design value; must be >= 8.6)
  M8 clearance hole 8.6 MEASURED (standard, cadlib METRIC["M8"]["clear"])
  slot depth from the open short edge to the round end 30.0 MEASURED (free design value)
  slot end radius 4.5 MEASURED (= slot width / 2)
  slot mouth lead-in chamfer 2.0 x 45 deg on both sides MEASURED (free design value)
  code notch: V shape, 2.4 wide at the edge, 2.0 deep, through the full thickness MEASURED (free design value)
  notch pitch 5.0, i.e. 2.6 of material between notches MEASURED (free design value)
  notch count 1 / 2 / 3 / 5 for 1 / 2 / 3 / 5 mm MEASURED (free design value)
  material between notch tip and slot end 18.0 MEASURED (derived: 50 - 30 - 2)
  leg width each side of the slot 11.5 MEASURED (derived: (32 - 9) / 2)
  bottom-edge chamfer 0.4 on the 2, 3 and 5 mm shims MEASURED (repo elephant-foot rule)
  bottom-edge chamfer 0.2 on the 1 mm shims MEASURED (free design value, one layer; 0.4 would leave 0.6)
  spacing between parts on the plate 6.0 MEASURED (free design value, brief asks >= 4)
Assumptions:
  Fixing screws are M8 or smaller (frame screws 7.5 mm, M6, M8). Nothing else mates with a bought product.
  Sizes are nominal as modelled; printed thickness depends on first-layer squish and is not calibrated here.
  Brim is off: the parts are small, round-cornered PETG plates and a brim would fill the code notches.
  Supports off, printed flat exactly as modelled; top edges are left sharp (only the bed edge is chamfered).
  Accepted WARN walls "thinnest ~1.00 mm": that is the 1 mm shim itself. A 1 mm packing shim is the
    function, it is a compression plate and not a structural wall, so the 1.2 mm wall rule is waived here.
Risks:
  Creep: PETG under years of clamp load in a sun-warmed frame can relax, so the screw loses preload.
    Found by: frame rattles or the screw turns freely at a re-check after the first hot season.
  Thickness error: first-layer squish and elephant foot can make each shim 0.05-0.2 mm off; in a stack of
    several shims the error adds up. Found by: caliper on the printed shims / frame not plumb after packing.
  1 mm shim is only 5 layers and flexible; it may curl off the bed at the leg tips or tear at the slot end
    when pulled out with pliers. Found by: visible curl after printing, or a broken leg on removal.
  PETG stringing can leave hairs in the notches and slot. Found by: looking; trim with a knife.
Accept:
  Caliper: each shim measures its nominal thickness within +-0.15 mm at the middle of a leg.
  An M8 screw shank (or 8.6 mm drill) slides fully to the round end of the slot without forcing.
  Notch count matches thickness (1, 2, 3, 5) and can be counted by fingertip with eyes closed.
  All 8 shims lie flat on a table (no rocking, no curled leg tips) and stack without gaps.
  A stack of all 8 measures 22 mm +-0.5 mm.
"""

from build123d import *

from cadlib import *

# Coordinates = print orientation (flat on bed), Z up, mm.
META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="standard",
    standing=False,
    print_orientation=(0, 0, 0),
    supports="off",
    brim="off",
)

# Parameters
LENGTH = 50.0          # plate, along X; slot opens at -X, notches on +X edge
WIDTH = 32.0           # plate, along Y
CORNER_R = 3.0
THICKNESSES = (1.0, 2.0, 3.0, 5.0)   # one row per thickness
PER_THICKNESS = 2                    # shims of each thickness (columns)
NOTCHES = {1.0: 1, 2.0: 2, 3.0: 3, 5.0: 5}

SLOT_W = 9.0           # >= M8 clearance hole
SLOT_DEPTH = 30.0      # open edge to far side of the round end
LEAD_IN = 2.0          # 45 deg chamfer at the slot mouth

NOTCH_W = 2.4          # V notch width at the edge
NOTCH_D = 2.0          # V notch depth
NOTCH_PITCH = 5.0

BED_CHAMFER = 0.4      # 2/3/5 mm shims
BED_CHAMFER_THIN = 0.2 # 1 mm shims
SPACING = 6.0          # between parts on the plate

assert SLOT_W >= METRIC["M8"]["clear"], "slot must clear an M8 screw"
assert NOTCH_PITCH - NOTCH_W >= 2.0, "keep >= 2 mm between notches"
assert LENGTH - SLOT_DEPTH - NOTCH_D >= 2.0, "keep >= 2 mm between notch and slot end"


def _profile(n_notches: int) -> Sketch:
    x_open = -LENGTH / 2
    x_closed = LENGTH / 2
    sk = RectangleRounded(LENGTH, WIDTH, CORNER_R)

    # U-slot: straight part (overshoots the open edge by 1) + round end
    straight = SLOT_DEPTH - SLOT_W / 2
    sk -= Pos(x_open + (straight - 1) / 2, 0) * Rectangle(straight + 1, SLOT_W)
    sk -= Pos(x_open + straight, 0) * Circle(SLOT_W / 2)

    # 45 deg lead-in at both mouth corners (triangles overshoot into slot and outside)
    for s in (1, -1):
        y0 = s * SLOT_W / 2
        sk -= Polygon(
            (x_open - 1, y0 - s * 1),
            (x_open - 1, y0 + s * (LEAD_IN + 1)),
            (x_open + LEAD_IN + 1, y0 - s * 1),
            align=None,
        )

    # thickness code: V notches in the closed short edge, centred on Y
    for i in range(n_notches):
        y = (i - (n_notches - 1) / 2) * NOTCH_PITCH
        sk -= Polygon(
            (x_closed - NOTCH_D, y),
            (x_closed, y + NOTCH_W / 2),
            (x_closed + 1, y + NOTCH_W / 2),
            (x_closed + 1, y - NOTCH_W / 2),
            (x_closed, y - NOTCH_W / 2),
            align=None,
        )
    return sk


def shim(thickness: float) -> Part:
    part = extrude(_profile(NOTCHES[thickness]), thickness)
    c = BED_CHAMFER if thickness >= 2.0 else BED_CHAMFER_THIN
    return chamfer(part.edges().group_by(Axis.Z)[0], c)


def build() -> list[Part]:
    pitch_x = LENGTH + SPACING
    pitch_y = WIDTH + SPACING
    rows = len(THICKNESSES)
    parts = []
    for r, t in enumerate(THICKNESSES):
        y = (r - (rows - 1) / 2) * pitch_y
        for col in range(PER_THICKNESS):
            x = (col - (PER_THICKNESS - 1) / 2) * pitch_x
            parts.append(Pos(x, y, 0) * shim(t))
    return parts
