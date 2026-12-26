"""macbook-travel-stand: two-rail desk stand for a 13" or 15" MacBook, three angles, L-lip, packs flat.

Function: raises and tilts a MacBook on a desk for use with an external keyboard. The front of
  the laptop sits in an L: the base rests on the rail and the lip stops it sliding off. The lip
  is a stop, not a fitted slot, so the base thickness does not need gauging. Indoor desk; the
  stand travels in a bag, including a warm car, so PETG rather than PLA.
  Differs from office/travel-laptop-stand: that stand uses a thickness-matched C-hook sized for
  the 2019-2020 MacBook Pro. This one uses an L-lip and fits any 13" or 15" MacBook whose base
  front edge is under 16 mm, including the current Air.
Kit, one plate: 2 rails, 2 legs, 2 pivot pins, 2 lock pins, 2 spreader pins.
How it works, each side:
  - Rail stands on a round front foot. The L-lip is at the front of the rail.
  - Leg sits beside the rail, hangs from a pivot near the rear, and ends in a round foot.
  - A lock pin through the leg and one of three rail holes sets the angle. Hole 1 is low,
    hole 3 is high. Both sides must use the same number.
  - A front spreader pin ties the two rails. A rear spreader pin ties the two legs.
    Those pins are what hold the stand sideways. The laptop is not the crossbar.
  - To fold, pull the lock pins and the spreaders, then swing each leg onto its rail.
Print: build() is the flat print layout. assembled(setting) returns the in-use solids.
  Rails and legs print on their side faces so bending stays along the layers. Pins print
  lying down, with one flat so they do not roll. Tree supports are on for the pin undersides.

Dimensions
  laptop 13" Air 304.1 x 215.0, 1.23 kg          STANDARD (Apple, MacBook Air 13-inch M5)
  laptop 15" Air 340.4 x 237.6, 1.51 kg          STANDARD (Apple, MacBook Air 15-inch M5)
  laptop 15" Pro 349.3 x 240.7, 1.83 kg          STANDARD (Apple, MacBook Pro 15-inch 2019)
  rail length 168, beam height 16, web 10        DESIGN
  L lip 18 tall above the rail, 6 thick          DESIGN (stop for a base edge under 16 mm)
  angles 16 / 23 / 30 deg                        DESIGN
  pivot and lock pin 6.0, hole 6.5               DESIGN (printed pin, slide fit)
  foot width 60, foot radius 12                  DESIGN
  track 180, spreader pin 6.0 in hole 6.5        DESIGN (printed pin, slide fit)
Assumptions
  - 13" or 15" MacBook, Air or the older Pro, no hard case. Base front edge under 16 mm.
  - External keyboard. The laptop is not typed on while it sits on the stand.
  - Foot centres are 180 mm apart, parallel, lip toward the user. Spreaders set that spacing.
  - Bare PETG feet may slide on a smooth desk: a rubber band or tape on each foot. Not modelled.
Loads
  - 1.83 kg laptop, worst case, shared by two rails, plus 20 N of hand bump. Not permanent.
  - About 12 N down on each rail and 6 N forward into each lip. Root at the rail under the
    laptop and at the lip root. Safety factor target 3.
Risks
  - A base edge taller than 16 mm can ride over the lip. The laptop then slides forward.
  - Rails set to different hole numbers twist the laptop. A missing lock pin lets that side drop.
  - A missing spreader lets the two sides splay or tip on their own 60 mm feet.
  - Spreader and lock pins are a slide fit and can walk out if the stand is carried assembled.
  - PETG feet slide on glass. The stand walks forward until a foot catches.
  - Round feet touch the desk on a line and can roll if a spreader is left out.
Accept
  - A 13" and a 15" MacBook sit in both L-lips in all three settings and do not slide off forward.
  - Rail angle about 16 / 23 / 30 deg in holes 1 / 2 / 3, same on both sides.
  - Lock pin goes in and out by hand and holds the leg without the laptop lifting the pin.
  - 2 kg on the rear edge of the 15" laptop in setting 3: the rear feet stay behind that edge and stay down.
  - The print plate is about 262 x 212 x 60 mm. Folded, the rails and legs stack flatter than that, under 200 g.
Review: independent assembled probes of the joints and spreaders; laptop centre stays about 60 mm ahead of the rail rear,
  while 46-57 mm of a 15 inch base overhangs the rail. Open WARNs: tree supports, and first-print cost.
"""

