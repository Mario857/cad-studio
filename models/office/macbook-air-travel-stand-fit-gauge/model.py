"""macbook-air-travel-stand-fit-gauge: comb of 8 hook slots for a MacBook Air base front edge.

Brief for the stand this gauge unlocks (macbook-air-travel-stand, not built yet):
  Function: desk stand for a 13" or 15" MacBook, three tilt/height positions, stable in use,
    folds or packs small enough to travel. Indoor desk; it rides in a bag, so PETG not PLA.
  Differs from office/travel-laptop-stand: that stand is for the 2019-2020 MacBook Pro 13/15
    and its hook slot is 12.0 mm, gauged on that thicker base. Current 13" and 15" MacBooks
    are the Air (closed 11.3 / 11.5 mm, lid + base). The base front edge the hook must grip
    is not published.
  Loads: laptop weight on the rest and the front lip, plus a light hand bump; not typed on.
  Mechanism planned: three positive stops, a lip that keeps the front edge from sliding off.

Feature under test: the hook slot of that stand, slid over the base front edge with the lid open.
Slot widths 5, 6, 7, 8, 9, 10, 11, 12 mm (the number under each slot is its width in mm),
each 10 mm deep, 0.6 mm lead-in, in a 5 mm plate. Closed Air thickness is the ceiling: the
base alone is thinner, and a 12 mm slot is already loose on the older Pro gauge result.
How to use: open the lid. Near a front corner, slide each slot onto the base edge, smallest
first. Stop at the first slot that goes on and comes off with no force and no scraping.
Do that on every MacBook the stand must take. Report the number(s).

Dimensions
  slot widths 5..12 step 1.0     DESIGN (the range this gauge offers; modelled size, no compensation)
  slot depth 10, plate 5, tooth 4, spine 10, lead-in 0.6     DESIGN
  laptop 13" Air 304.1 x 215.0 x 11.3 closed, 1.23 kg        STANDARD (Apple, MacBook Air 13-inch M5)
  laptop 15" Air 340.4 x 237.6 x 11.5 closed, 1.51 kg        STANDARD (Apple, MacBook Air 15-inch M5)
Assumptions: no case on the laptop; the front edge is the same thickness near both corners;
  the stand will be PETG, so this gauge is PETG too.
Loads: none, hand pressure only.
Risks: forcing a tight slot can mark the anodising. Elephant foot makes the bed side of a slot
  read tight: try the slot from the numbered top face. A slot that is free but rattles is too wide.
Accept: one slot per laptop slides on freely, and the next smaller slot does not.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="off",
)

SIZES = [5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0]  # slot widths offered (mm)
SLOT_DEPTH = 10.0
TOOTH = 4.0
SPINE = 10.0
PLATE_T = 5.0
LEAD_IN = 0.6
NUM_SIZE = 5.0
NUM_H = 0.6
CORNER_R = 1.5
LENGTH = sum(SIZES) + TOOTH * (len(SIZES) + 1)
HEIGHT = SPINE + SLOT_DEPTH


def slot_origin(i: int) -> float:
    """Left edge of slot i, with the comb centred on X."""
    x = -LENGTH / 2 + TOOTH
    for size in SIZES[:i]:
        x += size + TOOTH
    return x


def gauge_probes() -> list:
    """Through-cut edge slots are open on +Y and through the plate, so they are proved
    with a free insertion path and solid teeth/spine, not with a walled slot probe."""
    y0 = -HEIGHT / 2
    probes = []
    for i, size in enumerate(SIZES):
        x = slot_origin(i)
        cx = x + size / 2
        probes.append(dict(
            kind="free",
            a=(cx, y0 + HEIGHT + 2.0, PLATE_T / 2),
            b=(cx, y0 + SPINE + 0.8, PLATE_T / 2),
            d=size - 0.4,
            what=f"slot {size:g} accepts a {size - 0.4:g} mm edge",
        ))
        probes.append(dict(
            kind="solid",
            a=(x - 0.8, y0 + SPINE + SLOT_DEPTH / 2, 1.2),
            b=(x - 0.8, y0 + SPINE + SLOT_DEPTH / 2, PLATE_T - 1.2),
            d=1.0,
            what=f"slot {size:g} left wall",
        ))
        probes.append(dict(
            kind="solid",
            a=(cx, y0 + SPINE - 1.2, 1.2),
            b=(cx, y0 + SPINE - 1.2, PLATE_T - 1.2),
            d=1.0,
            what=f"slot {size:g} spine stop",
        ))
    return probes


META["probes"] = gauge_probes()


def build() -> Part:
    part = Box(LENGTH, HEIGHT, PLATE_T, align=ON_BED)
    part = fillet(part.edges().filter_by(Axis.Z), CORNER_R)
    part = chamfer(part.edges().group_by(Axis.Z)[0], 0.4)

    y0 = -HEIGHT / 2
    for i, size in enumerate(SIZES):
        x = slot_origin(i)
        # slot open towards +Y; points counter-clockwise
        mouth = Polygon(
            (x, y0 + SPINE),
            (x + size, y0 + SPINE),
            (x + size, y0 + HEIGHT - LEAD_IN),
            (x + size + LEAD_IN, y0 + HEIGHT + 0.01),
            (x - LEAD_IN, y0 + HEIGHT + 0.01),
            (x, y0 + HEIGHT - LEAD_IN),
            align=None,
        )
        part -= Pos(0, 0, -1) * extrude(mouth, PLATE_T + 2)
        text = label(f"{size:g}", size=NUM_SIZE, depth=NUM_H)
        box = text.bounding_box()
        cx = x + size / 2
        part += Pos(cx - (box.min.X + box.max.X) / 2,
                    y0 + SPINE / 2 - (box.min.Y + box.max.Y) / 2,
                    PLATE_T) * text
    return part
