"""drill-wire-twister: 56 mm jam-cleat spreader disc on an M6 bolt that twists 2 or 3 wires into an even cable in a drill.

Function: makes twisted pairs and 3-core cables (LED and speaker leads, low-voltage and bus pairs, stepper
  leads, pull-in bundles for conduit, garden twine cord) from loose single wires up to 4 mm OD. Far ends are
  held in a vise or tied to a fixed point; each near end goes through one hole from the FRONT (pocket side),
  is bent outward on the back and pulled into the rim V-notch in line with that hole, where it jams like a
  clam cleat (wire tension pulls it deeper into the V). An M6 hex bolt (head in the front hex pocket, washer +
  nut on the back) is the shank that goes in the drill chuck. Run the drill slowly while keeping the wires taut.
  2 wires = opposite holes, 3 wires = every second hole. 4 or 6 wires also fit but give a loose bundle with an
  uneven lay (no core), not a round cable.
  Honest scope: two THIN wires can simply be chucked directly; the disc earns its place by spreading the wires
  (even lay), holding 3 wires or stiff 1.5-2.5 mm2 wire evenly, and not crushing the ends.
Why print: passes (b) worth the cost and (a) not easily available: drill wire twisters are an online-only item,
  US listings 4-17 USD (Walmart, looked up 2026-12-13; EU price not looked up, estimate 8-15 EUR) and those
  only twist short stripped ends for wire nuts; this through-hole, self-jamming long-run version is
  ~0.4 EUR of filament plus one M6 bolt.
Environment: indoor workshop / site use, dry, no heat, no food contact -> PETG (tougher than PLA at the notch
  tips and hex pocket). The nut preload on the PETG floor relaxes over days: nyloc nut, retighten before use.
Loads: wire tension <= ~30 N per wire, 6 wires = 180 N along the axis, carried by the bolt head on the 5.5 mm
  pocket floor; torque <= ~2 Nm through the 10 mm hex (bearing ~6 MPa) plus nut clamp friction. Intermittent,
  low cycle count. Printed flat: all loads run in or across full solid layers, nothing is a cantilever.
  Hand check (the audit's beam estimate only sees the axial resultant): ring load 180 N at r 12.5 held at the
  hex pocket (r ~6, floor 5.5 thick): bending ~31 Nmm/mm -> 6 MPa radial (along layers, 45 MPa) = SF ~7;
  punching shear round the head 180 N / (35 x 5.5 mm2) ~1 MPa. One wire alone (30 N, 375 Nmm) is far below that.
Hardware (not printed): 1x M6 x 60 hex bolt FULLY threaded (ISO 4017), 1x M6 washer, 1x M6 nyloc nut
  (ISO 10511; or plain nut + jam nut). Chuck only the last ~25 mm of the bolt so >= 20 mm stays free between
  nut and chuck nose: that gap is where the wire tails make their turn from hole to notch.

Dimensions:
  M6 hex bolt head / nut across flats 10.0 (ISO 4017 / ISO 4032, obj "m6-nut")      MEASURED (standard)
  hex pocket 10.3 across flats (cadlib nut_trap, 0.15 per side)                      MEASURED (cadlib table)
  M6 hex bolt head height 4.0 (ISO 4017) -> pocket depth 4.5, head sits 0.5 below face  MEASURED (standard)
  M6 clearance hole 6.6 (cadlib table, obj "m6-screw" clear_hole)                    MEASURED (standard)
  bolt left behind the nut: 60 - 5.5 floor - 1.6 washer - 6 nyloc = ~47 mm           MEASURED (standard parts)
  wire hole 4.5: passes insulated single wires up to 4 mm OD (H07V-U 2.5 mm2 is
    <= 3.9 mm OD, 1.5 mm2 <= 3.3 mm per IEC 60227 upper limits)                      MEASURED (standard, loose)
  disc 56 dia x 10 thick, 6 holes on 25 mm pitch circle, V-notch 5.4 -> 1.0 wide over 10 mm (25 deg incl.):
    a 3.9 mm wire seats 3.4 mm inside the rim, 3.3 mm at 4.8 mm, 1.5 mm at 8.9 mm.
    Own design values, no mating part                                                design choice
Assumptions: user has a 3-jaw drill chuck (>= 6 mm capacity, i.e. any) and a fully threaded M6 x 60 bolt
  (a partly threaded bolt cannot be nutted against the disc: then use M6 threaded rod + nuts both sides).
Risks: (1) the V-notch grip is the one unproven mechanism (first print): flexible wire < 1.5 mm OD may creep or
  slip through the 1.0 mm tip -> wrap it twice round the rim tooth; user sees the tail creeping while twisting.
  Stiff solid wire holds by its two bends even if the V grips poorly. (2) nut loose or relaxed -> bolt head
  hammers the hex pocket round; shows as the disc slipping on the bolt. (3) whipping wire tails / over-twisting
  snaps a wire: low speed, fold tails flat, wear glasses; never on wires connected to anything live.
  (4) twisted cable shortens ~5-10 % and springs back (more with stiff solid wire): over-twist a few turns, then
  release slowly. (5) long bolt overhang: expect a little run-out; it does not affect the twist.
Accept:
  - M6 hex bolt head drops into the pocket by hand, sits flush or below the face and cannot be turned in it.
  - With the nut tightened the disc runs in the drill with < 2 mm rim wobble.
  - A 2.5 mm2 insulated wire passes through every hole and seats in a V-notch fully inside the rim.
  - A ~1.5-2.5 mm OD flexible wire pulled into a V-notch cannot be pulled back out forward by hand (~20 N).
  - Two 2 m lengths of 0.75-1.5 mm2 wire twist into an even pair in under 30 s without a tail slipping.
  - Three 2 m lengths on every second hole twist into an even 3-core without a tail slipping.
  - No whitening or cracks at the notch tips or hex pocket corners after 10 twists.
"""