import math

from build123d import *

from cadlib import *

RAIL_L = 168.0
RAIL_H = 16.0            # beam height in the side view
WEB_Z = 10.0             # rail thickness, left-right in use
FOOT_W = 60.0
FOOT_R = 12.0
TRACK = 180.0            # foot-centre spacing of the two sides
BOSS_D = 14.0
BOSS_L = 10.0            # spreader socket depth past the web
BEAM_LIFT = 24.0         # rail beam sits this far above the front-foot centre, so the lock ear clears the bed
LIP_H = 18.0
LIP_T = 6.0
ANGLES = (16.0, 23.0, 30.0)

PIN_D = 6.0
CLEAR = 0.5              # diametral slide play on the printed pins
PIN_HOLE = PIN_D + CLEAR
PIN_FLAT = 0.6
PIVOT_FROM_REAR = 24.0
LOCK_R = 28.0
LEG_W = 16.0
LEG_SPAN = 132.0         # pivot centre to rear-foot centre; long enough that setting 3 reaches behind a 15" rear edge
HEAD_D = 11.0
HEAD_T = 2.4

PLATE_GAP = 4.0
BED_CHAMFER = 0.4
NUM_SIZE = 5.0
NUM_H = 0.6


def pin_length() -> float:
    return WEB_Z + WEB_Z + 1.2


def front_spreader_length() -> float:
    """Through both rail webs, outer face to outer face."""
    return TRACK + FOOT_W


def rear_spreader_length() -> float:
    """Through both leg webs. Legs sit one web outboard of the rails."""
    return TRACK + FOOT_W + 2 * WEB_Z


def rail_spreader_xy() -> tuple[float, float]:
    """Front spreader hole in the rail print frame, through the beam."""
    return (rail_front_x() + 36.0, beam_bottom() + RAIL_H / 2)


def leg_spreader_xy() -> tuple[float, float]:
    """Rear spreader hole in the leg print frame, above the foot."""
    pivot_x = LEG_W / 2 + FOOT_R
    return (pivot_x, FOOT_R + 28.0)


def rail_front_x() -> float:
    return LIP_T


def beam_bottom() -> float:
    return FOOT_R + BEAM_LIFT


def beam_top() -> float:
    return beam_bottom() + RAIL_H


def pivot_xy() -> tuple[float, float]:
    """Pivot centre in the rail print frame."""
    return (rail_front_x() + RAIL_L - PIVOT_FROM_REAR, beam_bottom() + RAIL_H / 2)


def rail_pose(angle: float) -> dict:
    """World side view of one rail and leg. Y depth, Z up, desk at 0.

    Print frame (X along the rail, Y up the side view) maps onto the world by rotating
    `angle` about the front-foot centre, which stays FOOT_R above the desk.
    """
    rad = math.radians(angle)
    direction = (math.cos(rad), math.sin(rad))
    normal = (-math.sin(rad), math.cos(rad))
    front_foot = (0.0, FOOT_R)
    foot_print = (rail_front_x(), FOOT_R)

    def to_world(px, py):
        dx, dy = px - foot_print[0], py - foot_print[1]
        return (
            front_foot[0] + direction[0] * dx + normal[0] * dy,
            front_foot[1] + direction[1] * dx + normal[1] * dy,
        )

    pivot = to_world(*pivot_xy())
    rail_top_front = to_world(rail_front_x(), beam_top())
    dz = FOOT_R - pivot[1]
    reach = LEG_SPAN ** 2 - dz ** 2
    if reach <= 1.0:
        raise RuntimeError(f"leg cannot reach the desk at {angle} deg")
    rear_foot = (pivot[0] + math.sqrt(reach), FOOT_R)
    return dict(
        front_foot=front_foot,
        rail_top_front=rail_top_front,
        pivot=pivot,
        rear_foot=rear_foot,
        direction=direction,
        normal=normal,
        angle=angle,
        to_world=to_world,
    )


