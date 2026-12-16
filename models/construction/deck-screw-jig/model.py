"""deck-screw-jig: gap-setting drilling jig that puts decking / slat screws 20 mm from each board edge.

Function: a 5 mm fin drops into the joint between two deck boards (or bench / fence / raised-bed slats) and
  sets the gap; the plate lies across both boards and carries two drill bushes, one over each board, exactly
  EDGE mm from the board edge. Drill the 4 mm pilot through both bushes at every joist: every gap ends up the
  same width and every screw the same distance from the edge, in one straight row per joist. At the first and
  last board hold the fin against the free edge (same 20 mm). The bushes are plain M5 hex nuts pushed into
  snug hex pockets in the underside and fixed with a drop of CA (thread crest bore 4.13-4.33 mm locates a
  4.0 mm bit); without nuts the 4.6 mm printed holes still serve as awl / pencil marking holes. The V notches
  at both plate ends are on the screw line: set them on a chalk line / the previous screw row over the joist.
  The jig spaces the boards only where it sits: print 2-3 (or use 5 mm scrap) for the neighbouring joists.
Why print: passes (b) worth the cost and (c) jig that positions many items - bought decking drilling/spacing
  jigs cost roughly EUR 10-25 (estimate, not looked up) against ~EUR 0.5 of PETG, and it sets hundreds of screws.
Environment: outdoors on site for the duration of a build (sun, damp, sawdust, drops) -> PETG (tough, mild UV
  is fine for a tool that is not left outside for years; ASA not needed).
Loads: hand tool. Worst case is prying a wedged fin sideways out of a joint: ~30 N at the fin tip (declared in
  META.force, an estimate); drilling thrust goes through the bit into the board, not into the jig. The nut
  is trapped between pocket floor and board while drilling (chip and withdrawal drag push it into the solid
  floor), so the glue only has to carry the nut's own weight when the jig is lifted.
Mechanism: steel nut as drill bush in a hex pocket (docs/mechanisms.md: press/slip fit via clearance(), no
  printed thread). quality "strong" so the 5 mm fin and its root print solid.

Dimensions:
  M5 hex nut across flats 8.0, height 4.0 (DIN 934) to 4.7 (ISO 4032)   MEASURED (./cad objects m5-nut, ISO 4032)
  M5 nut thread bore (minor dia, 6H) 4.134-4.334 -> guides a 4.0 bit    MEASURED (ISO 965-1 standard)
  pilot drill 4.0 mm for 5 mm decking screws                            MEASURED (standard twist drill size)
  nut pocket depth 4.8 (tallest M5 nut 4.7 sits sub-flush)              MEASURED (derived from the nut standard)
  printed bit passage 4.6 (bit never touches plastic)                   MEASURED (derived: 4.0 bit + 0.6)
  GAP 5.0 fin thickness = joint width                                   MEASURED (free design parameter, no mate)
  EDGE 20.0 screw centre from board edge                                MEASURED (free design parameter, no mate)
  fin depth 15 (shorter than any deck board >= 19 mm, so the plate always sits flat on the boards)
                                                                        MEASURED (free design parameter, no mate)
  plate 80 x 44 x 6.4, fin 40 long                                      MEASURED (free design parameter, no mate)
  root relief grooves R0.8 in the plate underside beside the fin        MEASURED (free design parameter, no mate)
Assumptions: softwood/hardwood boards with a 5 mm joint and screws 20 mm in from the edge (common guidance is
  5-8 mm and 15-25 mm): edit GAP / EDGE (one line each) for other rules, e.g. GAP 7 for wet-laid hardwood.
  Screws are 5 mm with a 4 mm pilot; for a 3 mm pilot use the holes for marking only.
  The hex pocket is 8.10 across flats (deliberately tighter than clearance(8, "press") = 8.2, so the bush
  cannot shift sideways): how tight a real nut (7.8-8.0 across flats) sits depends on the printer
  calibration and was not test-fitted - this cheap first print is its own fit test. Too tight: warm the
  nut with a soldering iron and push it home (the sure fix). Too loose: the CA holds it.
Risks: (1) nut works loose and drops out in the sawdust -> glue it (CA / epoxy), check before each session;
  jig still marks without it. (2) a nut is a short, soft bush (4-4.7 mm long, up to 0.33 mm play): it locates
  the hole START to about +/-0.3 mm but does not hold the drill square - keep the drill upright by eye. Its
  thread crests wear (life in holes is unknown, not tested); when the bit rattles replace the two nuts
  (cents). Use zinc-plated steel nuts, not A2 (galls). Clear chips from under the plate before each move.
  (3) fin snaps off at the root (layers cross it) if the jig is levered out of a tight joint, used to force
  a bowed board, or stepped on -> lift it straight up and straighten bowed boards with a wedge / clamp, not
  with the jig. The root has R0.8 relief grooves cut INTO the plate instead of a fillet, so sharp-edged
  boards still seat against the fin (gap stays 5.0); the strength figure in the report is a rough beam
  estimate whose peak is not at the root. (4) boards with large rounded arrises: the bit starts fine (hole
  is 20 mm in), but check the gap at the board mid-thickness, not the top.
Accept:
  - Two M5 nuts go into the underside pockets by thumb or light vise pressure, sit flush or below the surface
    (plate does not rock on a flat board) and stay in when the jig is shaken (after glue).
  - A 4.0 mm drill bit passes through both bushes by hand without touching the printed plastic.
  - Fin measures 5.0 +/- 0.15 mm thick with calipers; plate sits flat on two boards with the fin in the joint.
  - A drilled test hole is 20 +/- 0.5 mm from the board edge on both sides of the joint.
  - Two boards pushed against the fin leave a joint that a 5 mm drill shank just fits.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Fin tip at z=0, plate on top (boards occupy z < FIN_DEPTH).
META = dict(
    material="PETG",
    quality="strong",
    standing=False,
    loads=[],
    force=[dict(at=(2.5, 0, 0), newtons=30, dir=(-1, 0, 0))],  # prying the fin tip sideways
    print_orientation=(180, 0, 0),  # top face on the bed, fin pointing up: no overhangs, pockets open upward
    supports="off",
    brim="auto",
)

# Parameters
GAP = 5.0             # fin thickness = joint width between boards
EDGE = 20.0           # screw centre distance from the board edge
FIN_DEPTH = 15.0      # how far the fin reaches into the joint
FIN_LEN = 40.0        # fin length along the joint
TIP_CHAMFER = 1.2     # lead-in on the fin tip
PLATE_W = 80.0        # across the joint (X)
PLATE_D = 44.0        # along the joint (Y)
PLATE_T = 6.4         # plate thickness
CORNER_R = 4.0
SLIDE_CHAMFER = 0.6   # underside edge break so it slides over board edges
BED_CHAMFER = 0.4     # top face is the bed face when printed
NUT_AF = 8.0          # M5 nut across flats (obj("m5-nut")["af"])
NUT_CLEAR = 0.10      # total, on the across-flats size: half of clearance(8, "press") on purpose (see Assumptions)
NUT_POCKET = 4.8      # pocket depth from the underside (ISO 4032 M5 nut max 4.7)
BIT_PASS_D = 4.6      # printed passage for the 4.0 mm bit
ENTRY = 0.6           # funnel at the top of each hole
RELIEF_R = 0.8        # root relief groove radius beside the fin (into the plate)
NOTCH = 3.0           # joist centre-line sight notches at the plate ends
TEXT_H = 6.0
TEXT_DEPTH = 0.6
TEXT_X = 21.0         # label centre, each side of the fin (underside)
TEXT_Y = 13.0


def build() -> Part:
    z_bot = FIN_DEPTH            # plate underside = board top surface
    z_top = FIN_DEPTH + PLATE_T

    plate = Pos(0, 0, z_bot) * rounded_box(PLATE_W, PLATE_D, PLATE_T, radius=CORNER_R,
                                           bottom_chamfer=SLIDE_CHAMFER)
    plate = chamfer(plate.edges().group_by(Axis.Z)[-1], BED_CHAMFER)

    fin = Box(GAP, FIN_LEN, FIN_DEPTH + 1.0, align=ON_BED)
    fin = chamfer(fin.edges().group_by(Axis.Z)[0], TIP_CHAMFER)

    part = plate + fin
    hex_r = (NUT_AF + NUT_CLEAR) / 2 / 0.8660254  # circumradius of the snug hex pocket

    for sx in (-1, 1):
        x = sx * (GAP / 2 + EDGE)
        part -= Pos(x, 0, z_bot - 1) * Cylinder(BIT_PASS_D / 2, PLATE_T + 2, align=ON_BED)
        part -= Pos(x, 0, z_bot - 0.01) * extrude(Plane.XY * RegularPolygon(hex_r, 6), NUT_POCKET + 0.01)
        part -= Pos(sx * (GAP / 2 + RELIEF_R), 0, z_bot) * Rot(90, 0, 0) * Cylinder(RELIEF_R, PLATE_D + 2)
        part -= Pos(x, 0, z_top - ENTRY) * Cone(BIT_PASS_D / 2, BIT_PASS_D / 2 + ENTRY + 0.01,
                                                ENTRY + 0.01, align=ON_BED)
        notch = extrude(Plane.XY * Polygon((0, -NOTCH), (0, NOTCH), (-NOTCH, 0), align=None), PLATE_T + 2)
        part -= Pos(sx * PLATE_W / 2, 0, z_bot - 1) * Rot(0, 0, 0 if sx > 0 else 180) * notch

    # Labels are engraved in the underside (faces up when printed -> crisp, no bridged text), one per half.
    for text, sx in ((f"GAP {GAP:g}", -1), (f"EDGE {EDGE:g}", 1)):
        part -= at(sx * TEXT_X, TEXT_Y, z_bot + TEXT_DEPTH, 180, 0, 0) * label(text, size=TEXT_H,
                                                                              depth=TEXT_DEPTH + 0.01)

    return part
