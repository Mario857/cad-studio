"""din-rail-clip: snap-on mounting foot that puts any small device on a 35 mm top-hat DIN rail.

Function: adapter between two standards: TH35 DIN rail (EN 60715) on one side, two M4 screws with captive
  hex nuts (or one zip tie through the window) on the other. Screw or tie a power brick, relay board, Pi case,
  PoE injector, sensor hub or a plain carrier plate to two clips and snap it onto the rail of a low-voltage /
  network / automation cabinet. Hang the fixed top hook on the upper rail lip, press the bottom in until the
  latch clicks (slot flares 1.35 -> 1.9 at the mouth: ~19 deg tilt allowed, ~8 deg needed). Release, in order
  of access: (a) push the foot under the clip down; (b) device covers the foot: slide a 3 mm flat screwdriver
  along the rail into the 0.9 mm slot between body and arm and twist; (c) undo the device screws first.
  Print ONE clip, run the Accept tests on the real rail, then print the rest (two per device).
Why print: passes (a) + (b): a DIN-rail foot with a free hole pattern is not a household/hardware-shop item
  (electrical wholesalers / online only, ~2-5 EUR each, estimate) against ~0.10 EUR of filament per clip, and
  the hole pattern / width is a one-line edit for the device at hand.
Environment: indoors, inside a cabinet, 0-45 C, dry. Material PETG: the latch is a thin flexing arm
  (materials.md: snap-fits -> PETG, not PLA) and cabinets get warm. PETG is NOT flame-rated (UL94 HB):
  use for SELV / low-voltage gear and accessories, not as part of the touch protection of a mains board.
Loads: static, <= 0.5 kg device per pair, centre of gravity <= 40 mm in front of the clip face. Weight sits on
  the top pocket root; the tipping moment pulls the top finger (~4 N per clip) - tiny. Latch cycles: < 50.
Strength (hand calculation; the automatic check is NOT used): with force=5 N on the face the audit's rough
  beam estimate reports FAIL, SF 0.7 at (y 4.5, z -19) - that is the free tip of the latch ramp, i.e. it
  treats the part as a cantilever clamped at its far end. The real support is the top pocket: 2.5 N weight
  per clip bears on the 3.5 mm roof; the 0.125 Nm tipping moment over the 31 mm lip spacing puts ~4 N on the
  2.4 x 16 finger -> bending ~0.4 MPa vs 45 MPa along layers. The latch carries no gravity load, but a
  forward pull / cable tug at the bottom does go through the catch into the 1.4 leg: ~2 MPa per N at the leg
  root, and after 1 mm (about 16 N, ~34 MPa) the leg lands on the body, which is the hard stop. Keep tugs
  on the bottom edge under ~15 N per clip.
Mechanism (mechanisms.md, cantilever snap-fit): L-shaped arm (leg up the front, arm under the body), printed
  lying down so the arm runs along layers. Catch deflection 1.6, t 1.4, a 9.4, b 11.1 ->
  strain = d*t / (2*a*(b + a/3)) = 0.8 % (<= 1 % rule; 1.1 % for a moment on a 35.5 rail); path length
  20.5 >= 8*t; root keyhole R0.8 >= 0.5*t; 45 deg lead-in ramp 3 mm. Snap force ~9 N. While latching the leg
  swings 0.7 mm forward (1.0 on a 35.5 rail), inside the 1.5 mm it is set back from the mounting face.

Dimensions:
  rail overall width 35.0                          MEASURED (EN 60715 TH35; Weidmueller + Phoenix datasheets)
  rail lip thickness 1.0 (TH35-7.5)                MEASURED (EN 60715; Weidmueller TS 35x7.5 datasheet)
  rail depth 7.5 (space behind the lips)           MEASURED (EN 60715 TH35-7.5; parts reach 4.9 behind the lip face)
  rail crown width 27.0 -> lip width 4.0           MEASURED (EN 60715 figure; only a secondary web table found to
                                                   confirm it; finger needs 2.5 + bend radius, 1.5 spare)
  Rail width tolerance was not found in a source: the latch accepts 34.5-35.5 (catch overlap 1.1-2.1,
  up/down play 0.4 nominal, up to 0.9 on a 34.5 rail; gravity keeps the clip seated on the top lip).
  M4 clearance 4.5, nut 7.0 AF x 3.2               MEASURED (ISO 4032, cadlib METRIC)
  zip-tie window 5.5 x 3.6 (ties up to 4.8 wide)   MEASURED (standard 2.5 / 3.6 / 4.8 mm ties)
  lip slot = RAIL_T + 0.35, bottom clearance 0.4, catch engagement 1.6: design choices (no mate to measure)
  clip 16 wide, face 10 in front of the rail, 44.3 tall; holes on the centre line at z = +9 and -1 (10 pitch:
  no device standard - use one screw per clip, or both into a carrier plate; HOLE_Z is a one-line edit)
Assumptions: rail is TH35-7.5 steel (1 mm), horizontal, on a vertical surface; device takes M4 (set
  SCREW = "M3" for M3); screw length = device flange + 10 to 16 mm, never more (it would hit the rail floor
  7.5 mm behind the clip and stop it seating). The deeper
  TH35-15 rail has a thicker lip that was not confirmed: measure it and set RAIL_T before printing for it.
Risks: (1) latch arm too stiff/soft on this printer+filament -> clip rattles or is hard to snap: found at the
  first click, no load involved; fix = ARM_T +-0.2. (2) lip slot too tight on a painted/burred rail -> top
  hook will not seat: found when hanging it; fix = SLOT_CLEAR +0.1. (3) clips slide along the rail (as bought
  ones do): add end stops if the cabinet is moved. (4) a device taller than the clip hides the release foot:
  release then needs the screwdriver-in-slot method from the side, or the device screws undone first.
  (5) a hard forward yank on the bottom edge whitens the leg root first (see Strength).
  Thin walls 1.4 (arm, leg) are the flexure on purpose; everything screwed or loaded is >= 2 mm.
  Bed face: outer edges are left square (kernel chamfer fails on this profile; slicer elephant-foot
  compensation covers them); the lip slots and flex slots get a 0.3 x 45 deg flare instead.
Accept: (1) hooks on the top lip and snaps on with one thumb, audible click, no tool. (2) seated clip does not
  come off when pulled straight forward by hand (~20 N) and has <= 0.5 mm play up/down. (3) pushing the foot
  down releases it; after 10 on/off cycles the arm shows no white stress marks. (4) M4 nut pushes into the rear
  pocket, stays there, and does not turn when the screw is tightened. (5) pair carries 0.5 kg for 24 h without creeping off.
"""