def lock_xy() -> list[tuple[float, float]]:
    """Lock-hole centres in the rail print frame, settings 1..3."""
    holes = []
    pivot_print = pivot_xy()
    foot_print = (rail_front_x(), FOOT_R)
    for angle in ANGLES:
        pose = rail_pose(angle)
        pivot, foot = pose["pivot"], pose["rear_foot"]
        dx, dz = foot[0] - pivot[0], foot[1] - pivot[1]
        length = math.hypot(dx, dz)
        lock_w = (pivot[0] + dx / length * LOCK_R, pivot[1] + dz / length * LOCK_R)
        # Inverse of to_world: rotate world offset back by -angle, then add the print foot.
        direction, normal = pose["direction"], pose["normal"]
        wx = lock_w[0] - pose["front_foot"][0]
        wz = lock_w[1] - pose["front_foot"][1]
        along = wx * direction[0] + wz * direction[1]
        rise = wx * normal[0] + wz * normal[1]
        holes.append((foot_print[0] + along, foot_print[1] + rise))
    return holes


def rail_solid() -> Part:
    """One rail in the print frame: X along the rail, Y up, Z thickness."""
    x0 = rail_front_x()
    x1 = x0 + RAIL_L
    y_bot = beam_bottom()
    y_top = beam_top()
    px, py = pivot_xy()
    # Neck stays inside the round foot. A square pad down to y=0 sits on the print bed, but
    # once the rail tilts those corners rotate through the desk.
    neck = 6.0
    pts = [
        (x0 - neck, FOOT_R),
        (x0 + neck, FOOT_R),
        (x0 + FOOT_R, y_bot),
        (x1, y_bot),
        (x1, y_top),
        (x0, y_top),
        (x0, y_top + LIP_H),
        (0.0, y_top + LIP_H),
        (0.0, y_top),
        (x0 - FOOT_R, y_bot),
    ]
    web = extrude(Polygon(*pts, align=None), WEB_Z)
    foot = Pos(x0, FOOT_R, FOOT_W / 2) * Cylinder(FOOT_R, FOOT_W)
    ear_r = LOCK_R + PIN_HOLE / 2 + 3.0
    ear = Pos(px, py, WEB_Z / 2) * Cylinder(ear_r, WEB_Z)
    # Keep the ear below the rail top so it cannot hold the laptop off the seat.
    ear = ear - Pos(px, beam_top(), -1) * Box(
        2 * ear_r + 4, ear_r + 4, WEB_Z + 2, align=(Align.CENTER, Align.MIN, Align.MIN))
    part = web + foot + ear
    part -= Pos(px, py, WEB_Z / 2) * Cylinder(PIN_HOLE / 2, WEB_Z + 2)
    for x, y in lock_xy():
        part -= Pos(x, y, WEB_Z / 2) * Cylinder(PIN_HOLE / 2, WEB_Z + 2)
    sx, sy = rail_spreader_xy()
    part += Pos(sx, sy, WEB_Z + BOSS_L / 2) * Cylinder(BOSS_D / 2, BOSS_L)
    part -= Pos(sx, sy, (WEB_Z + BOSS_L) / 2) * Cylinder(PIN_HOLE / 2, WEB_Z + BOSS_L + 2)
    # Hole nearest the rear is setting 1. Numbers sit on the beam, clear of the laptop seat.
    for i in range(1, 4):
        text = label(str(i), size=NUM_SIZE, depth=NUM_H)
        box = text.bounding_box()
        x = rail_front_x() + 28.0 + (i - 1) * 12.0
        y = beam_bottom() + RAIL_H / 2
        part += Pos(x - (box.min.X + box.max.X) / 2, y - (box.min.Y + box.max.Y) / 2, WEB_Z) * text
    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    return part


