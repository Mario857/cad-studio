"""cabinet-handle-jig: pilot-drilling bar for cabinet handle holes, 64-192 mm pitch, with plug-in edge fence.

Function: places the two screw holes of a furniture handle (or the one hole of a knob) on drawer fronts and
  doors. A flat bar carries one row of pilot holes in a raised 6.5 mm guide rail, mirrored about the centre:
  each labelled pair is one standard handle pitch (64 / 96 / 128 / 160 / 192 mm), the unlabelled centre
  hole is for knobs.
  Flat mode (drawer fronts): draw a centre cross, put the two end notches on the horizontal line and the
  centre notches on the vertical tick, pilot both holes of the pair.
  Fence mode (doors, rows of drawers): push the fence tabs from below into one slot pair of the two wings
  (hole row 20 to 50 mm from the panel edge in 5 mm steps; 20/30/40/50 are labelled), hook the fence over
  the panel edge, slide the centre notch to a pencil tick. Along the edge the jig has no stop: use a tick
  per door, or hold the bar end flush with the panel end (handle centre is then 108 mm from that end).
  Drill a 3 mm pilot AT LOW SPEED through the jig or mark with an awl / transfer punch; drill the final
  5 mm screw hole without the jig.
  Why print: passes (b) + (c) - bought handle drilling templates cost roughly 8-25 EUR (estimate, not looked
  up) against well under 1 EUR of filament, and one print gives every handle of a kitchen the same pitch
  and edge setback.
Environment: indoor workshop, dry, no heat. Material PETG (docs/materials.md "indoor, tougher" and
  "snap-fits / thin flexing arms"): the fence tabs have spring fingers and a pilot bit warms the hole.
Loads: hand pressure only -> no force/loads declared.
Mechanism: plug-in fence = flat comb, two tabs in two slots. Each tab end is a 1.2 mm spring finger
  (free length ~8 mm) with a bump that is 0.25 mm oversize per end: strain 1.5*t*d/L^2 = ~0.75 % nominal,
  ~1.0 % at +0.1 mm print error (docs/mechanisms.md limit ~1 %). Own printed parts on both sides.

Dimensions:
  handle pitches 64 / 96 / 128 / 160 / 192 mm      MEASURED (furniture handle standard, multiples of 32 mm)
  pilot bit 3.0 mm                                 MEASURED (standard drill size; hole printed ~3.2)
  fence setbacks 20 .. 50 mm in 5 mm steps         design choice, no mating part (edge -> hole row)
  bar 216 x 20 x 4 + rail 204 x 8 x 2.5, wings 30 x 47, fence 136 x 13.7 x 2.4, lip 10 below the bar
                                                   design choice
  tab 12 x 2.4 in slot 12.3 x 2.65                 own parts (SLOT_END_CLEAR / SLOT_CLEAR, covered by --sweep)
  Nothing guessed: every mating dimension is a standard or an own printed part.
Assumptions: panels >= 12 mm thick (lip is 10 mm); handle screws are M4 in a 5 mm final hole, so a
  +-0.5 mm pitch error is absorbed; setbacks between the 5 mm steps (e.g. the exact centre of a shaker
  stile) are done in flat mode on a pencil line. The fence datum is the slot wall away from the row: the
  setback is FENCE_T behind it and does not depend on the clearance.
Risks: (1) PETG shrink / warp (0.2-0.4 %) shortens the 192 pitch by up to ~0.5 mm and no brim holds the
  bar ends -> found by Accept 1 and 5 on scrap before any door is drilled; fix with ./cad calibrate or
  brim="on". (2) Drilling at speed melts and ovals the pilot holes -> bit wobbles in the rail; drill slowly,
  reprint when worn. (3) Spring-finger bumps print too tight or too loose -> fence will not seat or drops
  when the jig is lifted; sand the bumps or add tape; accuracy is unaffected because the lip is pushed
  against the datum wall in use. (4) Fence can rock ~4 deg in the slot when not pressed against the edge,
  and an eased panel edge shifts the setback by a few tenths -> press the jig down and toward the edge.
  (5) Eleven look-alike holes 16 mm apart: a mismatched pair gives a wrong pitch -> read the engraved
  number at BOTH holes, or tape over the unused ones.
Accept:
  1. Centre-to-centre of the two "128" holes measures 128 +-0.3 mm and of the "192" holes 192 +-0.5 mm.
  2. A 3 mm drill bit passes through all 11 holes by hand; sideways play at the bit tip <= 0.3 mm.
  3. Fence tabs push into each of the 7 slot pairs by hand, sit flush under the bar, stay in when the jig is
     lifted and shaken, and pull out again by hand.
  4. Fence in "30": two pilot holes drilled in scrap sit 30 +-0.5 mm from the edge and a real handle's
     screws drop into them after opening to 5 mm.
  5. Bar lies flat on a table: gap under any point < 0.5 mm.
Print layout: build() returns [bar, fence] placed flat as printed (not in use positions), labels up.
"""

