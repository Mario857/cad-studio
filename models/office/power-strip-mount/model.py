"""power-strip-mount: under-desk channel for a power strip; set of two, one near each end of the strip.

Spec: C-shaped bracket screwed under the desk with two wood screws. The strip slides in lengthwise and lies on two lips,
      so nothing has to flex and it cannot drop out downwards; the sockets face down through the 53 mm opening. At one end
      of each bracket the lips stop short and the arms have a slot: a cable tie (up to 4.8 x 1.5 mm) runs through both slots,
      above the strip, and straight across its underside. Pulled tight it clamps the strip, so a pull on the cord cannot
      drag it out.
Dimensions:
  Strip body 65 wide x 40 thick mm               UNVERIFIED (typical strip): measure yours before printing
  Fits as printed: strips 62-67 mm wide and 35-41 mm thick. Below 60.5 mm a strip pushed to one side falls off the other
      lip. For any other strip set STRIP_WIDTH and STRIP_THICK to its size.      DESIGN
  Channel 68 x 43 mm (1.5 mm play per side, 3 mm above for the tie)   UNVERIFIED (follows from the strip)
  Lips 7.5 mm, arms and lips 4 mm, top plate 6 mm, bracket 30 mm long, lips 20.5 mm long     DESIGN
  Screws 4 mm countersunk wood, head 8 mm        STANDARD (DIN 7505), diagonal, 36 x 14 mm apart  DESIGN
Assumptions: strip, plugs and hanging cables <= 1.5 kg, shared by two brackets. Desk top of solid wood or chipboard at
      least 16 mm thick; 4 x 16 screws, which go 10 mm into it.
Mounting: screw both brackets on in line, slide the strip in, push a cable tie through the two slots of each
      bracket (above the strip), close it under the strip and pull it tight; keep it off the sockets and the switch.
Safety: mains equipment. The bracket only carries the strip: PETG is not flame rated and softens at about 75 C. Keep
      the strip's vents free, no overload, no second strip plugged in, unplug it for mounting. If the strip has its own
      keyholes, use those instead. Never drill into or screw through the strip.
Loads: 750 g on the lips of each bracket, permanent; 60 N when a tight plug is pulled out downwards.
Risks: screws in thin or crumbly board pull out first (the plate comes off the desk); a strip narrower than 60.5 mm
      can fall off a lip; an adapter wider than the opening fits only between the brackets.
Accept: the strip slides in by hand and rests on both lips; pulling a plug or the cord moves nothing; after a week no gap at the desk.
Kept WARN: only screw hole, tie slot and end chamfer ceilings of a few mm, they bridge without supports.
"""

from build123d import *

from cadlib import *

STRIP_WIDTH = 65.0           # Y
STRIP_THICK = 40.0           # Z, hanging down
STRIP_CLEAR = 1.5            # per side
TIE_GAP = 3.0                # above the strip, room for the cable tie
LENGTH = 30.0                # X, along the strip
PLATE_T = 6.0
ARM_T = 4.0
LIP_T = 4.0
LIP_W = 7.5
CORNER_R = 4.0
INNER_R = 1.5
TIE_W = 6.0
TIE_H = 2.6
TIE_WALL = 2.5               # arm left beside the tie slot at the end of the bracket
TIE_LIFT = 6.0               # arms end this much above the strip underside, so the tie also clamps a 35 mm thick strip
SCREW_SIZE = "W4"
SCREW_DX, SCREW_DY = 14.0, 36.0
END_CHAMFER = 0.4
PITCH = 90.0                 # the two brackets side by side on the bed

INNER_W = STRIP_WIDTH + 2 * STRIP_CLEAR
INNER_H = STRIP_THICK + TIE_GAP
OUTER_W = INNER_W + 2 * ARM_T
OUTER_H = PLATE_T + INNER_H + LIP_T                      # desk at z = 0, strip hangs at -Z
LIP_Z = -PLATE_T - INNER_H
TIE_Z = -PLATE_T - TIE_H / 2 - 0.2
TIE_X = -LENGTH / 2 + TIE_WALL + TIE_W / 2               # the end that is on top when printed: the step needs no support
LIP_X0 = TIE_X + TIE_W / 2 + 1                           # lips from here to +LENGTH / 2
LIP_X = (LIP_X0 + LENGTH / 2) / 2
SCREWS = [(SCREW_SIZE, (s * SCREW_DX / 2, s * SCREW_DY / 2, -PLATE_T), "+Z", PLATE_T) for s in (-1, 1)]