def leg_solid() -> Part:
    """One leg in the print frame: pivot at the top, foot on the bed."""
    pivot = (LEG_W / 2 + FOOT_R, LEG_SPAN + FOOT_R)
    foot = (pivot[0], FOOT_R)
    lock = (pivot[0], pivot[1] - LOCK_R)
    pts = [
        (pivot[0] - LEG_W / 2, foot[1]),
        (pivot[0] + LEG_W / 2, foot[1]),
        (pivot[0] + LEG_W / 2, pivot[1]),
        (pivot[0] - LEG_W / 2, pivot[1]),
    ]
    web = extrude(Polygon(*pts, align=None), WEB_Z)
    part = web + Pos(pivot[0], pivot[1], WEB_Z / 2) * Cylinder(LEG_W / 2, WEB_Z)
    part += Pos(foot[0], foot[1], FOOT_W / 2) * Cylinder(FOOT_R, FOOT_W)
    part -= Pos(pivot[0], pivot[1], WEB_Z / 2) * Cylinder(PIN_HOLE / 2, WEB_Z + 2)
    part -= Pos(lock[0], lock[1], WEB_Z / 2) * Cylinder(PIN_HOLE / 2, WEB_Z + 2)
    sx, sy = leg_spreader_xy()
    part += Pos(sx, sy, WEB_Z + BOSS_L / 2) * Cylinder(BOSS_D / 2, BOSS_L)
    part -= Pos(sx, sy, (WEB_Z + BOSS_L) / 2) * Cylinder(PIN_HOLE / 2, WEB_Z + BOSS_L + 2)
    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    return part


def pin_solid(headed: bool, length: float | None = None) -> Part:
    """Pin lying on the bed, axis along X, one flat so it cannot roll."""
    length = pin_length() if length is None else length
    # Cylinder is centred on the origin; shift it so the shaft runs from x=0 to x=length.
    shaft = Pos(length / 2, 0, PIN_D / 2) * Rot(0, 90, 0) * Cylinder(PIN_D / 2, length)
    shaft -= Pos(length / 2, 0, PIN_FLAT / 2) * Box(length + 2, PIN_D + 1, PIN_FLAT)
    if headed:
        shaft += Pos(-HEAD_T / 2, 0, PIN_D / 2) * Rot(0, 90, 0) * Cylinder(HEAD_D / 2, HEAD_T)
        # Keep the head coaxial, but cut it flat on the bed so the shaft is not left in the air.
        shaft = shaft & Pos(-HEAD_T - 1, 0, 0) * Box(
            length + HEAD_T + 2, HEAD_D + 4, HEAD_D + HEAD_T + 2,
            align=(Align.MIN, Align.CENTER, Align.MIN))
    return shaft


def place_row(pieces: list) -> tuple[list, list]:
    """Lay pieces in a row on the bed. Returns placed parts and their XY origins."""
    placed, origins, cursor = [], [], 0.0
    for piece in pieces:
        box = piece.bounding_box()
        origin = (cursor - box.min.X, -box.min.Y, -box.min.Z)
        placed.append(Pos(*origin) * piece)
        origins.append(origin)
        cursor += box.max.X - box.min.X + PLATE_GAP
    return placed, origins


def place_at(piece, x, y):
    box = piece.bounding_box()
    origin = (x - box.min.X, y - box.min.Y, -box.min.Z)
    return Pos(*origin) * piece, origin


def on_bed(part: Part) -> Part:
    box = part.bounding_box()
    return Pos(-box.min.X, -box.min.Y, -box.min.Z) * part


def right_hand(part: Part) -> Part:
    """Mirror a left part, then turn it web-down so the beam is on the bed again."""
    turned = Rot(0, 180, 0) * mirror(part, about=Plane.XY)
    box = turned.bounding_box()
    return Pos(-box.min.X, -box.min.Y, -box.min.Z) * turned


def right_xy(part: Part, local: tuple[float, float]) -> tuple[float, float]:
    """Where a left-part XY point lands on the printed right-hand part."""
    mark = Pos(local[0], local[1], 1.0) * Sphere(0.3)
    placed = right_hand(Compound(children=[part, mark]))
    spot = min(placed.solids(), key=lambda solid: solid.volume).center()
    return (spot.X, spot.Y)