from build123d import *

from cadlib import *

# Coordinates = print layout (both parts flat; bar underside = face that lies on the panel), Z up, mm.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation="auto",
    supports="off",
    brim="auto",
)

# --- Parameters -------------------------------------------------------------------------------------
PITCHES = (64, 96, 128, 160, 192)   # MEASURED handle hole pitches (mm), each drilled at +-pitch/2
PILOT_D = 3.0                       # MEASURED pilot drill bit
PILOT_CLEAR = 0.2                   # diametral play for the bit in the printed hole
T = 4.0                             # bar / wing thickness
BAR_L = 216.0                       # 192 + 2 x 12 end margin
BAR_Y_POS = 12.0                    # bar edge on the label side of the hole row (row is y = 0)
BAR_Y_NEG = 8.0                     # bar edge on the wing side
RAIL_L = 204.0                      # raised drill-guide rail over the hole row
RAIL_W = 8.0
RAIL_H = 2.5                        # guide length = T + RAIL_H = 6.5 mm (> 2 x bit diameter)
NOTCH_D = 2.5                       # depth of the 90 deg alignment V-notches
LINE_W = 0.8                        # engraved centre line
LABEL_SIZE = 7.0                    # ~5.2 mm tall digits
LABEL_DEPTH = 0.6
LABEL_Y = 6.6                       # label placement above the row (digits span ~4.7 .. 9.9)
HOLE_LEAD = 0.6                     # top countersink that centres an awl / bit
FOOT = 0.4                          # elephant-foot relief at the bed face of holes and slots

SETBACKS = (20, 25, 30, 35, 40, 45, 50)       # panel edge -> hole row, one slot pair each
SETBACK_LABELS = (20, 30, 40, 50)
WING_X = 52.0                       # wing centre (+-x)
WING_W = 30.0
WING_MARGIN = 3.0                   # material beyond the last slot
FENCE_T = 2.4                       # fence plate thickness (printed in Z, 12 layers -> accurate)
LIP_H = 10.0                        # fence lip below the bar underside
TAB_X = 58.0                        # tab / slot centre (+-x)
TAB_L = 12.0
TAB_H = T - 0.3                     # tab ends 0.3 below the wing top
TAB_TIP = 0.6                       # lead-in chamfer on the tab corners
SLOT_CLEAR = 0.25                   # slot width beyond FENCE_T, all on the row side (datum = far wall)
SLOT_END_CLEAR = 0.15               # per tab end
FINGER_T = 1.2                      # spring finger at each tab end
SLIT_W = 1.0                        # slits that free the finger (inner from the tip, outer from the shoulder)
SLIT_BELOW = 6.0                    # slit depth below the shoulder -> finger free length ~8 mm
BUMP_R = 0.6
BUMP_OUT = 0.4                      # bump protrusion: 0.25 interference per end at nominal
FENCE_END = 4.0                     # fence body beyond the tabs
FENCE_Y0 = BAR_Y_POS + 5.0          # print layout: fence lies beside the bar

GUIDE_H = T + RAIL_H
WING_Y_END = -(max(SETBACKS) + FENCE_T + WING_MARGIN)
FENCE_L = 2 * TAB_X + TAB_L + 2 * FENCE_END


def _vnotch(x, y, rz):
    """90 deg V cutter, apex at (x, y), opening along local +Y rotated by rz."""
    d = NOTCH_D + 1.0
    tri = Polygon((0, 0), (d, d), (-d, d), align=None)  # CCW so the extrude goes +Z
    return Pos(x, y, -0.5) * Rot(0, 0, rz) * extrude(Plane.XY * tri, T + 1)


def _pilot(x):
    r = hole_d(PILOT_D + PILOT_CLEAR) / 2
    cut = Pos(x, 0, -0.5) * Cylinder(r, GUIDE_H + 1, align=ON_BED)
    cut += Pos(x, 0, -0.01) * Cone(r + FOOT, r, FOOT, align=ON_BED)
    cut += Pos(x, 0, GUIDE_H - HOLE_LEAD + 0.01) * Cone(r, r + HOLE_LEAD, HOLE_LEAD, align=ON_BED)
    return cut


def _slot(x, setback):
    """Slot for one fence tab. Datum wall at y = -(setback + FENCE_T); clearance on the row side."""
    lx = TAB_L + 2 * SLOT_END_CLEAR
    ly = FENCE_T + SLOT_CLEAR
    yc = -(setback + FENCE_T) + ly / 2
    cut = Pos(x, yc, -0.5) * Box(lx, ly, T + 1, align=ON_BED)
    flare = loft([
        Plane.XY * Rectangle(lx + 2 * FOOT, ly + 2 * FOOT),
        Plane.XY.offset(FOOT) * Rectangle(lx, ly),
    ])
    return cut + Pos(x, yc, -0.01) * flare


