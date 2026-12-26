"""sharpening-angle-wedges: six numbered angle reference wedges (15/17/20/22/25/30 deg) for freehand sharpening.

Function: lay a wedge on the whetstone (or bench), rest the flat of the blade on its ramp to feel the target
  angle, then slide the blade onto the stone holding that wrist angle. 15/17/20 = kitchen knives per side,
  22/25 = pocket and outdoor knives, 25/30 = chisel and plane-iron primary / secondary bevel. Also usable as
  setup blocks to check a honing rod, a tilted fence or a ground bevel against a known angle.
  Why print: passes (b) worth the cost - bought angle wedges cost USD 13.90 for an 11-piece 10-20 deg set and
  USD 8.99 for a single two-angle Norton wedge (sharpeningsupplies.com, looked up 2026-12) against about
  EUR 0.50 of filament; the bought sets stop at 20 deg, this one adds the 25/30 deg chisel angles.
  The number is the angle of the blade FACE to the stone: on a knife with a full flat grind the edge bevel
  ends up about 2 deg steeper than the label (half the primary grind), so pick one step lower if in doubt.
Environment: indoor, wet (water stones, soapy rinse) or honing oil, room temperature, no food contact,
  no UV -> PETG (water and oil proof, tougher than PLA on the thin toe; docs/materials.md "tougher" row).
Loads: light hand pressure of a blade on the ramp (< 10 N, compression into a solid wedge); not a loaded
  bracket, so no force= case is declared. Mechanism: none (solid reference blocks, no moving or mating parts).

Dimensions (no mating dimension anywhere; every value below is a defining or free design value):
  ramp angles 15, 17, 20, 22, 25, 30 deg     MEASURED (defining values = common per-side sharpening angles)
  ramp (hypotenuse) length 42                MEASURED (design choice: supports a 40+ mm wide blade flat)
  width 20                                   MEASURED (design choice; equals print height)
  toe thickness 1.2                          MEASURED (design choice: minimum robust wall, blade edge sits
                                             1.2 above the stone while on the wedge - this does not change the angle)
  heel heights 12.1/13.5/15.6/16.9/18.9/22.2 MEASURED (derived = 1.2 + 42*sin(angle); caliper check values)
  cord hole 4.5 through the side             MEASURED (design choice; cord, ball chain or cable tie - a split
                                             key ring cannot turn through a 20 mm long bore)
  label digits 7 mm font, 0.6 deep           MEASURED (repo text rule), debossed in the side that prints on top
  base grip grooves 1.2 x 0.6, pitch 5       MEASURED (design choice: break the water film so it does not skate)
Assumptions: user sharpens freehand on a flat stone at least 20 mm wide; angle set chosen to cover Japanese
  (15), Western (20) kitchen knives and bench chisels (25/30) - edit ANGLES for other values (one-line change).
  Printed on its side (profile on the bed) so the ramp is a smooth vertical wall, not a layer staircase.

Risks: (1) angle error: +-0.2 mm XY error over the 40 mm run is about +-0.3 deg - fine for freehand work, not
  a metrology reference; elephant foot would lift one ramp edge (0.4 chamfer on both side faces prevents it);
  found by Accept 2. (2) a Z-seam or blob on the ramp makes the blade rock: found by Accept 3, scrape it off or
  re-slice with the seam on a corner. (3) the 1.2 mm toe chips if the wedge is dropped or pried on (cosmetic;
  the angle is unaffected). (4) wedge skates on a very wet stone: hold it with a fingertip, wipe the slurry.
  (5) the wedge only teaches the angle - the user must still hold it while moving off the wedge.
  (6) PETG softens ~75 degC: do not leave on a heater or put in the dishwasher (ramp may warp).
  Review (recorded, not designed out): (7) blade-face vs edge angle offset of ~2 deg, see Function - larger
  than the print error, so 15 vs 17 is a feel aid, not a measurement. (8) six PETG bodies on one plate string
  across the ramps: use dry filament, pick strings and zits off the ramp before use (Accept 3 catches it).
  (9) a careless stroke shaves the 1.2 mm toe and slurry embeds in the ramp: rinse the wedge, lift the blade
  off rather than dragging the edge over the toe; hold the wedge by its heel, fingers behind the edge.
  (10) brim is off: if the acute toe tip lifts from the bed the ramp bends - Accept 3 shows a light gap.
  (11) number is on one side face only.
Accept:
  1. Each wedge sits flat on a flat surface without rocking and its number reads clearly.
  2. Heel height by caliper is within +-0.3 mm of 12.1 / 13.5 / 15.6 / 16.9 / 18.9 / 22.2 (15..30 deg),
     or a phone inclinometer laid on the ramp reads within +-0.5 deg of the number.
  3. A knife blade or steel rule laid on the ramp touches along the full ramp, no rocking, no light gap.
  4. On a wet stone the wedge stays put under one fingertip while a blade is laid on it.
  5. All six thread onto one cord, ball chain or cable tie through the 4.5 mm holes.
"""