def layout():
    """Pack the kit on the H2C bed: rails stacked, legs and pins beside them."""
    rail = rail_solid()
    leg = leg_solid()
    rails = [rail, right_hand(rail)]
    legs = [leg, right_hand(leg)]
    rb = rails[0].bounding_box()
    lb = legs[0].bounding_box()
    rail_h = rb.max.Y - rb.min.Y
    rail_w = rb.max.X - rb.min.X
    parts, origins, webs = [], [], []
    for i, piece in enumerate(rails):
        placed, origin = place_at(piece, 0.0, i * (rail_h + PLATE_GAP))
        parts.append(placed)
        origins.append(origin)
        webs.append(0.0 if i == 0 else FOOT_W - WEB_Z)
    leg_x = rail_w + 2.0
    for i, piece in enumerate(legs):
        placed, origin = place_at(piece, leg_x + i * (lb.max.X - lb.min.X + PLATE_GAP), 0.0)
        parts.append(placed)
        origins.append(origin)
        webs.append(0.0 if i == 0 else FOOT_W - WEB_Z)
    pin_y = max(2 * (rail_h + PLATE_GAP), lb.max.Y - lb.min.Y) + PLATE_GAP
    pin_x = 0.0
    pin_row_y = pin_y
    pins = [pin_solid(True), pin_solid(True), pin_solid(True), pin_solid(True),
            pin_solid(True, front_spreader_length()), pin_solid(True, rear_spreader_length())]
    for i, pin in enumerate(pins):
        pb = pin.bounding_box()
        pin_w = pb.max.X - pb.min.X
        if i in (4, 5):
            pin_x = 0.0
            pin_row_y += (pb.max.Y - pb.min.Y) + PLATE_GAP
        placed, origin = place_at(pin, pin_x, pin_row_y)
        parts.append(placed)
        origins.append(origin)
        pin_x += pin_w + PLATE_GAP
        if i == 3:
            pin_x = 0.0
            pin_row_y += (pb.max.Y - pb.min.Y) + PLATE_GAP
    boxes = [p.bounding_box() for p in parts]
    cx = (min(b.min.X for b in boxes) + max(b.max.X for b in boxes)) / 2
    cy = (min(b.min.Y for b in boxes) + max(b.max.Y for b in boxes)) / 2
    parts = [Pos(-cx, -cy, 0) * p for p in parts]
    origins = [(o[0] - cx, o[1] - cy, o[2]) for o in origins]
    return parts, origins


def hole_probe(origin, local, z0, depth, what) -> dict:
    x = origin[0] + local[0]
    y = origin[1] + local[1]
    z = origin[2] + z0
    return dict(kind="hole", a=(x, y, z - 1.0), b=(x, y, z + depth + 1.0), d=PIN_HOLE - 0.3, what=what)