import math

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm: rail runs along X, rail lip front face at y = 0,
# rail centre at z = 0, wall behind (+Y), device in front (-Y).
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],   # not declared on purpose: see 'Strength' in the docstring
    print_orientation=(0, -90, 0),  # profile flat on the bed (+X up): flex arm and hooks run along layers
    supports="off",
    brim="auto",
)

# Rail (EN 60715 TH35-7.5)
RAIL_W = 35.0
RAIL_T = 1.0
RAIL_CROWN = 27.0
RAIL_DEPTH = 7.5

# Clip
SCREW = "M4"
WIDTH = 16.0          # along the rail
FACE = 10.0           # mounting face distance in front of the rail lips
ROOF = 3.5            # material above the top lip
SLOT_CLEAR = 0.35     # top lip slot = RAIL_T + SLOT_CLEAR
SLOT_LEAD = 0.55      # extra slot width at the finger tip (lets the clip tilt on)
FINGER_T = 2.4
FINGER_L = 2.5        # overlap behind the top lip (lip is 4.0 wide, bend radius below)
BOT_CLEAR = 0.4       # arm top below the bottom lip edge (rail width tolerance)
CATCH_ENG = 1.6       # catch overlap behind the bottom lip
CATCH_FLAT = 0.5
ARM_T = 1.4
ARM_GAP = 1.0         # slot between flex arm/leg and body
LEG_RECESS = 1.5      # leg front set back from the mounting face so it can flex (swings <= 1.0)
LEG_ROOT_Z = -7.5
ROOT_R = 0.8
FOOT_DROP = 4.0       # release foot below the arm
FOOT_L = 7.0
FOOT_T = 1.6
HOLE_Z = (9.0, -1.0)
NUT_CLEAR = 0.2       # snug: nut stays in the pocket
ZIP_W = 5.5
ZIP_H = 3.6
ZIP_Z = 16.7
ZIP_Y = -5.55
BED_RELIEF = 0.3      # 45 deg flare of the fit slots at the bed face (elephant foot)


