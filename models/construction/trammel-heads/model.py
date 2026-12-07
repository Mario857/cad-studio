"""trammel-heads: pair of beam-compass heads that clamp onto a batten or steel rule 12-30 mm wide (+ pivot pin).

Function: two identical heads slide onto a straight beam (wood lath, aluminium flat, steel rule) and lock with
  an M4 screw. One head clamps a pencil/marker in a V-seat, the other clamps the printed pivot pin, whose
  tip is an ordinary wood screw. Sets out circles and arcs of any radius the beam allows (round table
  tops, arches, curved formwork, garden layouts) - far beyond a normal compass.
  Why print: passes (b) worth the cost - bought trammel points / beam-compass heads cost roughly EUR 10-25
  a pair (estimate, not looked up) against well under EUR 1 of filament; hardware is 4 x M4 + 1 wood screw.
Environment: workshop / site, indoor or outdoor use, hand tool, no heat, no food contact.
Material: PETG (docs/materials.md "indoor, tougher"): takes screw clamping and drops better than PLA.
Loads: no external load. Only self-reacting clamp preload from the two M4 screws (hand-tight, ~150-300 N).
  Hand calc at 300 N, screw 9 mm from the back wall: roof ~9 MPa on the net section (nut slot and screw hole
  removed), 5 mm floor < ~25 MPa even with a point load (thin rule). Marker screw wedges the marker into a
  90 deg V: ~+-150 N across the layers over > 200 mm2 (< 1 MPa). `force` left empty because the strength
  check models external loads, not an internal clamp. Layers lie in the profile plane, so roof/floor bending
  runs along the layers (lessons.md).
Mechanism (docs/mechanisms.md): screw clamp with captive M4 hex nuts in drop-in slots, no printed threads.

Dimensions (model is in PRINT pose: Z = beam axis, Y = "up" in use, X = across the beam):
  M4 clearance hole 4.5, M4 nut 7.0 AF x 3.2            MEASURED (ISO 4762 / ISO 4032, cadlib objects)
  nut slot 7.3 x 3.6 (nut + 0.3 / + 0.4)                MEASURED standard + clearance
  beam slot 32 x 11 (clamps beams 12-30 wide, 0.5-10 thick, 1-2 mm margin)   FREE capacity, adjustable clamp
  beam screw 9 mm from the back wall (bears on any beam >= 12 wide pushed against that wall)   FREE
  marker V-seat, inscribed circle 9.6 (clamps d 5-9)    FREE capacity, adjustable clamp
  pivot pin d 9.0 x 42, collar 15 x 4, bore 4.3 with a 3.3 grip in the last 8 mm   FREE (own part; sized for
      nominal 3.5-4.0 mm wood screws, head seats in the collar so thread grip is not critical)
  head 62.5 x 25.5 x 20 long, walls 4, floor 5, roof 9.5   FREE
  No guessed mating dimension: every fit is either a metric standard or a screw clamp with a wide range.
Hardware (not printed): 4 x M4 hex nut, 4 x M4x20 screw (any head; M4x25 if the beam is under 1.5 mm thick),
  1 x countersunk wood/chipboard screw 3.5-4 x 50 mm for the pivot point (45 mm gives a ~5 mm point).
Assumptions: beam is straight, 12-30 mm wide and <= 10 mm thick; marker is 5-9 mm across (standard pencils);
  radius is set by measuring pivot point to pencil tip with a tape (heads carry no scale).
Risks: (1) the bare M4 tip dents wood and can dish or scar a thin steel rule: tighten snug only and put a
  strip of card or a washer under the tip on a rule you care about; on wood the tip tends to fall back into
  an old dent, so fine re-adjustment needs a fresh spot. Whitening at the slot corners = too tight.
  (2) Thin flexible rules (< 1 mm) sag between the heads on big radii -> use a lath.
  (3) Pin may split if a screw > 4 mm is used; a 3.5 mm screw grips only lightly (fine, the head carries
  the push). (4) Nut slots are untested and may print tight -> push the nut down with the screw tip; they
  must NOT spin. Nuts are loose once a screw is fully backed out. To risk less plastic, print one head +
  the pin first (delete one head in the slicer, ~half the time). (5) Push the beam against the back wall of
  both heads before tightening so pivot and pencil stay parallel to the beam.
Accept:
  - M4 nuts drop into all four slots by hand or light push and do not turn when the screw is tightened.
  - Both heads slide along a 20 x 5 mm lath and a 30 mm steel rule and lock so they cannot be moved by hand.
  - A standard hex pencil and the pivot pin each clamp rigidly (no wobble when pushed sideways).
  - A 4 x 50 wood screw drives through the pin by hand screwdriver; point protrudes 5-12 mm.
  - Drawing a 300 mm radius circle twice on scrap: the second line lands on the first within 1 mm.
"""

from build123d import *

from cadlib import *

# Parts are returned in PRINT pose (a list is sliced as placed): Z = beam axis, profile in XY.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],                       # internal clamp preload only, see docstring "Loads"
    print_orientation=(0, 0, 0),    # modelled in print pose: all tunnels vertical or teardrop
    supports="off",
    brim="auto",
)

# --- standards -----------------------------------------------------------------------------------
M4_CLEAR_HOLE = obj("m4-screw")["clear_hole"]   # 4.5  MEASURED
NUT_AF = obj("m4-nut")["af"]                    # 7.0  MEASURED
NUT_H = obj("m4-nut")["h"]                      # 3.2  MEASURED
NUT_CLEAR = 0.3                                 # across flats, total
NUT_T_CLEAR = 0.4                               # thickness, total