def build_probes(origins) -> list:
    probes = []
    rail = rail_solid()
    for i, origin in enumerate(origins[:2]):
        def xy(local, i=i):
            return local if i == 0 else right_xy(rail, local)
        probes.append(hole_probe(origin, xy(pivot_xy()), 0.0, WEB_Z, f"rail {i + 1} pivot"))
        for n, hole in enumerate(lock_xy(), start=1):
            probes.append(hole_probe(origin, xy(hole), 0.0, WEB_Z, f"rail {i + 1} lock {n}"))
        probes.append(hole_probe(origin, xy(rail_spreader_xy()), 0.0, WEB_Z + BOSS_L, f"rail {i + 1} spreader"))
        # Lip root stays solid, and the rail top is open for the laptop.
        lip_xy = xy((LIP_T / 2, beam_top() + 2.0))
        lip = (origin[0] + lip_xy[0], origin[1] + lip_xy[1])
        probes.append(dict(
            kind="solid",
            a=(lip[0], lip[1], origin[2] + 2.0),
            b=(lip[0], lip[1], origin[2] + WEB_Z - 2.0),
            d=2.0,
            what=f"rail {i + 1} lip root",
        ))
        seat_a = xy((LIP_T + 2.0, beam_top() + 3.0))
        seat_b = xy((LIP_T + 40.0, beam_top() + 3.0))
        probes.append(dict(
            kind="free",
            a=(origin[0] + seat_a[0], origin[1] + seat_a[1], origin[2] + WEB_Z / 2),
            b=(origin[0] + seat_b[0], origin[1] + seat_b[1], origin[2] + WEB_Z / 2),
            d=4.0,
            what=f"rail {i + 1} laptop seat",
        ))
    leg = leg_solid()
    for i, origin in enumerate(origins[2:4]):
        def xy(local, i=i):
            return local if i == 0 else right_xy(leg, local)
        pivot = (LEG_W / 2 + FOOT_R, LEG_SPAN + FOOT_R)
        lock = (pivot[0], pivot[1] - LOCK_R)
        probes.append(hole_probe(origin, xy(pivot), 0.0, WEB_Z, f"leg {i + 1} pivot"))
        probes.append(hole_probe(origin, xy(lock), 0.0, WEB_Z, f"leg {i + 1} lock"))
        probes.append(hole_probe(origin, xy(leg_spreader_xy()), 0.0, WEB_Z + BOSS_L, f"leg {i + 1} spreader"))
    return probes


def build():
    parts, origins = layout()
    META["probes"] = build_probes(origins)
    return parts


def _rail_location(angle: float, x_center: float):
    a = math.radians(angle)
    foot = (rail_front_x(), FOOT_R, FOOT_W / 2)
    plane = Plane(origin=(x_center, 0.0, FOOT_R), x_dir=(0, math.cos(a), math.sin(a)), z_dir=(1, 0, 0))
    return plane.location * Pos(-foot[0], -foot[1], -foot[2])


def _leg_location(angle: float, x_center: float):
    pose = rail_pose(angle)
    pivot, rear = pose["pivot"], pose["rear_foot"]
    dy, dz = pivot[0] - rear[0], pivot[1] - rear[1]
    length = math.hypot(dy, dz)
    uy, uz = dy / length, dz / length
    foot = (LEG_W / 2 + FOOT_R, FOOT_R, FOOT_W / 2)
    plane = Plane(origin=(x_center, rear[0], rear[1]), x_dir=(0, uz, -uy), z_dir=(1, 0, 0))
    return plane.location * Pos(-foot[0], -foot[1], -foot[2])


def _use_pin(x0: float, y: float, z: float, length: float) -> Part:
    """Headed pin, shaft along +X from x0, axis through (y, z)."""
    pin = pin_solid(True, length)
    return Pos(x0, y, z) * Pos(0, 0, -PIN_D / 2) * pin


def _use_pin_outboard(x_outer: float, y: float, z: float, length: float) -> Part:
    """Headed pin whose head sits outside +X, shaft running back toward -X."""
    pin = Rot(0, 0, 180) * pin_solid(True, length)
    # After the turn the shaft runs toward -X from the head at x=0.
    return Pos(x_outer, y, z) * Pos(0, 0, -PIN_D / 2) * pin


