"""caulk-finishing-tool: hand-held profiling plate that shapes a fresh silicone/acrylic sealant bead.

Function: after gunning sealant into a 90 deg joint (bath/shower tray to tile, sink to worktop, window
  reveal), drag one corner of the plate along the joint. The corner shapes the bead, the two straight
  edges next to it ride on the two walls and wipe the excess off them. Four corners = four bead profiles:
  R3 (fine joints, window/skirting), R6 (sink, worktop), R10 (bath, shower tray) and F10 (flat 45 deg
  bead, 10 mm wide face). Centre hole = fingertip grip and hanging/rinsing hole.
Use: wet the tool with soapy water. Hold the plate nearly SQUARE to the joint line (75-90 deg, i.e. lean
  it at most ~15 deg in the direction of travel) with the flat BED face leading (it carries the excess,
  and keeps sealant out of the labels) and the bevel trailing; one continuous pull; wipe after each pull.
  Why square: a 90 deg plate corner only matches a 90 deg joint when the plate is square to it. Leaned
  to 45 deg the joint looks like 109 deg to the plate, the straight edges lift off the walls and stop
  wiping, and the bead comes out shallower than labelled. At 75 deg the error is 2 deg (negligible).
  Contact line: the 1.2 mm land when square; with a slight lean, the bed-side edge of the land (z 0.4,
  top of the bed chamfer).
Environment: indoor, wet, soapy water, uncured silicone/acrylic, occasional white spirit wipe. No heat,
  no UV, no food contact -> PETG (docs/materials.md "indoor, tougher"; also less brittle than PLA if the
  plate is dropped on tiles). PLA would work too.
Loads: hand pressure only, <= ~20 N pushing a corner into the joint, a few hundred pulls per job.
  Plate is 4 mm solid-ish PETG in compression/slight bending -> not a strength-limited part; printed
  flat so every working edge is a continuous perimeter (no layer seam across the bead).
Mechanism: none (single rigid body, no fit, no moving feature).

Dimensions (nothing on this part mates with another object - no critical fit dimension):
  plate 72 x 72 x 4.0                 MEASURED (free design value: palm-sized, >= 25 mm straight edge per corner)
  bead corner radii 3.0 / 6.0 / 10.0  MEASURED (free design values: these DEFINE the bead, they do not fit anything)
  flat-bead corner: 45 deg cut, 10.0 wide face (legs 7.07)  MEASURED (free design value)
  working land 1.2 thick (z 0.4-1.6), 45 deg bevel 2.4 above it, 0.4 bed chamfer below  MEASURED (FDM rules)
  centre hole d 24.0                  MEASURED (free design value: fingertip rest + hook hole; nothing has to
                                      pass through it or fit it, loose on any hook)
  seam-trap notch: 90 deg V, 2.0 deep, middle of the R3-R6 edge, >= 30 mm from both corners  MEASURED
                                      (free design value: gives the slicer one concave corner to park the
                                      outer-wall seam in, away from every working corner)
  labels 8 mm font (cap height ~6), engraved 0.6 deep in the top face  MEASURED (FDM text rule)
  check reference only: 10 euro-cent coin d 19.75 (cadlib objects eur-10c-coin, STANDARD) ~ R10 corner
Assumptions: the three radii and the 10 mm flat cover typical household joints (3-10 mm beads); a rigid
  tool is acceptable (commercial tools are rigid plastic or rubber); user works on 90 deg joints.
Risks: (1) any burr, blob or z-seam on the working edge (the 1.2 mm land AND its bed-side edge at z 0.4,
  i.e. layers 2-8, right above the elephant-foot zone) prints a streak into every bead - found on the
  first pull over a test bead. The seam should sit in the V notch; the slicer decides, so check: if a
  seam line is visible at a working corner instead (most likely at the two 135 deg vertices of F10),
  dress it with a few strokes of 400-grit paper along the edge. PETG strings/blobs a little more than
  PLA - same check, same fix; PLA is an acceptable substitute if the edge finish disappoints. (2) Rigid PETG does not follow uneven tiles or
  deep grout lines, leaving a sealant film in the grout recess - found on the first pull; wipe with a
  finger or pick a smaller corner. (3) R3 corner is the most fragile point: dropped on tiles it can dent
  and then scores the bead - visible as a line in the bead; reprint (13 g). (4) Engraved labels and the
  hole hold cured silicone if the tool is not wiped before curing - cosmetic, peel it off. (5) Held
  leaned over like a putty knife (45-60 deg) it does not wipe the walls (see Use) - user error, not a
  print defect; found as sealant smears left beside the bead.
Accept:
  - Plate lies flat on a table without rocking; a fingernail run along all four edges and corners, on
    the land and on its bed-side edge, finds no burr, blob or step; the outer seam line sits in the V
    notch (or, if not, is not at a corner you intend to use / has been sanded flush).
  - A 10 euro-cent coin laid in the R10 corner follows the corner outline with no visible gap or overhang
    (> ~0.3 mm); the R3, R6 and R10 corners are visibly different and match their labels.
  - On a test bead in a 90 deg corner of two scrap boards (or tiles), one pull with the R6 corner, plate
    held square to the joint (<= 15 deg lean), leaves a smooth concave bead with no streaks and both
    walls wiped clean beyond the bead edge.
  - The F10 corner leaves a flat bead about 10 mm wide.
  - The plate does not visibly flex or creak when a corner is pressed hard onto a table by hand.
"""