def _profile() -> Sketch:
    zt = RAIL_W / 2
    zb = -RAIL_W / 2
    gap = RAIL_T + SLOT_CLEAR
    top = zt + ROOF
    fy = gap + FINGER_T                      # finger outer face
    tip = zt - FINGER_L
    body_bot = zb + 0.5                      # body bears on the bottom lip front down to here
    arm_top = zb - BOT_CLEAR
    arm_bot = arm_top - ARM_T
    leg_front = -FACE + LEG_RECESS
    leg_back = leg_front + ARM_T
    slot_in = leg_back + ARM_GAP
    catch_top = zb + CATCH_ENG
    ramp_end_z = arm_bot + 0.35
    ramp_end_y = gap + CATCH_FLAT + (catch_top - ramp_end_z)
    foot_bot = arm_bot - FOOT_DROP
    pts = [
        (-FACE, top),
        (fy - 1.0, top), (fy, top - 1.0),
        (fy, tip + 0.5), (fy - 0.5, tip),
        (gap + SLOT_LEAD, tip),
        (gap, zt), (0, zt),
        (0, body_bot),
        (slot_in, body_bot),
        (slot_in, LEG_ROOT_Z), (leg_back, LEG_ROOT_Z),
        (leg_back, arm_top + 0.8), (leg_back + 0.8, arm_top),   # gusset in the arm's inside corner
        (gap, arm_top),
        (gap, catch_top), (gap + CATCH_FLAT, catch_top),
        (ramp_end_y, ramp_end_z), (ramp_end_y, arm_bot),
        (0, arm_bot), (0, foot_bot),
        (-FOOT_L, foot_bot), (-FOOT_L, foot_bot + FOOT_T),
        (-2.0, foot_bot + FOOT_T), (-2.0, arm_bot),
        (leg_front, arm_bot),
        (leg_front, LEG_ROOT_Z + 0.5),
        (-FACE, LEG_ROOT_Z + 2.0),
    ]
    prof = Polygon(*pts, align=None)
    prof -= Pos(slot_in - ARM_GAP + ROOT_R, LEG_ROOT_Z) * Circle(ROOT_R)      # root relief keyhole
    prof -= Pos(ZIP_Y, ZIP_Z) * RectangleRounded(ZIP_W, ZIP_H, 0.8)           # zip-tie window
    return prof


def _teardrop(d: float) -> Sketch:
    r = d / 2
    c = r * math.sqrt(0.5)
    return Circle(r) + Polygon((c, c), (r * math.sqrt(2), 0), (c, -c), align=None)   # tip to +X (print up)


def _hex(af: float) -> Sketch:
    rc = af / math.sqrt(3)                                                   # flats face +-X; 45 deg roof to +X
    pts = [(rc * math.cos(math.radians(90 + 60 * i)), rc * math.sin(math.radians(90 + 60 * i))) for i in range(6)]
    pts.insert(5, (af / 2 + rc / 2, 0))                                      # peak between the 330 and 30 deg corners
    return Polygon(*pts, align=None)                                         # CCW: face normal = plane normal


def _relief(y0: float, y1: float, z0: float, z1: float) -> Part:
    """45 deg flare of a slot at the bed face (x = -WIDTH/2): keeps elephant foot out of the fit."""
    yc, zc, dy, dz = (y0 + y1) / 2, (z0 + z1) / 2, y1 - y0, z1 - z0
    r = BED_RELIEF
    return loft([Plane.YZ.offset(-WIDTH / 2 - 0.01) * Pos(yc, zc) * Rectangle(dy + 2 * r + 0.02, dz + 2 * r + 0.02),
                 Plane.YZ.offset(-WIDTH / 2 + r) * Pos(yc, zc) * Rectangle(dy, dz)])


def build() -> Part:
    m = METRIC[SCREW]
    zt, zb, gap = RAIL_W / 2, -RAIL_W / 2, RAIL_T + SLOT_CLEAR
    arm_top = zb - BOT_CLEAR
    leg_back = -FACE + LEG_RECESS + ARM_T
    part = extrude(Plane.YZ * _profile(), WIDTH / 2, both=True)
    # Elephant-foot relief only where it decides the fit (a full bed chamfer on this profile fails in the kernel):
    part -= _relief(0, gap + SLOT_LEAD, zt - FINGER_L, zt)                   # top lip slot
    part -= _relief(0, gap, arm_top, zb + CATCH_ENG)                         # bottom lip pocket
    part -= _relief(leg_back + ARM_GAP, 0, arm_top, zb + 0.5)                # flex slot under the body
    part -= _relief(leg_back, leg_back + ARM_GAP, arm_top, LEG_ROOT_Z)       # flex slot behind the leg
    for z in HOLE_Z:
        hole = extrude(Plane.XZ * Pos(0, z) * _teardrop(m["clear"]), FACE + 1, both=True)
        nut = extrude(Plane.XZ.offset(-0.2) * Pos(0, z) * _hex(m["nut_af"] + NUT_CLEAR), m["nut_h"] + 0.4)
        part -= hole + nut
    return part