def assembled(setting: int = 2) -> list:
    """In-use solids: left rail, right rail, left leg, right leg, 2 pivot pins, 2 lock pins, 2 spreaders."""
    angle = ANGLES[setting - 1]
    rail_x = -TRACK / 2
    leg_x = rail_x - WEB_Z
    left_rail = _rail_location(angle, rail_x) * rail_solid()
    left_leg = _leg_location(angle, leg_x) * leg_solid()
    right_rail = mirror(left_rail, about=Plane.YZ)
    right_leg = mirror(left_leg, about=Plane.YZ)
    pose = rail_pose(angle)
    pivot = pose["pivot"]
    foot = pose["rear_foot"]
    dx, dz = foot[0] - pivot[0], foot[1] - pivot[1]
    reach = math.hypot(dx, dz)
    lock = (pivot[0] + dx / reach * LOCK_R, pivot[1] + dz / reach * LOCK_R)
    # Left webs: leg outboard, then rail. Pin starts at the leg outer face.
    joint_x = leg_x - FOOT_W / 2
    pins = [
        _use_pin(joint_x, pivot[0], pivot[1], pin_length()),
        _use_pin_outboard(-joint_x, pivot[0], pivot[1], pin_length()),
        _use_pin(joint_x, lock[0], lock[1], pin_length()),
        _use_pin_outboard(-joint_x, lock[0], lock[1], pin_length()),
    ]
    front = _rail_location(angle, rail_x) * Pos(*rail_spreader_xy(), WEB_Z / 2)
    rear = _leg_location(angle, leg_x) * Pos(*leg_spreader_xy(), WEB_Z / 2)
    # Location * Pos returns a location-like point; read its position.
    front_p = (front.position.X, front.position.Y, front.position.Z)
    rear_p = (rear.position.X, rear.position.Y, rear.position.Z)
    pins.append(_use_pin(-front_spreader_length() / 2, front_p[1], front_p[2], front_spreader_length()))
    pins.append(_use_pin(-rear_spreader_length() / 2, rear_p[1], rear_p[2], rear_spreader_length()))
    return [left_rail, right_rail, left_leg, right_leg, *pins]


def assembled_probe_parts(setting: int = 2) -> list:
    """Rails and legs only: joint and spreader holes are open before the pins go in."""
    return assembled(setting)[:4]


def laptop(setting: int = 2) -> Part:
    """15-inch reference slab on the rails. Not printed."""
    angle = ANGLES[setting - 1]
    a = math.radians(angle)
    # Seat starts just behind the lip, on the rail top.
    start = _rail_location(angle, 0.0) * Pos(rail_front_x() + 1.0, beam_top(), FOOT_W / 2)
    p = start.position
    slab = Box(349.3, 240.7, 16.0, align=(Align.CENTER, Align.MIN, Align.MIN))
    return Pos(0, p.Y, p.Z) * Rot(angle, 0, 0) * slab


def assembled_loads(setting: int = 2) -> list:
    slab = laptop(setting)
    c = slab.center()
    return [dict(at=(c.X, c.Y, c.Z), grams=1830)]