def side(s: int, newtons: float) -> list[dict]:
    """Half of a downward force on one lip, checked where the lip meets the arm and in the plate beside the screw."""
    at = (LIP_X, s * (INNER_W / 2 - LIP_W / 2), LIP_Z)
    roots = [((LIP_X, s * INNER_W / 2, LIP_Z - LIP_T / 2), (0, 1, 0)), ((0, s * (INNER_W / 2 + ARM_T / 2), -PLATE_T - INNER_H / 2), (0, 0, 1)),
             ((0, s * (SCREW_DY / 2 + 6), -PLATE_T / 2), (0, 1, 0))]
    return [dict(at=at, newtons=newtons / 2, dir=(0, 0, -1), root=root) for root in roots]


META = dict(
    material="PETG",
    quality="strong",
    standing=False,
    loads=[dict(at=(LIP_X, s * (INNER_W / 2 - LIP_W / 2), LIP_Z), grams=375, root=((LIP_X, s * INNER_W / 2, LIP_Z - LIP_T / 2), (0, 1, 0)))
           for s in (-1, 1)],
    force=[*side(-1, 60), *side(1, 60)],
    probes=[
        *[p for s, name in zip(SCREWS, ("screw 1", "screw 2")) for p in screw_probes(*s, what=name)],
        dict(kind="free", a=(-LENGTH, 0, -PLATE_T - TIE_GAP - STRIP_THICK / 2), b=(LENGTH, 0, -PLATE_T - TIE_GAP - STRIP_THICK / 2),
             d=STRIP_THICK - 0.5, what="strip slides in"),
        *[dict(kind="free", a=(-LENGTH, y, z), b=(LENGTH, y, z), d=4, what="strip corner")
          for y in (-STRIP_WIDTH / 2 + 2.5, STRIP_WIDTH / 2 - 2.5) for z in (LIP_Z + 2.5, LIP_Z + STRIP_THICK - 2.5)],
        *[dict(kind="solid", a=(LIP_X0 + 1, y, LIP_Z - LIP_T / 2), b=(LENGTH / 2 - 1, y, LIP_Z - LIP_T / 2), d=2, what="lip under the strip")
          for y in (-STRIP_WIDTH / 2 + 3, STRIP_WIDTH / 2 - 3)],
        # a 4.8 x 1.5 mm tie: three thin probes side by side stand for its flat section
        *[dict(kind="free", a=(TIE_X + dx, -OUTER_W, TIE_Z), b=(TIE_X + dx, OUTER_W, TIE_Z), d=1.5, what="cable tie above the strip")
          for dx in (-1.6, 0, 1.6)],
        *[dict(kind="free", a=(TIE_X + dx, -OUTER_W, z), b=(TIE_X + dx, OUTER_W, z), d=1.5, what=f"cable tie under a {t} mm thick strip")
          for dx in (-1.6, 0, 1.6) for z, t in ((LIP_Z - 0.8, "40"), (LIP_Z + TIE_LIFT - 0.8, "35"))],
        *[dict(kind="solid", a=(-LENGTH / 2 + 1.2, s * (INNER_W + ARM_T) / 2, -PLATE_T), b=(-LENGTH / 2 + 1.2, s * (INNER_W + ARM_T) / 2, -PLATE_T - 10),
               d=1.5, what="arm that keeps the tie in its slot") for s in (-1, 1)],
        *[p for i, (size, (x, y, z), into, t) in enumerate(SCREWS, 1)
          for p in screw_probes(size, (x, y + PITCH, z), into, t, what=f"second bracket, screw {i}")],
    ],
    print_orientation=(0, 90, 0),   # on its end: the C lies in the layers, no supports, strong lips
    supports="off",
    unsupported="screw-hole and tie-slot roofs, bridges under 3 mm",
    brim="auto",
)


def bracket() -> Part:
    outer = Pos(0, -OUTER_H / 2) * Rectangle(OUTER_W, OUTER_H)
    outer = fillet(outer.vertices().group_by(Axis.Y)[0], CORNER_R)
    inner = Pos(0, -PLATE_T - INNER_H / 2) * RectangleRounded(INNER_W, INNER_H, INNER_R)
    gap = Pos(0, -OUTER_H) * Rectangle(INNER_W - 2 * LIP_W, 2 * LIP_T + 4)
    part = extrude(Plane.YZ * (outer - inner - gap), LENGTH / 2, both=True)
    ends = part.edges().group_by(Axis.X)
    part = chamfer(ends[0] + ends[-1], END_CHAMFER)
    part -= Pos(TIE_X, 0, TIE_Z) * Box(TIE_W, OUTER_W + 2, TIE_H)
    step = Pos(LIP_X0, 0, LIP_Z + TIE_LIFT) * Box(LENGTH, OUTER_W + 2, OUTER_H, align=(Align.MAX, Align.CENTER, Align.MAX))
    part -= step                                                      # lips and arm ends make way for the tie
    for screw in SCREWS:
        part -= wall_screw(*screw)
    return part


def build() -> list[Part]:
    return [bracket(), Pos(0, PITCH, 0) * bracket()]