import math

from build123d import *

from cadlib import *

# Coordinates: plate lying flat as printed, Z up, mm. Hand tool - no standing orientation in use.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    # hand pressure pushing the R3 corner (weakest) toward the plate centre, in the plate plane
    force=[dict(at=(-34.0, -34.0, 1.0), newtons=20, dir=(0.707, 0.707, 0))],
    print_orientation=(0, 0, 0),  # flat: bed face = leading face, edges = continuous perimeters
    supports="off",
    brim="off",                   # a brim would leave a burr on the working edges; 72 mm PETG plate does not need one
)

# Parameters
SIDE = 72.0          # square plate edge length
THICK = 4.0          # plate thickness
R_FINE = 3.0         # corner (-x, -y): fine bead radius
R_MID = 6.0          # corner (-x, +y): medium bead radius
R_BATH = 10.0        # corner (+x, +y): bath/shower bead radius
FLAT_FACE = 10.0     # corner (+x, -y): width of the flat 45 deg bead face
BED_CHAMFER = 0.4    # elephant-foot chamfer on the bed face
LAND = 1.2           # thickness of the working edge
HOLE_D = 24.0        # centre fingertip / hanging hole (not a fit)
HOLE_TOP_CHAMFER = 0.6
LABEL_SIZE = 8.0     # font size -> cap height ~6 mm
LABEL_DEPTH = 0.6
LABEL_X = 21.0       # label centre offset from plate centre
LABEL_Y = 23.0
NOTCH = 2.0          # seam-trap V notch depth (90 deg V), middle of the -x edge

BEVEL = THICK - BED_CHAMFER - LAND   # 45 deg trailing bevel on the top face
FLAT_LEG = FLAT_FACE / math.sqrt(2)
assert BEVEL < R_FINE, "bevel must stay smaller than the smallest corner radius"


def _outline():
    h = SIDE / 2
    s = Rectangle(SIDE, SIDE)
    for sx, sy, r in ((-1, -1, R_FINE), (-1, 1, R_MID), (1, 1, R_BATH)):
        s -= Pos(sx * (h - r / 2), sy * (h - r / 2)) * Rectangle(r, r)
        s += Pos(sx * (h - r), sy * (h - r)) * Circle(r)
    s -= Polygon((h - FLAT_LEG, -h), (h, -h), (h, -h + FLAT_LEG), align=None)
    return s


def build() -> Part:
    part = extrude(Plane.XY * _outline(), THICK)
    part = chamfer(part.edges().group_by(Axis.Z)[-1], BEVEL)
    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)

    r = HOLE_D / 2
    part -= Cylinder(r, THICK, align=ON_BED)
    part -= Cone(r + BED_CHAMFER, r, BED_CHAMFER, align=ON_BED)
    part -= Pos(0, 0, THICK - HOLE_TOP_CHAMFER) * Cone(r, r + HOLE_TOP_CHAMFER, HOLE_TOP_CHAMFER, align=ON_BED)

    z = THICK - LABEL_DEPTH
    for sx, sy, text in ((-1, -1, f"R{R_FINE:g}"), (-1, 1, f"R{R_MID:g}"), (1, 1, f"R{R_BATH:g}"),
                         (1, -1, f"F{FLAT_FACE:g}")):
        part -= Pos(sx * LABEL_X, sy * LABEL_Y, z) * label(text, size=LABEL_SIZE, depth=LABEL_DEPTH)

    # seam trap: cut after the bevels so it stays a plain vertical V through the working-edge layers
    h = SIDE / 2
    y0 = (R_MID - R_FINE) / 2 * -1   # midpoint between the ends of the R3 and R6 arcs
    v = Polygon((-h - 1, y0 - NOTCH - 1), (-h + NOTCH, y0), (-h - 1, y0 + NOTCH + 1), align=None)
    part -= extrude(Plane.XY * v, THICK)
    return part
