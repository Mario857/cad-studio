"""schuko-plug-dock: wall dock that parks an unplugged EU mains plug by its two pins.

Function: a small wedge screwed (or taped) to a wall, cabinet side or workbench next to a socket. The two
  pins of an unplugged Schuko / Europlug slide into two blind slots on a face tilted 40 deg upward, so the
  plug of the kettle, mixer, iron, charger or power tool hangs at a fixed place instead of lying on the
  counter or floor, and it is visible at a glance that the appliance is unplugged.
  Why print: passes (a) custom-fitted to a standard object (CEE 7 pin pattern) and (b) worth the cost: plug
  holders are not stocked in ordinary hardware shops and sell online for roughly 2-4 EUR apiece (estimate, not
  looked up item by item) against about 0.6 EUR of filament each (26 g PETG, strong profile).
Environment: indoors, dry, kitchen / workshop; may sit near a kettle or toaster -> PETG (PLA softens ~55-60 C).
  No electrical function: it only touches the pins of a plug that is NOT in a socket.
Loads: plug + hanging cable <= 400 g static at the face centre; insertion push <= 20 N along the pins;
  a few uses per day. Declared in META (loads/force).
Mechanism: gravity-retained loose pin fit (no snap); wall mount per docs/mechanisms.md: 2 countersunk
  screws with a 6 mm floor in a flange BELOW the face, or foam tape on the 18 cm2 flat back.
  quality="strong" so the screw seats sit in dense material, not a thin shell over sparse infill.
  Check WARN accepted: strength SF ~2.8 (< 3) at the flange root is the audit's free-cantilever estimate
  for the 20 N push. In use the whole back bears on the wall, so that push goes into the wall in compression;
  only the 4 N plug weight (about 0.1 Nm) loads the flange and the two screws.

Dimensions:
  Schuko pin diameter 4.8, pin length 19, pin centres 19     MEASURED (CEE 7/4, DIN 49441; also CEE 7/7, 7/17)
  Europlug pin diameter 4.0, length 19, centres 17.5..18.6   MEASURED (CEE 7/16, EN 50075; pins converge)
  Screw: 4 mm countersunk, clearance 4.5, head seat 8.4      MEASURED (cadlib METRIC["M4"]; 4 x 30 wood screw)
  Slot 5.6 wide x 5.9 long x 20.5 deep, centres 18.7         derived: pins + 0.4 loose clearance, covers both
  Drain 3.0 from each slot floor out of the underside        design choice (crumbs / dust fall through)
  Plug body: not a tight mating dimension. Free space around the pin line: 17 mm of face + open air below,
    35 mm up to the wall above. Every Schuko body (<= 39 across) and chargers up to ~60 mm tall seat flat;
    taller plug-in bricks and timers touch the wall first and do not seat.
  Body 40 wide x 46.5 high x 34 deep, flange 8 thick, face tilt 40 deg: design choices, nothing mates.
Assumptions: flat vertical mounting surface; pins horizontal side by side (the normal way a plug is held);
  straight and angled plugs both park, the cable leaves upward/outward and droops. UK, Swiss, Italian and
  Danish plugs do not fit. Print ONE first, try your plugs, then print as many as you need (copies in META).
Risks: (1) slots print tight (40 deg tilted-hole sag, stringing in PETG) -> plug needs force or sticks; found
  on the first try, fix by PIN_CLEAR +0.1. (2) A light Europlug (25 g) on a stiff coiled lead is held only by
  gravity on a 40 deg slope with 0.8 mm play: coil memory can lift it out; not fixable by PIN_CLEAR because
  one slot serves both pin sizes. (3) Tape mount peels on textured or greasy tiles when the plug is pulled
  out upward; use the screws there. Do not overtighten: snug, head flush. (4) Next to a hob or oven vent the
  PETG creeps; keep > 30 cm away. (5) A coiled cable hung from the plug (> 400 g) levers on the two screws;
  hang the coil elsewhere. (6) Grease or swarf in the slots ends up on pins that go into a socket: the drains
  clear loose debris only, wipe the dock when it is dirty.
Accept:
  - A Schuko plug drops into the slots under its own weight and lifts out with one hand, dock stays put.
  - A flat Europlug (phone charger lead) goes in fully and stays in with the cable hanging down freely.
  - With the plug parked and the cable hanging free, the plug does not slide out over 24 h.
  - Both screw heads sit flush or below the flange surface; the back lies flat on the wall without rocking.
  - Pin tips do not reach the wall, and a toothpick pushed into a slot comes out of the drain underneath.
"""

from math import cos, radians, sin

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Wall = plane y=0, part in y>=0, X along the wall.
META = dict(
    material="PETG",
    quality="strong",
    standing=False,
    loads=[dict(at=(0, 22.9, 33.5), grams=400)],
    force=[dict(at=(0, 22.9, 33.5), newtons=20, dir=(0, -0.766, -0.643))],
    print_orientation="auto",  # expected: back face on the bed, slots 40 deg off vertical, no supports
    supports="auto",
    brim="auto",
    copies=1,                  # print one, try the fit, then raise
)

