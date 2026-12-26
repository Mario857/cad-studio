"""screw-hook-driver: drill/spanner driver that spins cup hooks, screw eyes and L-hooks into wood.

Function: a slotted nose on an M6 screw. The loop of a screw hook / screw eye drops into the slot, the
  M6 screw goes in a drill chuck (or take a 10 mm spanner / 5 mm hex bit on its head), and the hook is driven
  in seconds instead of being twisted in by fingers or with a nail through the eye. Two slot widths: thin
  hooks slide to the bottom of the narrow slot (well guided), thick eyes sit in the wider mouth.
  Why print: passes (b) worth the cost + (a) not a shop item: steel "cup hook driver" bits are sold online
  for roughly EUR 5-10 (estimate, not looked up per shop) and are rarely stocked locally; this is well under
  EUR 1 of PETG plus one M6 screw, two nuts and a washer from the screw box.
Environment: indoor/outdoor hand tool, no heat, short torque bursts -> PETG (tough, good layer bond;
  docs/materials.md "Indoor, tougher"). Quality "strong" (more walls: the prongs and nut pocket carry torque).
Mechanism (docs/mechanisms.md: no printed threads < M8, use nut traps): an M6 nut drops into a top-loaded
  pocket with a V floor (4 of 6 flats bear). The M6 screw is pushed through the closed rear hole (teardrop,
  prints without support) and threaded into that nut until its tip is flush with the nut; a washer + second
  nut on the screw is then tightened against the rear face. The clamp squares the screw to the 12 mm rear
  wall, the trapped nut takes the torque, the jam nut stops the screw running forward into the web.
Loads: torque about X, 1-3 Nm typical (pilot-drilled softwood), short bursts, hundreds of cycles. The hook
  loop pries the two prongs apart: ~250 N sideways on each prong, 8 mm from the nose, at 3-4 Nm.
  Hand calc (solid section, prong 11.2 thick x 24 high at the slot root, I ~2300 mm4, Z ~390-450 mm3):
  M = 250 N x 20 mm = 5 Nm -> 11-13 MPa, ~20 MPa with the notch factor of the rounded root, vs ~45 MPa
  for PETG along the layers -> safety factor ~2.3 at 3-4 Nm, > 4 at 1-2 Nm.
  META force is deliberately NOT set: the audit's rough beam estimator treats the whole body as one
  cantilever and reported 380-900 MPa at the chamfer of the REAR face (x ~0.5), which carries no bending
  in use (the two prong forces cancel inside the nose; only torque reaches the rear). Not a usable number.
  Printed lying on its flat (as modelled), so prong bending runs along the layers, not across them.

Dimensions (mm):
  M6 nut across flats 10.0, height 5.0 (ISO 4032, cadlib objects "m6-nut")          MEASURED (standard)
  M6 screw clearance hole 6.6 (cadlib objects "m6-screw")                            MEASURED (standard)
  nut pocket 10.3 wide x 5.6 long (nut + 0.3 slide fit, ISO max height 5.2 + 0.4)     derived from the above
  body 27 wide x 24 high x 52.6 long, long edges chamfered 5; rear wall 12; web 7    free (no mating part)
  slot 28 deep: inner 4.6 wide x 14 (hook wire <= 4 mm), mouth 6.8 wide x 14 (wire <= 6 mm)
    free: a range fit with >= 0.6 clearance, not a fit to one object; thinner wire works, only looser
Hardware (not printed): M6 x 50..60 screw (hex or socket head), 2 x M6 nut, 1 x M6 washer.
Assumptions: common cup hooks / screw eyes have 2-6 mm wire (catalogue sizes, not measured; thicker ones do
  not enter); the drill has a clutch or is used at low speed; holes are pilot-drilled as for any screw hook.
Risks: (1) a prong cracks at the slot root when a thick hook is driven at full drill torque into an
  undersized pilot hole -> visible crack / prongs spread; use the clutch, keep the hook deep in the slot.
  (2) nut pocket walls (3.3 mm cheeks at the open top) bed in under repeated torque and the clamp creeps ->
  play at the screw; retighten the rear nut, reprint if the nut starts to turn. This is the likeliest
  wear-out. (3) reverse (unscrewing hooks) can loosen the jam nut -> tighten it firmly or add threadlocker.
  (4) the slot does not hold the hook: overhead it must be started by hand a turn or two, and the tool can
  wobble at speed; run slow. (5) the 27 mm nose needs ~15 mm clearance to a side wall and rubs the surface
  on very short hooks: finish the last turn by hand.
Check notes: WARN "0.9 cm2 needs support but supports=off" is accepted: it is the 0.8 mm edge chamfer between
  the bed flat and the 45 deg corner faces (a 22.5 deg strip ~1.4 mm wide, 3 layers high, both long edges)
  plus the 0.4 mm slot relief step. Both are non-functional; worst case the two lower edges are slightly
  rough. Supports there would scar the bed face for no gain.
Accept: (a) an M6 nut drops into the top pocket by hand and cannot be turned in it;
  (b) with washer + second nut tightened, the screw cannot be turned or rocked in the body by hand;
  (c) a 4 mm wire cup hook slides to the bottom of the narrow slot without force, a 6 mm screw eye enters
      the mouth; (d) drives ten 4 mm cup hooks into pilot-drilled softwood with a cordless drill on a low
      clutch setting: prongs show no crack or permanent spread AND the screw still cannot be turned in the
      body afterwards; (e) the tool pulls straight off the driven hook.
"""

from math import sqrt

from build123d import *

from cadlib import *

