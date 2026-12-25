"""tick-remover: flat tick-removal hook with a fine (0.5 mm) and a wide (1.2 mm) V-slot + keyring hole.

How to use: pick the slot that fits (FINE "0.5" for nymphs / small ticks, WIDE "1.2" for adult ticks).
Lay the tool flat on the skin, slide the open V under the tick from the side until the tick's head
sits in the narrow end of the V (the thin wedge tip slides between skin and tick body). Keep light
contact with the skin, then slowly twist the tool a few full turns (or lift steadily) until the tick
lets go - do not squeeze the tick's body, do not use oil/heat. Disinfect the bite and the tool, wash
hands, note the date. If the head/mouthparts stay in the skin, the bite gets a spreading red rash,
or you get fever/flu symptoms in the following weeks: SEE A DOCTOR.

Spec: printed flat ("fine"), thin blade at both ends, flat face on the skin.
- Body 60 x 16 x 3 mm; blades 0.7 mm thick to 1 mm past the narrow end of the slot, so that the tool passes UNDER the tick
  and does not squeeze it; ramp to 3 mm behind that: DESIGN
- Slot ends 0.5 mm (nymphs) and 1.2 mm (adult ticks) wide, V 9 mm long: UNVERIFIED (typical sizes of tick tools)
- Keyring hole Ø5 for a small split ring: DESIGN
Assumptions: 0.5 mm tip gap is at the limit of a 0.4 nozzle (it prints as a gap of ~0.4-0.6 mm); clean any
stringing out of the slot with a blade before use.
Risks: the fine slot prints closed or stringy (visible against a light); a thin prong snaps if used as a lever or in a pocket: check both before a trip;
the body of a nymph that sits closer to the skin than 0.7 mm is still touched (twist slowly, do not pull).
Accept: a strip of paper slides to the end of the 0.5 slot, a 1 mm card to the end of the 1.2 slot; a 0.7 mm
blade next to the slot (calliper); the prongs bend and spring back when pressed lightly on a table; no burrs that scratch the skin.
Loads: none (hand force of a few newtons).
"""

from build123d import *

from cadlib import *

LENGTH = 60.0
WIDTH = 16.0
THICK = 3.0
BLADE_T = 0.7             # thickness beside the slots: this goes between skin and tick (the walls check fails at 0.6)
BLADE_LEN = 12.0          # thin part at each end, 1 mm longer than the slot
RAMP_LEN = 8.0            # from the blade up to full thickness
CORNER_R = 4.0
# V-slots: (tip gap, mouth width at the edge, V length)
FINE_GAP = 0.5
FINE_MOUTH = 4.0
WIDE_GAP = 1.2
WIDE_MOUTH = 5.5
V_LEN = 9.0
TAIL_LEN = 2.0            # parallel part at the tip gap
KEYRING_D = 5.0
TEXT_X = 6.3              # centre of the text (it reads across the tool) from the keyring hole
TEXT_SIZE = 6.5           # ~4.7 mm digits
TEXT_DEPTH = 0.6


def _slot_probes(x_end, d, gap, tick, what) -> list[dict]:
    """The narrow end is open through the full thickness, the mouth is open, both prongs are there, the tick's body
    (diameter `tick`) sits above the blade from the mouth to the narrow end and is not squeezed."""
    tail, prong = x_end + d * (V_LEN + TAIL_LEN / 2), x_end + d * 4.0
    return [
        dict(kind="free", a=(tail, 0, -1), b=(tail, 0, THICK + 1), d=0.8 * gap, what=f"{what} slot, narrow end"),
        dict(kind="free", a=(x_end - d, 0, BLADE_T / 2), b=(tail, 0, BLADE_T / 2), d=0.8 * gap,
             what=f"{what} slot, way in from the edge"),
        *[dict(kind="solid", a=(prong, s * 4.5, 0.05), b=(prong, s * 4.5, 0.65), d=2.0, what=f"{what} prong")
          for s in (1, -1)],
        *[dict(kind="free", a=(x, 0, BLADE_T + 0.02), b=(x, 0, 8), d=tick, what=f"{what}: room for the tick's body, {where}")
          for x, where in ((x_end + d * 4, "mouth"), (tail, "narrow end"))],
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
        *_slot_probes(-LENGTH / 2, +1, FINE_GAP, 3.0, "fine 0.5"),
        *_slot_probes(LENGTH / 2, -1, WIDE_GAP, 4.0, "wide 1.2"),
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
    top = x_end + d * (BLADE_LEN + RAMP_LEN)
    pts = [(top, THICK), (x_end + d * BLADE_LEN, BLADE_T), (x_end - d, BLADE_T), (x_end - d, THICK + 1), (top, THICK + 1)]
    return extrude(Plane.XZ * Polygon(*pts, align=None), WIDTH, both=True)


def build() -> Part:
    x0, x1 = -LENGTH / 2, LENGTH / 2
    part = rounded_box(LENGTH, WIDTH, THICK, radius=CORNER_R, bottom_chamfer=0.2)  # 0.5 mm edge left on the blades
    part -= _taper(x0, +1)
    part -= _taper(x1, -1)
    part -= _v_slot(x0, +1, FINE_GAP, FINE_MOUTH)
    part -= _v_slot(x1, -1, WIDE_GAP, WIDE_MOUTH)
    part -= Pos(0, 0, -1) * Cylinder(KEYRING_D / 2, THICK + 2, align=ON_BED)
    for txt, x in (("0.5", -TEXT_X), ("1.2", TEXT_X)):
        part -= Pos(x, 0, THICK - TEXT_DEPTH) * Rot(0, 0, 90) * label(txt, size=TEXT_SIZE, depth=TEXT_DEPTH + 1)
    return part
