"""usb-sd-card-holder: desk block for 4 USB-A sticks, 3 SD cards and 3 microSD cards.

Spec: Front row (-Y): USB sticks standing on their plugs, then microSD cards. Back row: SD cards. Every pocket has its own depth, so
that each item stands up far enough to grip: SD 17 mm, microSD 7 mm, USB sticks with their whole body.
Dimensions:
  - USB-A plug 12 x 4.5 mm, 12 long; pocket 12 deep  STANDARD USB 2.0
  - SD card 32 x 24 x 2.1 mm; pocket 15 deep  STANDARD SD specification
  - microSD card 15 x 11 x 1.0 mm; pocket 8 deep  STANDARD SD specification
  - Pocket = item + 0.6 mm (0.3 mm of play per side)  DESIGN
  - USB pitch 22 mm: a limit, not a fit: stick bodies up to 20 mm wide stand side by side  DESIGN
  - Rows 15 mm apart (room for fingers), floor 4 mm under the deepest pocket  DESIGN
Assumptions: sticks with a normal metal plug, not the flat boards without a shell (they stand loose).
Loads: none (sticks and cards weigh a few grams).
Risks: a stick wider than 20 mm covers its neighbour's pocket. Blobs in the 1.6 mm microSD slot make a card jam: clean the slot
with a card-thin blade.
Accept: every card and stick drops in under its own weight and can be pulled out with two fingers.
"""

from build123d import *

from cadlib import *

CLEAR = 0.6              # total play per pocket

# item width, thickness, pocket depth
USB_W, USB_T, USB_DEPTH = 12.0, 4.5, 12.0
SD_W, SD_T, SD_DEPTH = 24.0, 2.1, 15.0
MICROSD_W, MICROSD_T, MICROSD_DEPTH = 11.0, 1.0, 8.0

NUM_USB, NUM_SD, NUM_MICROSD = 4, 3, 3
USB_BODY_W = 20.0        # widest stick body that does not touch its neighbour
USB_PITCH = USB_BODY_W + 2.0
MICROSD_PITCH = 16.0
SD_PITCH = 44.0
ROW_GAP = 15.0           # centre to centre
FLOOR_T = 4.0
LENGTH = 141.0
DEPTH = 32.0
HEIGHT = FLOOR_T + SD_DEPTH

FRONT_Y, BACK_Y = -ROW_GAP / 2, ROW_GAP / 2
USB_X = [-LENGTH / 2 + 13 + i * USB_PITCH for i in range(NUM_USB)]
MICROSD_X = [USB_X[-1] + 19 + i * MICROSD_PITCH for i in range(NUM_MICROSD)]
SD_X = [(i - (NUM_SD - 1) / 2) * SD_PITCH for i in range(NUM_SD)]
POCKETS = ([("USB", x, FRONT_Y, USB_W, USB_T, USB_DEPTH) for x in USB_X]
           + [("microSD", x, FRONT_Y, MICROSD_W, MICROSD_T, MICROSD_DEPTH) for x in MICROSD_X]
           + [("SD", x, BACK_Y, SD_W, SD_T, SD_DEPTH) for x in SD_X])


def pocket_probes() -> list[dict]:
    """Each pocket: open for the item down to its own floor, and solid right below that floor."""
    probes = []
    for name, x, y, w, t, depth in POCKETS:
        floor = HEIGHT - depth
        for dx in (-(w - t) / 2, (w - t) / 2):
            probes.append(dict(kind="free", a=(x + dx, y, HEIGHT + 1), b=(x + dx, y, floor + 0.1), d=t, what=f"{name} pocket"))
        probes.append(dict(kind="solid", a=(x, y, floor - 0.1), b=(x, y, floor - 3), d=t, what=f"{name} pocket floor"))
    return probes


META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
    probes=pocket_probes(),
)


def build() -> Part:
    block = rounded_box(LENGTH, DEPTH, HEIGHT, radius=2.5)
    block = chamfer(block.edges().group_by(Axis.Z)[-1], 0.8)
    for _, x, y, w, t, depth in POCKETS:
        block -= Pos(x, y, HEIGHT - depth) * Box(w + CLEAR, t + CLEAR, depth + 1, align=ON_BED)
    return block
