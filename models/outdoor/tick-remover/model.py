"""tick-remover: flat tick-removal hook with a fine (0.5 mm) and a wide (1.2 mm) V-slot + keyring hole.

How to use: pick the slot that fits (FINE "0.5" for nymphs / small ticks, WIDE "1.2" for adult ticks).
Lay the tool flat on the skin, slide the open V under the tick from the side until the tick's head
sits in the narrow end of the V (the thin wedge tip slides between skin and tick body). Keep light
contact with the skin, then slowly twist the tool a few full turns (or lift steadily) until the tick
lets go - do not squeeze the tick's body, do not use oil/heat. Disinfect the bite and the tool, wash
hands, note the date. If the head/mouthparts stay in the skin, the bite gets a spreading red rash,
or you get fever/flu symptoms in the following weeks: SEE A DOCTOR.

Spec: printed flat ("fine"), taper on top, flat face on the skin.
- Body 60 x 16 x 3 mm, wedge tips 1.2 mm thick: DESIGN
- Slot ends 0.5 mm (nymphs) and 1.2 mm (adult ticks) wide, V 9 mm long: UNVERIFIED (typical sizes of tick tools)
- Keyring hole Ø5 for a small split ring: DESIGN
Assumptions: 0.5 mm tip gap is at the limit of a 0.4 nozzle (it prints as a gap of ~0.4-0.6 mm); clean any
stringing out of the slot with a blade before use.
Risks: the fine slot prints closed or stringy (visible against a light); a prong tip snaps if used as a lever.
Accept: a strip of paper slides to the end of the 0.5 slot, a 1 mm card to the end of the 1.2 slot; both prongs
survive a firm push on a table edge; no burrs that scratch the skin.
Loads: none (hand force of a few newtons).
"""

from build123d import *

from cadlib import *

LENGTH = 60.0
WIDTH = 16.0
THICK = 3.0
TIP_THICK = 1.2           # wedge tip thickness
TAPER_LEN = 14.0          # wedge length at each end
CORNER_R = 4.0
# V-slots: (tip gap, mouth width at the edge, V length)
FINE_GAP = 0.5
FINE_MOUTH = 4.0
WIDE_GAP = 1.2
WIDE_MOUTH = 5.5
V_LEN = 9.0
TAIL_LEN = 2.0            # parallel part at the tip gap
KEYRING_D = 5.0
TEXT_SIZE = 7.0           # ~5 mm digits
TEXT_DEPTH = 0.6


def _slot_probes(x_end, d, gap, what) -> list[dict]:
    """The narrow end is open through the full thickness, the mouth is open, both prongs are there."""
    tail, prong = x_end + d * (V_LEN + TAIL_LEN / 2), x_end + d * 4.0
    return [
        dict(kind="free", a=(tail, 0, -1), b=(tail, 0, THICK + 1), d=0.8 * gap, what=f"{what} slot, narrow end"),
        dict(kind="free", a=(x_end - d, 0, TIP_THICK / 2), b=(tail, 0, TIP_THICK / 2), d=0.8 * gap,
             what=f"{what} slot, way in from the edge"),
        *[dict(kind="solid", a=(prong, s * 4.5, 0.5), b=(prong, s * 4.5, 1.5), d=2.0, what=f"{what} prong")
          for s in (1, -1)],
    ]


META = dict(
    material="ABS",
    quality="fine",
    standing=False,
    loads=[],
    print_orientation=(0, 0, 0),  # flat
    supports="off",
    brim="auto",
    probes=[
        *_slot_probes(-LENGTH / 2, +1, FINE_GAP, "fine 0.5"),
        *_slot_probes(LENGTH / 2, -1, WIDE_GAP, "wide 1.2"),
        dict(kind="hole", a=(0, 0, -1), b=(0, 0, THICK + 1), d=4.5, what="keyring"),
    ],
)


def _v_slot(x_end, direction, gap, mouth) -> Part:
    """V-slot cutter open at x_end, pointing inward (direction = -1 at the +X end)."""
    d = direction
    pts = [
        (x_end - d * 1.0, mouth / 2 + 0.6), (x_end, mouth / 2), (x_end + d * V_LEN, gap / 2),
        (x_end + d * (V_LEN + TAIL_LEN), gap / 2), (x_end + d * (V_LEN + TAIL_LEN), -gap / 2),
        (x_end + d * V_LEN, -gap / 2), (x_end, -mouth / 2), (x_end - d * 1.0, -mouth / 2 - 0.6),
    ]
    # both=True: the winding of the points must not decide on which side the cutter lands
    return extrude(Plane.XY.offset(THICK / 2) * Polygon(*pts, align=None), THICK, both=True)


def _taper(x_end, direction) -> Part:
    d = direction
    pts = [(x_end + d * TAPER_LEN, THICK), (x_end, TIP_THICK), (x_end - d, TIP_THICK),
           (x_end - d, THICK + 1), (x_end + d * TAPER_LEN, THICK + 1)]
    return extrude(Plane.XZ * Polygon(*pts, align=None), WIDTH, both=True)


def build() -> Part:
    x0, x1 = -LENGTH / 2, LENGTH / 2
    part = rounded_box(LENGTH, WIDTH, THICK, radius=CORNER_R)
    part -= _taper(x0, +1)
    part -= _taper(x1, -1)
    part -= _v_slot(x0, +1, FINE_GAP, FINE_MOUTH)
    part -= _v_slot(x1, -1, WIDE_GAP, WIDE_MOUTH)
    part -= Pos(0, 0, -1) * Cylinder(KEYRING_D / 2, THICK + 2, align=ON_BED)
    for txt, x in (("0.5", x0 + TAPER_LEN + 6), ("1.2", x1 - TAPER_LEN - 6)):
        part -= Pos(x, 0, THICK - TEXT_DEPTH) * label(txt, size=TEXT_SIZE, depth=TEXT_DEPTH + 1)
    return part
