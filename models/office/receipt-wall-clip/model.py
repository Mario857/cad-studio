"""receipt-wall-clip: wall-mounted spring-flex receipt clip, set of 3 (TO PAY / PAID / FILE).

Spec: back plate hung on one wall screw through a keyhole (big hole over the head, slide the clip down). A flexible
tongue springs up from a U-bend at the bottom and presses against the back plate near its top; the tip flares outward
as a lead-in. Push receipts down between tongue and plate: from a single slip up to a 10 mm stack (about 1.1 % strain in
the tongue). The category name is raised on the tongue front. The screw head sits sunk in a channel on the room side, so
receipts pass over it. Printed on its side (print_orientation) so U-bend and tongue flex along the layers.

Dimensions:
  Clip 60 wide, 100 tall, plate 5 thick          DESIGN
  Receipt stack <= 10 mm                         DESIGN (more bends the tongue beyond 1 %)
  Wall screw shank <= 4 mm, pan head <= 8 mm wide, <= 3 mm high   UNVERIFIED (4 x 30 pan head + plug): measure the screw
  Keyhole entry 9 mm, slot 4.6 mm, channel 3 mm deep              UNVERIFIED (follows from the screw)
Assumptions: the screw stays out of the wall by the 2 mm behind the channel plus a little play.
Mounting: drive the screw until its head stands about 2.3 mm off the wall, put the clip over it, pull it down 10 mm.
Loads: paper <= 100 g per clip, permanent; pushing receipts in presses the clip down onto the screw.
Risks: pulling receipts straight up can lift the clip off the screw: hold it, or pull towards you. A stack above 10 mm
left in for months sets the tongue open (it no longer holds a single slip).
Accept: the head passes the big hole, the clip slides down and cannot be pulled off the wall; one slip and a 10 mm stack hold.
Kept WARN: the keyhole ceiling and raised letters are small bridges, no supports (they would scar the channel).
"""

import math

from build123d import *

from cadlib import *

LABELS = ["TO PAY", "PAID", "FILE"]

# Clip
WIDTH = 60.0           # along the wall (X)
PLATE_T = 5.0
PLATE_H = 100.0
TONGUE_T = 2.6
BEND_GAP = 17.0        # gap at the U-bend (> MAX_STACK)
MAX_STACK = 10.0
PRELOAD_GAP = 0.6      # tongue-to-plate gap at rest (contact line)
CONTACT_Z = 70.0       # height of the contact line
TONGUE_TOP = 80.0      # top of the flared lead-in
FLARE = 6.0            # lead-in opening at the top
TEXT_SIZE = 6.0
TEXT_DEPTH = 0.6

# Keyhole (fits)
KH_HEAD_D = 9.0        # screw head passes here
KH_SLOT_W = 4.6        # screw shank slot
KH_SLOT_L = 10.0       # slide distance: the clip comes down, the screw ends at the top of the slot
KH_RECESS = 3.0        # head channel depth from the room side, leaves 2 mm of plate behind the head
KH_Z = 81.0            # entry-hole centre height
KH_TOP = KH_Z + KH_SLOT_L   # where the screw sits in use

PITCH = 45.0           # the three clips stand side by side on the bed


def keyhole_probes(i: int) -> list[dict]:
    """Way of the screw head: in through the entry, up the channel, held by the plate around the slot."""
    y, seat, name = -i * PITCH, -PLATE_T + KH_RECESS, LABELS[i]
    edge = (KH_SLOT_W / 2 + KH_HEAD_D / 2) / 2
    return [
        dict(kind="slot", a=(0, y - PLATE_T - 1, KH_Z), b=(0, y + 1, KH_Z), d=KH_HEAD_D - 0.5, what=f"{name}: head entry"),
        dict(kind="slot", a=(0, y - PLATE_T - 1, KH_TOP), b=(0, y + 1, KH_TOP), d=4.0, what=f"{name}: shank at the top of the slot"),
        dict(kind="free", a=(0, y - PLATE_T - 1, KH_TOP), b=(0, y + seat - 0.1, KH_TOP), d=KH_HEAD_D - 0.5, what=f"{name}: head seat"),
        *[dict(kind="solid", a=(x, y + seat + 0.1, KH_TOP), b=(x, y - 0.1, KH_TOP), d=1.5, what=f"{name}: plate behind the head")
          for x in (-edge, edge)],
        dict(kind="solid", a=(-4, y - PLATE_T / 2, PLATE_H - 1.8), b=(4, y - PLATE_T / 2, PLATE_H - 1.8), d=2.0, what=f"{name}: top edge closed"),
    ]


