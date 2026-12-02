"""shelf-pin-jig: System 32 drilling jig for 5 mm shelf-pin holes (5 guides, 32 mm pitch, 37 mm setback) + index pin.

Function: hook the fence over the front (or back) edge of a cabinet side, clamp on the rail top between two
  guides, drill through the five guide bores with a 5 mm brad-point bit, then move the jig along, push the
  index pin through the first guide into the last drilled hole and drill the next four. Rows of any length
  stay on pitch and parallel to the edge.
  Start reference (this is what keeps shelves level): butt the jig END against a straight scrap block held
  across the bottom end of the panel (first hole = 16 mm from the end), or against a spacer block of any
  length; use the SAME start on all four rows. Windows and V notches are only for sighting a pencil line.
  Why print: passes (c) tool that multiplies value (printed once, positions every shelf-pin hole of every
  cabinet) and (b) worth the cost; bought alternative = shelf-pin drilling jig, roughly 15-30 EUR (estimate).
Environment: indoor workshop, dry, drill friction heat and chips -> PETG (tougher and ~20 C more heat
  margin than PLA, docs/materials.md "Indoor, tougher, mild heat").
Loads: hand/clamp pressure only; side load of a wandering drill bit on the guide wall (a few N). No force= check.
Mechanism: none (rigid one-piece jig + loose pin).

Dimensions:
  hole pitch 32.0            MEASURED (System 32 cabinet standard)
  hole setback from edge 37.0  MEASURED (System 32 front-row standard, edge -> hole centre)
  drill / shelf pin dia 5.0  MEASURED (System 32 standard; 5 mm shelf supports)
  guide bore 5.1 target (model hole_d(5.1) = 5.3)  derived from the MEASURED 5.0 drill + 0.1; a printed fit,
    self-correcting: if it prints tight the bit reams it, see Risks 2
  index pin shank 4.9        derived from the MEASURED 5.0 hole - 0.1; D-section, sand the round if tight
  end margin 16.0 = pitch/2  design choice (jig ends are half a pitch from the end holes)
  guide length 12 (10 full bore + 2 mm chip gullet on the window side), fence drop 8 (boards >= 12 mm),
    fence 3 thick, sole 4, rail 12 wide  design choices, none of them mates with anything.
Assumptions: 5 mm holes are wanted (not 3 mm or 1/4"); boards are >= 12 mm thick with a square edge;
  a brad-point (wood) bit is used; the user sets the hole depth with a drill stop collar or tape flag:
  bit protrusion = guide length 12 + hole depth (typically 12 + 13 = 25 mm).
Print: flipped (top face on the bed), everything grows upward, zero supports. Guide entries are countersunk
  (keeps elephant foot out of the bores). The pin prints lying on its flat so layers run along the shank.
  A 1 mm relief groove in the fence/sole corner clears edge-band burrs; chip gullets under the rail let
  chips escape into the windows instead of lifting the jig.

Risks:
  1. NO DEPTH STOP in the jig: drilling through a 16-18 mm panel scraps it. Set a collar/tape at 25 mm first.
  2. Guide bores are consumables: PETG, about 2:1 guide length, brad-point spurs shave it on every pass.
     Expect roughly one or two cabinets (life is an estimate, not tested); when the bit visibly wobbles in a
     guide, reprint (EUR 0.6). Enter the guide with the drill stopped, medium speed, lift to clear chips.
     Bores may print tight: ream once with the 5 mm bit off the work before first use.
  3. Index slop is 0.2-0.4 mm per reposition (4.9 pin, ~5.1 guide, 5.0+ hole) and accumulates. It does not
     tilt shelves as long as all rows start from the same reference and are indexed in the same direction.
     A steel 5 mm shelf pin or a second 5 mm bit shank indexes tighter than the printed pin.
  4. PETG shrink can put the absolute pitch off by 0.1-0.3 mm over the 128 mm span; every row gets the
     same error, so shelves stay level, but check before relying on it for 32 mm hinge-plate hardware.
  5. Jig must be clamped or held hard: fence tight on the edge, sole and rail flat on the face. A bowed
     print (lay it on a flat surface: no rocking) or chips under the rail shift the setback. Brush off chips
     before each reposition. Setback is fixed at 37 mm (edit SETBACK for other hardware).

Accept:
  - before use: jig lies flat on a table without rocking; a 5 mm bit turns freely by hand in all five
    guides after one reaming pass
  - on scrap: neighbouring holes 32.0 +/- 0.3 mm centre to centre; hole edge to board edge 34.5 +/- 0.3 mm
    (= 37 - 2.5)
  - after one reposition with the index pin, hole 1 to hole 9 measures 256 +/- 0.8 mm
  - two rows drilled from the same end reference: a shelf on four pins does not rock
  - index pin pushes through a guide into a drilled hole by finger pressure and pulls out again
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. X along the board edge, Y from the edge into the board.
# Board face is the plane z = FENCE_DROP, board edge is the plane y = 0.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(180, 0, 0),  # top face on the bed: flat first layer, no supports
    supports="off",
    brim="auto",
)

# Parameters -- System 32 standard (MEASURED)
PITCH = 32.0          # hole centre to centre
SETBACK = 37.0        # board edge to hole centre
DRILL_D = 5.0         # drill bit / shelf pin diameter
N_HOLES = 5

# Parameters -- fits
GUIDE_CLEAR = 0.1     # running clearance drill-in-guide (diametral)
PIN_UNDER = 0.1       # index pin shank is this much under DRILL_D

# Parameters -- free design choices (no mating)
END_MARGIN = PITCH / 2
GUIDE_LEN = 12.0      # jig thickness on the board = drill guide length
CHIP_W = 6.0          # chip gullet under the rail, window side of each guide
CHIP_H = 2.0
RAIL_W = 12.0
FENCE_T = 3.0
FENCE_DROP = 8.0      # how far the fence hangs below the board face
SOLE_W = 4.0          # strip next to the fence that also rests on the board (stops rocking)
RUNG_W = 8.0
RUNG_T = 3.2
CORNER_RELIEF = 1.0   # groove in the fence/sole corner for edge-band burrs and dust
CSK = 1.0             # countersink at the guide entry
NOTCH = 1.5           # V notch depth marking each hole centre line
BED_CHAMFER = 0.4
PIN_HEAD_D = 12.0
PIN_HEAD_H = 3.0
PIN_INTO_BOARD = 5.0
PIN_FLAT_AT = 1.5     # flat (bed face of the lying pin) this far from the pin axis: sides <= 40 deg overhang
LABEL = "SYSTEM 32 - 37 mm - D5"
LABEL_SIZE = 6.0
LABEL_DEPTH = 0.6

LENGTH = (N_HOLES - 1) * PITCH + 2 * END_MARGIN
Z_FACE = FENCE_DROP               # board face
Z_TOP = FENCE_DROP + GUIDE_LEN    # jig top (bed face when printed)
HOLE_X = [(i - (N_HOLES - 1) / 2) * PITCH for i in range(N_HOLES)]
RUNG_X = [(a + b) / 2 for a, b in zip(HOLE_X, HOLE_X[1:])] + [
    -LENGTH / 2 + RUNG_W / 2, LENGTH / 2 - RUNG_W / 2]
RAIL_Y0 = SETBACK - RAIL_W / 2
ALIGN_MIN = (Align.CENTER, Align.MIN, Align.MIN)


def _jig() -> Part:
    fence = Pos(0, -FENCE_T, 0) * Box(LENGTH, FENCE_T, Z_TOP, align=ALIGN_MIN)
    sole = Pos(0, 0, Z_FACE) * Box(LENGTH, SOLE_W, GUIDE_LEN, align=ALIGN_MIN)
    rail = Pos(0, RAIL_Y0, Z_FACE) * Box(LENGTH, RAIL_W, GUIDE_LEN, align=ALIGN_MIN)
    body = fence + sole + rail
    for x in RUNG_X:
        body += Pos(x, SOLE_W - 1, Z_TOP - RUNG_T) * Box(RUNG_W, RAIL_Y0 - SOLE_W + 2, RUNG_T, align=ALIGN_MIN)
    # bed-face (top) edges: elephant-foot chamfer
    body = chamfer(body.edges().group_by(Axis.Z)[-1], BED_CHAMFER)
    # corner relief where the board arris sits
    body -= Pos(0, 0, Z_FACE) * Box(LENGTH, CORNER_RELIEF, CORNER_RELIEF, align=ALIGN_MIN)
    guide_d = hole_d(DRILL_D + GUIDE_CLEAR)
    for x in HOLE_X:
        body -= Pos(x, SETBACK, Z_FACE - 1) * Cylinder(guide_d / 2, GUIDE_LEN + 2, align=ON_BED)
        body -= Pos(x, SETBACK, Z_TOP - CSK) * Cone(guide_d / 2, guide_d / 2 + CSK, CSK, align=ON_BED)
        # chip gullet: open towards the window
        body -= Pos(x, RAIL_Y0 - 1, Z_FACE - 1) * Box(CHIP_W, RAIL_W / 2 + 1, CHIP_H + 1, align=ALIGN_MIN)
        # V notch on the outer rail face at each hole centre line
        body -= Pos(x, RAIL_Y0 + RAIL_W, Z_FACE - 1) * Rot(0, 0, 45) * Box(
            NOTCH * 1.414, NOTCH * 1.414, GUIDE_LEN + 2, align=ON_BED)
    # label on the outer fence face, reads upright from the front when the jig lies on a board
    text = Pos(0, -FENCE_T + LABEL_DEPTH, Z_TOP / 2) * Rot(90, 0, 0) * label(LABEL, LABEL_SIZE, LABEL_DEPTH)
    body -= text
    return body


def _pin() -> Part:
    # built along +Z, flat cut on the -Y side, then laid down: axis -> +Y, flat -> top (bed face when printed)
    shank_len = GUIDE_LEN + PIN_INTO_BOARD
    shank_r = (DRILL_D - PIN_UNDER) / 2
    head = Cylinder(PIN_HEAD_D / 2, PIN_HEAD_H, align=ON_BED)
    shank = Pos(0, 0, PIN_HEAD_H - 0.01) * Cylinder(shank_r, shank_len + 0.01, align=ON_BED)
    shank = chamfer(shank.edges().group_by(Axis.Z)[-1], 0.6)
    pin = head + shank
    pin -= Pos(0, -PIN_FLAT_AT - 50, 0) * Box(100, 100, 100)
    pin = Rot(-90, 0, 0) * pin
    total = PIN_HEAD_H + shank_len
    # parked in the window over hole 4's centre line, clear of rungs, sole and rail
    return Pos(HOLE_X[3], (SOLE_W + RAIL_Y0) / 2 - total / 2, Z_TOP - PIN_FLAT_AT) * pin


def build() -> list:
    return [_jig(), _pin()]
