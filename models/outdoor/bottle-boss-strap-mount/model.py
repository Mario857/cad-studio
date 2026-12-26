"""bottle-boss-strap-mount: strap base that bolts onto a bike's bottle-cage bosses to carry a tube, pump or tool roll.

Function: a flat plate that takes the place of a bottle cage on any pair of standard bottle bosses (down tube,
  seat tube, under the down tube, fork "anything" mounts). The two stock M5 cage bolts hold it; a 25 mm
  hook-and-loop or webbing strap threads down one slot, UNDER the plate through a relieved channel and up the
  other slot, then around the cargo (spare tube, mini pump, CO2 + lever roll). Button-head bolts (plain or
  flanged) sink fully into the top face so the cargo lies on a flat deck; a cap head stands 1 mm proud.
  Why print: passes (b) worth the cost and (a) adapter built on a standard - the bought equivalents are
  aluminium/nylon "strap base" accessory mounts at roughly 10-25 EUR (estimate, not looked up) against about
  0.4 EUR of PETG; nothing is fitted to a guessed product.
Environment: outdoors on a bike: rain, road spray, vibration, sun (a dark part can reach ~60 C). Material PETG
  (docs/materials.md "Outdoors / UV / rain": ASA best, PETG allowed; PETG chosen for tougher layer bonding and
  zero warp on a flat plate - reprint in ASA with the same file if it lives in full sun all year).
Loads: cargo up to ~500 g strapped on; strap pre-tension plus a 5 g bump pulls the centre deck upward with
  ~80 N (declared in META force). Bolts load the end pads in compression only. Hand check, because the
  audit's beam estimate ignores the channel and slots: deck strip 18 x 3.5 over the 31 mm channel, built in at
  both ends, 80 N at mid-span -> M = F*L/8 = 310 N.mm, Z = 36.8 mm3 -> ~8.5 MPa along the layers (printed
  flat), about 5x below PETG yield at room temperature, less in summer heat. quality="strong" so the deck and
  the pads under the bolt heads are close to solid.
Mechanism: screw through plastic into the frame's own metal thread (docs/mechanisms.md: >= 2 mm around hole;
  here >= 8 mm wall and 3.5 mm under the head). No printed threads, no snap.

Dimensions:
  boss pitch 64.0                          STANDARD (bicycle bottle-cage bosses, M5 x 0.8 at 64 mm)
  bolt clearance hole 5.5                  STANDARD ISO 273 (cadlib objects m5-screw)
  one hole elongated +2.0 along the frame  DESIGN (own tolerance choice: takes 63-65 mm boss pitch)
  head counterbore 12.5 dia x 4.0 deep     STANDARD (ISO 7380-1 button head 9.5 x 2.75 and ISO 7380-2
                                           flanged button head 11.5 flange sit below the deck, also on an
                                           ISO 7089 washer 10 x 1; ISO 4762 cap head 8.5 x 5.0 stands 1 mm proud)
  plate under the bolt head 3.5            DESIGN (free choice, no mate; sets the bolt length, see Assumptions)
  strap slots 27.5 x 4.5, channel 4.0 high DESIGN (free choice, oversize for the 25 mm trade width of
                                           hook-and-loop / webbing straps up to 2.5 mm thick; not a tight fit)
  plate 90 x 37 x 7.5, ends 20 wide        DESIGN (free choice, no mate)
Assumptions (one line each, correct me if wrong):
  - the bolts are yours: stock cage bolts are assumed to be M5 x 12 or longer with a button, flanged button
    or cap head. Check before printing: the bolt must reach >= 5 mm into the boss with 3.5 mm of plate under
    its head. Too short or an odd head -> buy M5 x 16 ISO 7380 button heads (cents each).
  - the plate may rest on the boss faces or on the crown of the tube; it needs no particular tube diameter
    and no boss stand-off (the 4 mm channel alone clears a 2.5 mm strap on flush bosses).
  - strap is not included: any 20-25 mm hook-and-loop or webbing strap, >= 300 mm long.
Print: flipped (deck on the bed), so the strap channel is an open pocket. The counterbores then open onto the
  bed; their ceilings use the stepped-bridge trick (one layer with a 5.5 mm wide band open, next layer a 5.5 mm
  square, then the round hole), so every bridge is <= 14.5 mm, anchored at both ends, and no supports are
  needed. supports="off" on purpose: support inside a 12.5 mm counterbore cannot be removed cleanly. This is
  the reason for the audit's "needs support but supports=off" WARN (the area is the two counterbore ceilings).
Risks:
  - PETG creeps under bolt preload, worst in summer sun -> bolts feel loose after the first rides. Found by
    re-checking torque after 24 h; snug only (2-3 N.m), add an M5 washer under the head if it keeps settling.
  - Over-tight strap or > 500 g cargo cracks the 3.5 mm centre deck at the channel roots (filleted R1.5).
    Shows first as white stress marks across the deck next to the pads.
  - The bolt seats are bridged PETG, the worst-printed surface of the part -> a head seats on a few sagging
    strands and settles. Look into the counterbores after printing: if the floor is stringy, scrape it flat
    and put an M5 washer (10 x 1) under each head; run a 5.5 mm drill through the hole by hand.
  - A flat plate on a round tube bears only on the two boss faces or the tube crown, like a cage foot ->
    heavy or off-centre cargo rocks it and works the bolts loose. Keep cargo centred and under 500 g.
  - Cargo ends, strap tail or a strap thicker than 2.5 mm on flush bosses rub the frame paint -> add
    frame-protection tape under the plate and where the cargo touches.
Accept:
  1. Both M5 bolts start by hand through the plate into the bosses (no forcing, plate lies flat).
  2. A button-head bolt (with or without washer) sits below the deck and takes >= 5 full turns in the boss.
  3. With the plate bolted on, a 25 mm strap pushes down one slot, under the plate and up the other.
  4. A spare tube strapped on does not shift when shaken hard by hand; no white marks on the deck.
  5. After a 30 min ride and 24 h, the bolts have not lost their snug torque (re-tighten once is OK).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm: frame under z=0, cargo on the deck at z=T, X along the frame tube.
META = dict(
    material="PETG",
    quality="strong",
    standing=False,
    # The deck is held at both ends of the channel: each end carries half, with the moment F*L/8 = F/2 * L/4. So half the
    # load, a quarter of the 31 mm span away from the section beside the strap slots.
    loads=[dict(at=(5.25, 0, 7.5), grams=250, root=((13.0, 0, 5.75), (1, 0, 0)))],
    force=[dict(at=(5.25, 0, 4.0), newtons=40, dir=(0, 0, 1), root=((13.0, 0, 5.75), (1, 0, 0)))],
    print_orientation=(180, 0, 0),  # deck on the bed: channel becomes an open pocket, load runs along layers
    supports="off",
    unsupported="stepped-bridge counterbores: 3.5 mm wide strips, both ends anchored",
    brim="auto",
)

# Parameters
BOSS_PITCH = 64.0                               # STANDARD bottle bosses
BOLT_D = obj("m5-screw")["clear_hole"]          # 5.5
HOLE_PLAY = 2.0                                 # extra length of the second bolt hole along X
HEAD_D = 12.5                                   # counterbore: 11.5 flanged button / 9.5 button / 8.5 cap
HEAD_DEPTH = 4.0
LENGTH = 90.0
WIDTH = 37.0
END_WIDTH = 20.0
THICK = 7.5
MID_HALF = 19.0                                 # full-width section is |x| <= MID_HALF
CORNER_R = 6.0
STRAP_SLOT_L = 27.5                             # for straps up to 25 mm wide
STRAP_SLOT_W = 4.5
BAR_W = 5.0                                     # outer bar beside each slot
CHANNEL_L = 31.0                                # relieved length under the deck (strap path)
CHANNEL_H = 4.0
CHANNEL_R = 1.5                                 # fillet at the channel roots
LAYER = 0.2                                     # layer height of the sliced process (see report slice line)
EDGE_CHAMFER = 0.4


SLOT_Y = WIDTH / 2 - BAR_W - STRAP_SLOT_W / 2
DECK_Z = (CHANNEL_H + THICK) / 2                # middle of the deck over the channel


def _probes() -> list[dict]:
    found = []
    for x, side in ((-BOSS_PITCH / 2, "round"), (BOSS_PITCH / 2, "long")):
        floor = THICK - HEAD_DEPTH
        found += [
            dict(kind="slot", a=(x, 0, THICK + 1), b=(x, 0, -1), d=5.0, what=f"M5 bolt, {side} hole"),
            dict(kind="free", a=(x, 0, THICK + 60), b=(x, 0, floor + 0.1), d=11.5, what=f"bolt head and key, {side} hole"),
            *[dict(kind="solid", a=(x, y, 0.1), b=(x, y, floor - 0.1), d=1.5, what=f"plate under the head, {side} hole")
              for y in (-4.5, 4.5)],
        ]
    for x in (-10, 0, 10):
        found += [dict(kind="free", a=(x, sy * SLOT_Y, THICK + 1), b=(x, sy * SLOT_Y, -1), d=4.0, what="strap slot") for sy in (-1, 1)]
        found.append(dict(kind="free", a=(x, -SLOT_Y - 1, 2.0), b=(x, SLOT_Y + 1, 2.0), d=3.5, what="strap path under the deck"))
    found.append(dict(kind="solid", a=(-CHANNEL_L / 2, 0, DECK_Z), b=(CHANNEL_L / 2, 0, DECK_Z), d=3.0, what="deck over the channel"))
    return found


META["probes"] = _probes()


def _footprint(d: float, play: float):
    """Round or elongated (along X) hole sketch."""
    return SlotOverall(d + play, d) if play > 0 else Circle(d / 2)


def _bolt_cutter(play: float) -> Part:
    """Through hole + head counterbore from the deck + stepped-bridge relief under the counterbore floor."""
    z_floor = THICK - HEAD_DEPTH
    cb = _footprint(HEAD_D, play)
    cut = extrude(Plane.XY * _footprint(BOLT_D, play), THICK)
    cut += extrude(Plane.XY.offset(z_floor) * cb, HEAD_DEPTH)
    band = cb & Rectangle(HEAD_D + play + 2, BOLT_D)            # first bridged layer leaves this band open
    cut += extrude(Plane.XY.offset(z_floor - LAYER) * band, LAYER)
    square = Rectangle(BOLT_D + play, BOLT_D)                   # second bridged layer leaves this open
    cut += extrude(Plane.XY.offset(z_floor - 2 * LAYER) * square, LAYER)
    return cut


def build() -> Part:
    hl, hw, he = LENGTH / 2, WIDTH / 2, END_WIDTH / 2
    outline = Polygon(                       # counter-clockwise, or extrude goes down and every cutter misses
        (-hl, -he), (-MID_HALF, -hw), (MID_HALF, -hw), (hl, -he),
        (hl, he), (MID_HALF, hw), (-MID_HALF, hw), (-hl, he),
        align=None,
    )
    outline = fillet(outline.vertices(), CORNER_R)
    part = extrude(Plane.XY * outline, THICK)
    part = chamfer(part.edges().group_by(Axis.Z)[-1], EDGE_CHAMFER)   # deck edge = bed edge when printed
    part = chamfer(part.edges().group_by(Axis.Z)[0], EDGE_CHAMFER)    # frame-side edge

    # strap channel under the centre deck, filleted roots
    channel = Box(CHANNEL_L, WIDTH + 2, CHANNEL_H, align=ON_BED)
    channel = fillet(channel.edges().filter_by(Axis.Y).group_by(Axis.Z)[-1], CHANNEL_R)
    part -= channel

    # strap slots through the deck
    slot_box = Box(STRAP_SLOT_L, STRAP_SLOT_W, THICK + 2, align=ON_BED)
    slot_box = fillet(slot_box.edges().filter_by(Axis.Z), 1.0)
    y_slot = SLOT_Y
    for sy in (-1, 1):
        part -= Pos(0, sy * y_slot, -1) * slot_box

    # bolt holes: one round, one elongated
    part -= Pos(-BOSS_PITCH / 2, 0, 0) * _bolt_cutter(0.0)
    part -= Pos(BOSS_PITCH / 2, 0, 0) * _bolt_cutter(HOLE_PLAY)
    return part