from build123d import *

from cadlib import *

# Parameters (mm)
DISC_D = 56.0          # disc diameter
THICK = 10.0           # disc thickness (front face = top in model, back face on the bed)
EDGE_CHAMFER = 1.0     # front rim chamfer (wire-friendly); bed side gets the 0.4 elephant-foot chamfer
BOLT = "M6"            # shank bolt; hex head AF 10 sits in the front pocket
HEAD_POCKET_D = 4.5    # ISO 4017 M6 head height 4.0 + 0.5 so the head is below the face
HOLE_N = 6             # wire holes: 2 wires = opposite holes, 3 wires = every second hole
HOLE_PCD_R = 12.5      # pitch-circle radius of the wire holes
HOLE_D = 4.5           # passes insulated wire up to 4 mm OD
HOLE_CSK_FRONT = 1.2   # countersink where the wires bend towards the twist point
HOLE_CSK_BACK = 0.6    # countersink where the wire bends out to the notch (also elephant-foot relief)
NOTCH_DEPTH = 10.0     # radial depth of the rim V-notch
NOTCH_W_RIM = 5.4      # notch width at the rim
NOTCH_W_TIP = 1.0      # notch width at its inner end

R = DISC_D / 2

META = dict(
    material="PETG",
    quality="strong",
    standing=False,
    loads=[],
    # Resultant of the symmetric wire pull (6 x 30 N at the holes, zero net moment) on the axis, +Z = forward;
    # reacted by the bolt head on the pocket floor. Hand check of the local plate bending is in the docstring.
    force=[dict(at=(0, 0, THICK), newtons=180, dir=(0, 0, 1))],
    print_orientation="auto",  # flat, bed face = back face: holes, notches and pocket are all vertical cuts
    supports="off",
    brim="auto",
)


def _wire_hole() -> Part:
    """Through hole with a countersink at both faces, axis Z, z 0..THICK."""
    hole = Pos(0, 0, -1) * Cylinder(HOLE_D / 2, THICK + 2, align=ON_BED)
    front = Pos(0, 0, THICK - HOLE_CSK_FRONT) * Cone(
        HOLE_D / 2, HOLE_D / 2 + HOLE_CSK_FRONT, HOLE_CSK_FRONT, align=ON_BED)
    back = Cone(HOLE_D / 2 + HOLE_CSK_BACK, HOLE_D / 2, HOLE_CSK_BACK, align=ON_BED)
    return hole + front + back


def _notch() -> Part:
    """V-notch cutter opening at the rim on +X, narrowing towards the centre."""
    slope = (NOTCH_W_RIM - NOTCH_W_TIP) / 2 / NOTCH_DEPTH
    x_out = R + 1.0
    w_out = NOTCH_W_RIM / 2 + slope * 1.0
    x_in = R - NOTCH_DEPTH
    w_in = NOTCH_W_TIP / 2
    profile = Polygon((x_out, -w_out), (x_out, w_out), (x_in, w_in), (x_in, -w_in), align=None)
    return Pos(0, 0, -1) * extrude(Plane.XY * profile, THICK + 2)


def build() -> Part:
    disc = Cylinder(R, THICK, align=ON_BED)
    disc = chamfer(disc.edges().group_by(Axis.Z)[-1], EDGE_CHAMFER)
    disc = chamfer(disc.edges().group_by(Axis.Z)[0], 0.4)

    cut = Pos(0, 0, THICK) * bolt_hole(BOLT, THICK + 1, head=None)
    cut += Pos(0, 0, THICK) * nut_trap(BOLT, depth=HEAD_POCKET_D)
    for i in range(HOLE_N):
        ang = i * 360 / HOLE_N
        cut += Rot(0, 0, ang) * (Pos(HOLE_PCD_R, 0, 0) * _wire_hole())
        cut += Rot(0, 0, ang) * _notch()
    return disc - cut
