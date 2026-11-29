"""usb-sd-card-holder: desk organizer for USB sticks and SD cards.

Spec: Holds 4 USB-A sticks vertically and 6 SD cards (3 full-size + 3 microSD) in separate slots.
      Base sits on desk, cards/sticks insert from top. Minimal footprint for tidy desk storage.
Dimensions:
  - USB-A stick: 12 × 4.5 mm cross-section  STANDARD (USB spec)
  - SD card: 24 × 2.1 mm  STANDARD (SD spec)
  - MicroSD card: 11 × 1.0 mm  STANDARD (SD spec)
  - Slot clearances: +0.6 mm width for slide fit  MEASURED (cadlib.FIT)
Assumptions: USB sticks up to 60 mm long (exposed 25 mm above holder); cards protrude 8 mm for grip.
Risks: Thin dividers between slots (1.6 mm) might flex with force; slots too tight = cards jam, too loose = rattle.
Accept tests: Tree supports needed for vertical slot openings (non-intrusive, easy to remove).
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[
        dict(at=(0, 0, 40), grams=10),
    ],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# USB-A stick dimensions (STANDARD: USB spec)
USB_WIDTH = 12.0
USB_THICKNESS = 4.5
USB_DEPTH = 25.0
USB_CLEAR = 0.6

# SD card dimensions (STANDARD: SD spec)
SD_WIDTH = 24.0
SD_THICKNESS = 2.1
SD_DEPTH = 20.0
SD_CLEAR = 0.6

# MicroSD card dimensions (STANDARD: SD spec)
MICROSD_WIDTH = 11.0
MICROSD_THICKNESS = 1.0
MICROSD_DEPTH = 10.0
MICROSD_CLEAR = 0.6

# Layout
NUM_USB = 4
NUM_SD = 3
NUM_MICROSD = 3
DIVIDER_WALL = 1.6
OUTER_WALL = 3.0
BASE_HEIGHT = 4.0
HOLDER_HEIGHT = 30.0


def build() -> Part:
    # Calculate widths for each section
    usb_slot_w = USB_WIDTH + USB_CLEAR
    sd_slot_w = SD_WIDTH + SD_CLEAR
    microsd_slot_w = MICROSD_WIDTH + MICROSD_CLEAR
    
    usb_section_w = NUM_USB * usb_slot_w + (NUM_USB - 1) * DIVIDER_WALL
    sd_section_w = NUM_SD * sd_slot_w + (NUM_SD - 1) * DIVIDER_WALL
    microsd_section_w = NUM_MICROSD * microsd_slot_w + (NUM_MICROSD - 1) * DIVIDER_WALL
    
    total_width = usb_section_w + sd_section_w + microsd_section_w + 2 * DIVIDER_WALL + 2 * OUTER_WALL
    
    # Depths
    usb_slot_d = USB_THICKNESS + USB_CLEAR
    sd_slot_d = SD_THICKNESS + SD_CLEAR
    microsd_slot_d = MICROSD_THICKNESS + MICROSD_CLEAR
    
    max_slot_depth = max(usb_slot_d, sd_slot_d, microsd_slot_d)
    total_depth = max_slot_depth + 2 * OUTER_WALL
    
    # Base - use top_radius=0 to avoid overhangs on rounded top corners
    base = rounded_box(total_width, total_depth, BASE_HEIGHT + HOLDER_HEIGHT, 
                      radius=2.5, top_radius=0, bottom_chamfer=0.4)
    
    # Create slot cutters
    slots = []
    
    # Starting X position (left edge)
    x_pos = -total_width/2 + OUTER_WALL
    
    # USB slots
    for i in range(NUM_USB):
        slot_x = x_pos + usb_slot_w/2
        cutter = Box(usb_slot_w, usb_slot_d, USB_DEPTH, 
                    align=(Align.CENTER, Align.CENTER, Align.MIN))
        cutter = Pos(slot_x, 0, BASE_HEIGHT) * cutter
        slots.append(cutter)
        x_pos += usb_slot_w + DIVIDER_WALL
    
    # Divider space
    x_pos += DIVIDER_WALL
    
    # SD card slots
    for i in range(NUM_SD):
        slot_x = x_pos + sd_slot_w/2
        cutter = Box(sd_slot_w, sd_slot_d, SD_DEPTH,
                    align=(Align.CENTER, Align.CENTER, Align.MIN))
        cutter = Pos(slot_x, 0, BASE_HEIGHT) * cutter
        slots.append(cutter)
        x_pos += sd_slot_w + DIVIDER_WALL
    
    # Divider space
    x_pos += DIVIDER_WALL
    
    # MicroSD card slots
    for i in range(NUM_MICROSD):
        slot_x = x_pos + microsd_slot_w/2
        cutter = Box(microsd_slot_w, microsd_slot_d, MICROSD_DEPTH,
                    align=(Align.CENTER, Align.CENTER, Align.MIN))
        cutter = Pos(slot_x, 0, BASE_HEIGHT) * cutter
        slots.append(cutter)
        x_pos += microsd_slot_w + DIVIDER_WALL
    
    # Subtract all slots
    result = base
    for slot in slots:
        result = result - slot
    
    return result