# Coordinates: tool axis along +X (rear face at x=0, slotted nose at x=LENGTH), lying on its flat = print pose.
META = dict(
    material="PETG",
    quality="strong",
    standing=False,
    loads=[],
    force=[],                     # see docstring "Loads": hand calc instead of the rough beam estimate
    print_orientation=(0, 0, 0),  # as modelled: axis horizontal, layers run along the prongs
    supports="off",
    unsupported="0.8 mm edge chamfers next to the bed",
    brim="auto",
)

# Parameters
BODY_W = 27.0             # across the slot (Y)
BODY_H = 24.0             # along the slot (Z); top and bottom flats
BODY_CORNER = 5.0         # 45 deg chamfer on the four long edges (self-supporting)
EDGE_CHAMFER = 0.8        # all outer edges (also the elephant-foot chamfer on the bed flat)
REAR_WALL = 12.0          # solid behind the nut pocket, carries the closed screw hole
NUT_AF = obj("m6-nut")["af"]          # 10.0 MEASURED (standard)
NUT_H_MAX = 5.2                       # ISO 4032 max nut height (cadlib table uses 5.0)
NUT_CLEAR = FIT["slide"] + 0.05       # 0.3 on width: nut must drop in by hand
POCKET_LEN = NUT_H_MAX + 0.4          # 5.6 along the axis
SCREW_HOLE_D = obj("m6-screw")["clear_hole"]  # 6.6 MEASURED (standard)
WEB = 7.0                 # solid between nut pocket and slot root
TIP_RELIEF = 2.0          # screw tip may run this far past the nut into the web
SLOT_DEPTH = 28.0         # total slot depth from the nose
SLOT_INNER_W = 4.6        # narrow, deep part: wire <= 4 mm
SLOT_MOUTH_W = 6.8        # wide part at the nose: wire <= 6 mm
SLOT_MOUTH_D = 14.0
SLOT_FOOT = 0.4           # slot is this much wider per side on the first 0.4 mm (elephant-foot relief step)

LENGTH = REAR_WALL + POCKET_LEN + WEB + SLOT_DEPTH
ZC = BODY_H / 2           # axis height above the bed


def _slot_sketch():
    """Plan view (XY) of the stepped slot."""
    wi = SLOT_INNER_W / 2
    wm = SLOT_MOUTH_W / 2
    x_root = LENGTH - SLOT_DEPTH + wi          # centre of the rounded slot root
    x_step = LENGTH - SLOT_MOUTH_D
    lead = wm - wi                             # 45 deg lead from mouth to inner slot
    pts = [
        (x_root, -wi), (x_step - lead, -wi), (x_step, -wm), (LENGTH - 1.0, -wm),
        (LENGTH, -wm - 1.0), (LENGTH + 1.0, -wm - 1.0),
        (LENGTH + 1.0, wm + 1.0), (LENGTH, wm + 1.0),
        (LENGTH - 1.0, wm), (x_step, wm), (x_step - lead, wi), (x_root, wi),
    ]
    return Polygon(*pts, align=None) + Pos(x_root, 0) * Circle(wi)


def build() -> Part:
    # body: rectangle with 45 deg corner chamfers, lying on its bottom flat (profile in YZ, y then z)
    hw, c = BODY_W / 2, BODY_CORNER
    profile = Polygon(
        (hw - c, 0), (hw, c), (hw, BODY_H - c), (hw - c, BODY_H),
        (-hw + c, BODY_H), (-hw, BODY_H - c), (-hw, c), (-hw + c, 0), align=None,
    )
    body = extrude(Plane.YZ * profile, LENGTH)
    body = chamfer(body.edges(), EDGE_CHAMFER)

    # stepped hook slot through the full height, relieved on the bed
    slot_cut = extrude(Plane.XY.offset(-1) * _slot_sketch(), BODY_H + 2)
    # elephant-foot relief: slot 0.4 wider per side on the first 0.4 mm (2 layers), kept clear of root and nose
    x_root = LENGTH - SLOT_DEPTH
    x_step = LENGTH - SLOT_MOUTH_D
    lo = (Align.MIN, Align.CENTER, Align.MIN)
    slot_cut += Pos(x_root + 1.0, 0, -1) * Box(
        SLOT_DEPTH - 3.0, SLOT_INNER_W + 2 * SLOT_FOOT, 1 + SLOT_FOOT, align=lo)
    slot_cut += Pos(x_step + 0.5, 0, -1) * Box(
        SLOT_MOUTH_D - 2.5, SLOT_MOUTH_W + 2 * SLOT_FOOT, 1 + SLOT_FOOT, align=lo)

    # top-loaded M6 nut pocket with V floor (nut corner down, two flats on the side walls)
    w = NUT_AF + NUT_CLEAR
    pocket_profile = Polygon(
        (-w / 2, BODY_H + 1), (-w / 2, ZC - w / (2 * sqrt(3))), (0, ZC - w / sqrt(3)),
        (w / 2, ZC - w / (2 * sqrt(3))), (w / 2, BODY_H + 1), align=None,
    )
    pocket = Pos(REAR_WALL, 0, 0) * extrude(Plane.YZ * pocket_profile, POCKET_LEN)

    # closed screw hole through the rear wall, running TIP_RELIEF into the web
    hole_len = REAR_WALL + POCKET_LEN + TIP_RELIEF + 1
    screw_hole = Pos(hole_len / 2 - 1, 0, ZC) * teardrop_hole(SCREW_HOLE_D, hole_len, along="X")

    return body - slot_cut - pocket - screw_hole