META = dict(
    material="ABS",
    quality="strong",
    standing=False,
    loads=[],
    probes=[p for i in range(len(LABELS)) for p in keyhole_probes(i)],
    print_orientation=(0, 90, 0),   # on its side: the bend/tongue lie in the layer plane
    supports="off",
    unsupported="keyhole roof and raised letters, bridges up to 10 mm; supports would scar the channel",
    brim="on",                      # ABS, 60 mm tall on a narrow edge
)


def profile():
    """2D side profile in (Y, Z); wall at y = 0, clip extends to -Y."""
    t, g = PLATE_T, BEND_GAP
    r_in, r_out = g / 2, g / 2 + TONGUE_T
    zb = r_out
    yc = -t - g / 2
    plate = Pos(-t / 2, PLATE_H / 2) * Rectangle(t, PLATE_H)
    ring = Pos(yc, zb) * (Circle(r_out) - Circle(r_in))
    ring = ring & Pos(yc, zb / 2) * Rectangle(2 * r_out + 2, zb)
    y_in_b = -t - g
    tongue = Polygon(
        (y_in_b, zb - 1.0), (-t - PRELOAD_GAP, CONTACT_Z), (-t - FLARE, TONGUE_TOP),
        (-t - FLARE - TONGUE_T, TONGUE_TOP), (-t - PRELOAD_GAP - TONGUE_T, CONTACT_Z),
        (y_in_b - TONGUE_T, zb - 1.0), align=None)
    return plate + ring + tongue


def make_clip(text: str) -> Part:
    clip = extrude(Plane.YZ * profile(), WIDTH / 2, both=True)

    # keyhole: teardrop entry (tip toward -X = up when printed), shank slot above it, 45 deg head channel on the room side
    entry = Pos(0, 0, KH_Z) * teardrop_hole(KH_HEAD_D, PLATE_T * 3, along="Y", tip="-X")
    stadium = Pos(0, (KH_Z + KH_TOP) / 2) * Rot(0, 0, 90) * SlotOverall(KH_SLOT_L + KH_SLOT_W, KH_SLOT_W)
    slot_cut = extrude(Plane.XZ * stadium, PLATE_T * 1.5, both=True)
    w0, w1 = KH_HEAD_D / 2 + 0.2, KH_HEAD_D / 2 + 0.2 + KH_RECESS
    chan = Polygon((-w1, -PLATE_T), (w1, -PLATE_T), (w0, -PLATE_T + KH_RECESS), (-w0, -PLATE_T + KH_RECESS), align=None)
    chan = Pos(0, 0, KH_Z) * extrude(Plane.XY * chan, KH_SLOT_L + KH_HEAD_D / 2 + 0.2)
    clip = clip - entry - slot_cut - chan

    # label on the tongue's outer face
    zm = (2 * BEND_GAP / 2 + CONTACT_Z) / 2 + 4
    dy, dz = BEND_GAP - PRELOAD_GAP, CONTACT_Z - (BEND_GAP / 2 + TONGUE_T)
    a = math.degrees(math.atan2(dy, dz))
    frac = (zm - (BEND_GAP / 2 + TONGUE_T)) / dz
    y_face = -PLATE_T - BEND_GAP - TONGUE_T + frac * dy
    txt = label(text, size=TEXT_SIZE, depth=TEXT_DEPTH + 0.4)
    clip += Pos(0, y_face + 0.4, zm) * Rot(90 - a, 0, 0) * Rot(0, 0, 0) * txt
    return clip


def build():
    return [Pos(0, -i * PITCH, 0) * make_clip(t) for i, t in enumerate(LABELS)]