import math

from build123d import *

from cadlib import *

# Coordinates = in-use orientation (wedge lying on the stone, ramp rising along +X), Z up, mm.
META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="standard",
    standing=True,                  # each wedge rests on its base in use
    loads=[],
    force=[],
    print_orientation=(90, 0, 0),   # on its side: wedge profile on the bed, ramp = smooth vertical wall
    supports="off",
    brim="auto",
)

# Parameters
ANGLES = (15, 17, 20, 22, 25, 30)   # deg per side, one wedge each
HYP = 42.0             # ramp length along the slope
WIDTH = 20.0           # wedge width (Y) = print height
TOE_T = 1.2            # thickness of the truncated thin end
PART_GAP = 4.0         # spacing between wedges on the plate
EDGE_CHAMFER = 0.4     # on both side faces (bed face = elephant-foot relief)
HOLE_D = 4.5           # cord / cable-tie hole through the side
HOLE_EDGE = 5.0        # hole centre to heel face
LABEL_SIZE = 7.0
LABEL_DEPTH = 0.6
LABEL_HOLE_GAP = 2.0   # between hole rim and digits
GROOVE_W = 1.2         # base grip grooves, across the full width
GROOVE_D = 0.6
GROOVE_PITCH = 5.0
GROOVE_N = 3
GROOVE_MIN_H = 3.5     # no groove where the wedge is thinner than this
GROOVE_LABEL_GAP = 1.5


def _run(angle: float) -> float:
    return HYP * math.cos(math.radians(angle))


def _wedge(angle: float) -> Part:
    tan = math.tan(math.radians(angle))
    run = _run(angle)
    heel = TOE_T + HYP * math.sin(math.radians(angle))

    def height(x: float) -> float:
        return TOE_T + x * tan

    profile = Polygon((0, 0), (run, 0), (run, heel), (0, TOE_T), align=None)
    body = extrude(Plane.XZ * profile, WIDTH / 2, both=True)
    side_faces = body.faces().sort_by(Axis.Y)
    body = chamfer(side_faces[0].edges() + side_faces[-1].edges(), EDGE_CHAMFER)

    # cord hole through the side, mid-height near the heel
    hx = run - HOLE_EDGE
    body -= Pos(hx, 0, height(hx) / 2) * Rot(90, 0, 0) * Cylinder(HOLE_D / 2, WIDTH + 2)

    # angle number debossed into the +Y side (top face when printed), reading upright seen from +Y
    text = label(str(angle), size=LABEL_SIZE, depth=LABEL_DEPTH)
    bb = text.bounding_box()
    text = Pos(-(bb.min.X + bb.max.X) / 2, -(bb.min.Y + bb.max.Y) / 2, 0) * text
    half_w = bb.size.X / 2
    lx = hx - HOLE_D / 2 - LABEL_HOLE_GAP - half_w
    plane = Plane(origin=(lx, WIDTH / 2 - LABEL_DEPTH, height(lx) / 2), x_dir=(-1, 0, 0), z_dir=(0, 1, 0))
    body -= plane.location * text

    # grip grooves in the base, only between the thin toe and the label
    x = (GROOVE_MIN_H - TOE_T) / tan + GROOVE_W / 2
    for _ in range(GROOVE_N):
        if x + GROOVE_W / 2 > lx - half_w - GROOVE_LABEL_GAP:
            break
        body -= Pos(x, 0, 0) * Box(GROOVE_W, WIDTH + 2, 2 * GROOVE_D)
        x += GROOVE_PITCH
    return body


def build() -> list:
    total = sum(_run(a) for a in ANGLES) + PART_GAP * (len(ANGLES) - 1)
    x = -total / 2
    parts = []
    for a in ANGLES:
        parts.append(Pos(x, 0, 0) * _wedge(a))
        x += _run(a) + PART_GAP
    return parts