# --- head ----------------------------------------------------------------------------------------
HEAD_L = 20.0        # along the beam (print height)
WALL = 4.0           # back wall, wall slot/V-seat, front wall
SLOT_W = 32.0        # beam slot width  (beam <= 30)
SLOT_H = 11.0        # beam slot height (beam <= 10)
SLOT_R = 1.0         # slot corner radius (stress relief)
SCREW_FROM_BACK = 9.0  # beam screw axis from the back wall of the slot (beam >= 12 wide)
FLOOR = 5.0          # under the beam
ROOF = 9.5           # over the beam (carries the nut)
NUT_FLOOR = 2.4      # material between slot ceiling and roof nut
V_CAP = 9.6          # inscribed circle of the diamond V-seat (marker d 5-9, pin d 9)
NUT_WEB = 1.35       # between V-seat apex and marker nut slot
CORNER_R = 2.5
EDGE_CHAMFER = 0.4

# --- pivot pin -----------------------------------------------------------------------------------
PIN_D = 9.0
PIN_L = 42.0         # total incl. collar
COLLAR_D = 15.0
COLLAR_H = 4.0
BORE_D = 4.3         # free bore for a 3.5-4 mm wood screw
GRIP_D = 3.3         # self-tapping grip at the tip end only
GRIP_L = 8.0
CSK_D = 8.8          # 90 deg countersink for the screw head

PART_GAP = 10.0      # spacing on the bed


def _head() -> Part:
    h = FLOOR + SLOT_H + ROOF
    diag = V_CAP * 2 ** 0.5
    nut_w = NUT_AF + NUT_CLEAR
    nut_t = NUT_H + NUT_T_CLEAR
    zc = HEAD_L / 2
    nut_z0 = zc - NUT_AF / 3 ** 0.5 - 0.1          # nut rests corner-down, centred on the screw
    nut_len = HEAD_L - nut_z0 + 1

    x_slot = WALL + SLOT_W / 2
    x_screw = WALL + SCREW_FROM_BACK
    x_v0 = WALL + SLOT_W + WALL
    x_vc = x_v0 + diag / 2
    x_v1 = x_v0 + diag
    x_nut = x_v1 + NUT_WEB + nut_t / 2
    x1 = x_v1 + NUT_WEB + nut_t + WALL

    body = extrude(Pos(x1 / 2, h / 2) * RectangleRounded(x1, h, CORNER_R), HEAD_L)
    body -= extrude(Pos(x_slot, FLOOR + SLOT_H / 2) * RectangleRounded(SLOT_W, SLOT_H, SLOT_R), HEAD_L)
    body = chamfer(body.edges().group_by(Axis.Z)[0], EDGE_CHAMFER)
    body = chamfer(body.edges().group_by(Axis.Z)[-1], EDGE_CHAMFER)

    # marker V-seat: diamond tunnel along Y (self-supporting, apex up in print)
    seat = extrude(
        Plane.XZ * Polygon((x_v0, zc), (x_vc, zc + diag / 2), (x_v1, zc), (x_vc, zc - diag / 2), align=None),
        h + 2, both=True)
    body -= seat

    # beam clamp: M4 from the top (in use), off-centre towards the back wall, nut slot in the roof
    y_roof = FLOOR + SLOT_H
    body -= Pos(x_screw, y_roof + ROOF / 2, zc) * teardrop_hole(M4_CLEAR_HOLE, ROOF + 2, along="Y")
    body -= Pos(x_screw, y_roof + NUT_FLOOR + nut_t / 2, nut_z0 + nut_len / 2) * Box(nut_w, nut_t, nut_len)

    # marker clamp: M4 from the front, nut slot in the front wall
    body -= Pos((x_v1 + x1) / 2, h / 2, zc) * teardrop_hole(M4_CLEAR_HOLE, x1 - x_v1 + 2, along="X")
    body -= Pos(x_nut, h / 2, nut_z0 + nut_len / 2) * Box(nut_t, nut_w, nut_len)

    return Pos(-x1 / 2, -h / 2, 0) * body


def _pin() -> Part:
    pin = Cylinder(COLLAR_D / 2, COLLAR_H, align=ON_BED) + Cylinder(PIN_D / 2, PIN_L, align=ON_BED)
    pin = chamfer(pin.edges().group_by(Axis.Z)[0], EDGE_CHAMFER)
    pin = chamfer(pin.edges().group_by(Axis.Z)[-1], 0.6)
    taper_h = (BORE_D - GRIP_D) / 2                 # 45 deg step, prints without support
    pin -= Pos(0, 0, -1) * Cylinder(GRIP_D / 2, PIN_L + 2, align=ON_BED)
    pin -= Pos(0, 0, -1) * Cylinder(BORE_D / 2, PIN_L - GRIP_L - taper_h + 1, align=ON_BED)
    pin -= Pos(0, 0, PIN_L - GRIP_L - taper_h) * Cone(BORE_D / 2, GRIP_D / 2, taper_h, align=ON_BED)
    pin -= Pos(0, 0, -0.01) * Cone(CSK_D / 2, BORE_D / 2, (CSK_D - BORE_D) / 2, align=ON_BED)
    return pin


def build() -> list:
    h = FLOOR + SLOT_H + ROOF
    dy = h / 2 + PART_GAP / 2
    head_a = Pos(0, dy, 0) * _head()
    head_b = Pos(0, -dy, 0) * _head()
    pin = Pos(-45, 0, 0) * _pin()
    return [head_a, head_b, pin]