def assembled_probes(setting: int = 2) -> list:
    """Use-pose probes: lock pin path, laptop seat, lip stop, feet on the desk."""
    angle = ANGLES[setting - 1]
    pose = rail_pose(angle)
    pivot = pose["pivot"]
    foot = pose["rear_foot"]
    dx, dz = foot[0] - pivot[0], foot[1] - pivot[1]
    reach = math.hypot(dx, dz)
    lock = (pivot[0] + dx / reach * LOCK_R, pivot[1] + dz / reach * LOCK_R)
    rail_x = -TRACK / 2
    leg_x = rail_x - WEB_Z
    x0 = leg_x - FOOT_W / 2 - 2.0
    x1 = rail_x - FOOT_W / 2 + WEB_Z + 2.0
    probes = [
        dict(kind="hole", a=(x0, pivot[0], pivot[1]), b=(x1, pivot[0], pivot[1]), d=PIN_D - 0.4,
             what=f"setting {setting} left pivot"),
        dict(kind="hole", a=(x0, lock[0], lock[1]), b=(x1, lock[0], lock[1]), d=PIN_D - 0.4,
             what=f"setting {setting} left lock"),
        dict(kind="hole", a=(-x1, pivot[0], pivot[1]), b=(-x0, pivot[0], pivot[1]), d=PIN_D - 0.4,
             what=f"setting {setting} right pivot"),
        dict(kind="hole", a=(-x1, lock[0], lock[1]), b=(-x0, lock[0], lock[1]), d=PIN_D - 0.4,
             what=f"setting {setting} right lock"),
    ]
    seat = _rail_location(angle, rail_x) * Pos(rail_front_x() + 8.0, beam_top() + 4.0, WEB_Z / 2)
    s = seat.position
    probes.append(dict(kind="free", a=(s.X, s.Y, s.Z), b=(s.X, s.Y + 30.0 * math.cos(math.radians(angle)),
                                                         s.Z + 30.0 * math.sin(math.radians(angle))),
                       d=6.0, what=f"setting {setting} laptop seat"))
    lip = _rail_location(angle, rail_x) * Pos(LIP_T / 2, beam_top() + 6.0, WEB_Z / 2)
    q = lip.position
    probes.append(dict(kind="solid", a=(q.X - 2.0, q.Y, q.Z), b=(q.X + 2.0, q.Y, q.Z), d=2.0,
                       what=f"setting {setting} lip"))
    front = _rail_location(angle, rail_x) * Pos(*rail_spreader_xy(), WEB_Z / 2)
    rear = _leg_location(angle, leg_x) * Pos(*leg_spreader_xy(), WEB_Z / 2)
    fp, rp = front.position, rear.position
    probes.append(dict(kind="hole", a=(-TRACK / 2 - FOOT_W / 2 - 2, fp.Y, fp.Z),
                       b=(-TRACK / 2 - FOOT_W / 2 + WEB_Z + BOSS_L + 2, fp.Y, fp.Z),
                       d=PIN_D - 0.4, what=f"setting {setting} front spreader left"))
    probes.append(dict(kind="hole", a=(TRACK / 2 + FOOT_W / 2 - WEB_Z - BOSS_L - 2, fp.Y, fp.Z),
                       b=(TRACK / 2 + FOOT_W / 2 + 2, fp.Y, fp.Z),
                       d=PIN_D - 0.4, what=f"setting {setting} front spreader right"))
    probes.append(dict(kind="hole", a=(-TRACK / 2 - WEB_Z - FOOT_W / 2 - 2, rp.Y, rp.Z),
                       b=(-TRACK / 2 - WEB_Z - FOOT_W / 2 + WEB_Z + BOSS_L + 2, rp.Y, rp.Z),
                       d=PIN_D - 0.4, what=f"setting {setting} rear spreader left"))
    probes.append(dict(kind="hole", a=(TRACK / 2 + WEB_Z + FOOT_W / 2 - WEB_Z - BOSS_L - 2, rp.Y, rp.Z),
                       b=(TRACK / 2 + WEB_Z + FOOT_W / 2 + 2, rp.Y, rp.Z),
                       d=PIN_D - 0.4, what=f"setting {setting} rear spreader right"))
    return probes


def build_loads(origins) -> tuple[list, list]:
    """Laptop weight on each printed rail. In the print frame, use-down is -Y."""
    loads, forces = [], []
    rail = rail_solid()
    for i, origin in enumerate(origins[:2]):
        def xy(local, i=i):
            return local if i == 0 else right_xy(rail, local)
        mid = xy((rail_front_x() + 80.0, beam_bottom() + RAIL_H / 2))
        lip = xy((LIP_T / 2, beam_top() + 1.0))
        web = WEB_Z / 2
        # Mid-rail, just above the beam. Half of 1.83 kg plus a share of the hand bump.
        at = (origin[0] + mid[0], origin[1] + xy((rail_front_x() + 80.0, beam_top() + 1.0))[1], origin[2] + web)
        root_at = (origin[0] + mid[0], origin[1] + mid[1], origin[2] + web)
        loads.append(dict(at=at, grams=1100, root=(root_at, (1, 0, 0))))
        lip_at = (origin[0] + lip[0], origin[1] + xy((LIP_T / 2, beam_top() + 8.0))[1], origin[2] + web)
        lip_root = (origin[0] + lip[0], origin[1] + lip[1], origin[2] + web)
        forces.append(dict(at=lip_at, newtons=8, dir=(-1, 0, 0), root=(lip_root, (0, 1, 0))))
    return loads, forces


PARTS, ORIGINS = layout()
LOADS, FORCES = build_loads(ORIGINS)
META = dict(
    material="PETG",
    quality="standard",
    standing=False,            # build() is the flat print layout; tip-over is worked out in the docstring
    loads=LOADS,
    force=FORCES,
    probes=build_probes(ORIGINS),
    print_orientation=(0, 0, 0),
    supports="on",             # pin heads, spreader-boss undersides and the foot-to-beam step need tree supports
    brim="on",
)