# Standard plug dimensions (MEASURED, see docstring)
PIN_D = 4.8            # Schuko pin diameter
PIN_PITCH = 19.0       # Schuko pin centres
PIN_LEN = 19.0         # pin length (Europlug 19.1 max)
EURO_PIN_D = 4.0       # Europlug pin diameter
EURO_TIP_PITCH = 17.5  # Europlug pin centres at the tips (smallest)
PIN_CLEAR = 0.4        # radial clearance around the pins (loose: drops in by gravity)
PIN_EXTRA = 1.5        # slot depth beyond the pin tip

# Body
WIDTH = 40.0
TILT = 40.0            # face tilt: pins slope down toward the wall by this angle
FACE_L = 34.0          # length of the tilted face along the slope
BODY_T = 12.0          # thickness at the top of the tilted face
NOSE = 4.5             # vertical front edge under the face (floor under the slot ends)
FLANGE_H = 16.0        # mounting flange below the body (driver passes under the wedge)
FLANGE_T = 8.0
CORNER_R = 2.0
BED_CHAMFER = 0.4
LEAD_IN = 0.8          # funnel at the slot mouths
DRAIN_D = 3.0          # clean-out hole from each slot floor to the underside

# Screws
SCREW = "M4"
SCREW_X = 11.0         # +- from centre


def _slot_cutter(length: float, width: float, depth: float) -> Part:
    """Blind stadium slot pointing down (-Z) from z=0 with a 45 deg lead-in funnel."""
    sk = SlotOverall(length, width)
    body = extrude(Plane.XY.offset(1.0) * sk, -(depth + 1.0))
    mouth = loft([Plane.XY.offset(0.01) * offset(sk, LEAD_IN), Plane.XY.offset(-LEAD_IN) * sk])
    top = extrude(Plane.XY.offset(1.0) * offset(sk, LEAD_IN), -1.0)
    return body + mouth + top


def build() -> Part:
    a = radians(TILT)
    body_z = FLANGE_H                               # underside of the wedge body
    total_h = body_z + NOSE + FACE_L * cos(a)
    front_y = BODY_T + FACE_L * sin(a)              # deepest point (bottom of the face)

    profile = Polygon(
        (0, 0), (0, total_h), (BODY_T, total_h), (front_y, body_z + NOSE),
        (front_y, body_z), (FLANGE_T, body_z), (FLANGE_T, 0),
        align=None,
    )
    part = extrude(Plane.YZ * profile, WIDTH / 2, both=True)

    # Round the four outline corners (edges along Y at the top and bottom of the side faces).
    y_edges = part.edges().filter_by(Axis.Y)
    corners = [e for e in y_edges if abs(e.center().Z) < 0.01 or abs(e.center().Z - total_h) < 0.01]
    part = fillet(corners, CORNER_R)

    # Elephant-foot chamfer on the wall face (it is the bed face when printed).
    back = part.faces().sort_by(Axis.Y)[0]
    part = chamfer(back.edges(), BED_CHAMFER)

    # Pin slots: one stadium per pin covering Schuko (4.8 @ 19) and Europlug (4.0 @ 17.5..18.6).
    slot_in = EURO_TIP_PITCH / 2 - EURO_PIN_D / 2 - PIN_CLEAR
    slot_out = PIN_PITCH / 2 + PIN_D / 2 + PIN_CLEAR
    slot_len = slot_out - slot_in
    slot_w = PIN_D + 2 * PIN_CLEAR
    slot_c = (slot_in + slot_out) / 2
    depth = PIN_LEN + PIN_EXTRA
    mid_y = BODY_T + FACE_L / 2 * sin(a)
    mid_z = body_z + NOSE + FACE_L / 2 * cos(a)
    cutter = _slot_cutter(slot_len, slot_w, depth)
    # Lowest corner of the slot floor, where debris collects: drain it straight down.
    low_y = mid_y - depth * cos(a) + slot_w / 2 * sin(a)
    low_z = mid_z - depth * sin(a) - slot_w / 2 * cos(a)
    drain = Cylinder(DRAIN_D / 2, low_z + 2.5 - body_z + 1.0, align=ON_BED)
    for sx in (-slot_c, slot_c):
        part -= Pos(sx, mid_y, mid_z) * Rot(-(90 - TILT), 0, 0) * cutter
        part -= Pos(sx, low_y + 1.2, body_z - 1.0) * drain

    # Two countersunk screws through the flange, normal to the wall.
    for sx in (-SCREW_X, SCREW_X):
        part -= Pos(sx, FLANGE_T, FLANGE_H / 2) * Rot(-90, 0, 0) * bolt_hole(SCREW, FLANGE_T + 1, head="csk")

    return part