def _bar() -> Part:
    bar_w = BAR_Y_POS + BAR_Y_NEG
    outline = Pos(0, (BAR_Y_POS - BAR_Y_NEG) / 2) * Rectangle(BAR_L, bar_w)
    wing_len = -WING_Y_END - BAR_Y_NEG + 1.0
    for sx in (-1, 1):
        outline += Pos(sx * WING_X, WING_Y_END + wing_len / 2) * Rectangle(WING_W, wing_len)
    part = extrude(Plane.XY * outline, T)
    part = fillet(part.edges().filter_by(Axis.Z), 2.0)
    part = chamfer(part.edges().group_by(Axis.Z)[0], 0.4)

    # raised drill-guide rail over the hole row
    rail = Box(RAIL_L, RAIL_W, RAIL_H + 0.5, align=ON_BED)
    rail = chamfer(rail.edges().group_by(Axis.Z)[-1], 0.6)
    part += Pos(0, 0, T - 0.5) * rail

    # alignment notches: centre (both long edges) and row axis (both ends)
    part -= _vnotch(0, BAR_Y_POS - NOTCH_D, 0)
    part -= _vnotch(0, -BAR_Y_NEG + NOTCH_D, 180)
    part -= _vnotch(BAR_L / 2 - NOTCH_D, 0, -90)
    part -= _vnotch(-BAR_L / 2 + NOTCH_D, 0, 90)
    # engraved centre line: on the bar both sides of the rail, and across the rail top
    y_rail = RAIL_W / 2 + 0.6
    for y0, y1 in ((y_rail, BAR_Y_POS), (-BAR_Y_NEG, -y_rail)):
        part -= Pos(0, (y0 + y1) / 2, T - LABEL_DEPTH) * Box(LINE_W, y1 - y0, LABEL_DEPTH + 0.1, align=ON_BED)
    part -= Pos(0, 0, GUIDE_H - LABEL_DEPTH) * Box(LINE_W, RAIL_W + 1, LABEL_DEPTH + 0.1, align=ON_BED)

    # pilot holes + pitch labels
    part -= _pilot(0)
    for p in PITCHES:
        for sx in (-1, 1):
            part -= _pilot(sx * p / 2)
            part -= Pos(sx * p / 2, LABEL_Y, T - LABEL_DEPTH) * label(str(p), size=LABEL_SIZE, depth=LABEL_DEPTH + 0.1)

    # fence slots on both wings, every second one labelled
    for s in SETBACKS:
        for sx in (-1, 1):
            part -= _slot(sx * TAB_X, s)
    for s in SETBACK_LABELS:
        for sx in (-1, 1):
            lx = sx * (WING_X - WING_W / 2 + 6.0)
            part -= Pos(lx, -(s + FENCE_T / 2) - 0.7, T - LABEL_DEPTH) * label(
                str(s), size=LABEL_SIZE, depth=LABEL_DEPTH + 0.1)
    return part


def _fence() -> Part:
    """Flat comb: lip body + two tabs. Local y = insertion direction (tabs up into the wings)."""
    h = TAB_H
    c = TAB_TIP
    tab = Polygon(
        (-TAB_L / 2, -1.0), (TAB_L / 2, -1.0), (TAB_L / 2, h - c), (TAB_L / 2 - c, h),
        (-TAB_L / 2 + c, h), (-TAB_L / 2, h - c), align=None)
    outline = Pos(0, LIP_H / 2) * RectangleRounded(FENCE_L, LIP_H, 1.5)
    for sx in (-1, 1):
        outline += Pos(sx * TAB_X, LIP_H) * tab
    part = extrude(Plane.XY * outline, FENCE_T)
    part = chamfer(part.edges().group_by(Axis.Z)[0], 0.4)

    y_root = LIP_H - SLIT_BELOW
    for sx in (-1, 1):
        for ex in (-1, 1):
            x_end = sx * TAB_X + ex * TAB_L / 2
            # inner slit: open at the tab tip; outer slit: open at the shoulder -> 1.2 mm free finger
            x_in = x_end - ex * (FINGER_T + SLIT_W / 2)
            x_out = x_end + ex * SLIT_W / 2
            for xs, y_top in ((x_in, LIP_H + h + 1.0), (x_out, LIP_H + 1.0)):
                length = y_top - y_root + SLIT_W / 2
                slit = Pos(xs, y_root - SLIT_W / 2 + length / 2) * Rot(0, 0, 90) * SlotOverall(length, SLIT_W)
                part -= Pos(0, 0, -0.5) * extrude(Plane.XY * slit, FENCE_T + 1)
            # friction bump on the finger's outer face, clear of the chamfered bed face
            bx = x_end + ex * (BUMP_OUT - BUMP_R)
            part += Pos(bx, LIP_H + h / 2, 0.5) * Cylinder(BUMP_R, FENCE_T - 1.0, align=ON_BED)
    return Pos(0, FENCE_Y0, 0) * part


def build():
    return [_bar(), _fence()]
