"""usb-sd-card-holder: desk organizer for USB sticks and SD cards.

Spec: Holds 4 USB-A sticks and 6 SD cards (3 full-size + 3 microSD) in open-top slots arranged in two rows.
      Base sits on desk, stable footprint ~40 mm deep. All slots open to top for easy insertion/removal.
      Lowered rim at top for finger access to pull cards out.
Dimensions:
  - USB-A plug: 12 × 4.5 mm cross-section  STANDARD (USB spec), pocket depth ~12 mm  MEASURED
  - SD card: 24 × 2.1 mm  STANDARD (SD spec), pocket depth ~15 mm  MEASURED
  - MicroSD card: 11 × 1.0 mm  STANDARD (SD spec), pocket depth ~8 mm  MEASURED
  - Slot clearances: +0.6 mm width for slide fit  MEASURED (cadlib.FIT)
Assumptions: USB sticks protrude ~20 mm above holder; cards protrude ~10 mm for grip.
Risks: Thin dividers between slots (1.6 mm) might flex with force; slots too tight = cards jam, too loose = rattle.
Accept tests: All slots open to top (0 sealed cavities); stable base ≥12 deg tip angle; outer walls ≥3 mm thick.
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
USB_DEPTH = 12.0  # Pocket depth for USB-A plug
USB_CLEAR = 0.6

# SD card dimensions (STANDARD: SD spec)
SD_WIDTH = 24.0
SD_THICKNESS = 2.1
SD_DEPTH = 15.0  # Pocket depth for SD card
SD_CLEAR = 0.6

# MicroSD card dimensions (STANDARD: SD spec)
MICROSD_WIDTH = 11.0
MICROSD_THICKNESS = 1.0
MICROSD_DEPTH = 8.0  # Pocket depth for microSD card
MICROSD_CLEAR = 0.6

# Layout (two rows for stability)
NUM_USB = 4
NUM_SD = 3
NUM_MICROSD = 3
DIVIDER_WALL = 1.6
OUTER_WALL = 3.5
BASE_HEIGHT = 4.0
HOLDER_HEIGHT = 32.0
RIM_HEIGHT = 2.0  # Lowered rim at top for finger access


def build() -> Part:
    # Calculate widths for each section
    usb_slot_w = USB_WIDTH + USB_CLEAR
    sd_slot_w = SD_WIDTH + SD_CLEAR
    microsd_slot_w = MICROSD_WIDTH + MICROSD_CLEAR
    
    # Two rows: front row (USB + SD), back row (microSD)
    # Front row width
    front_row_slots = NUM_USB + NUM_SD
    front_width = (NUM_USB * usb_slot_w + (NUM_USB - 1) * DIVIDER_WALL + 
                   DIVIDER_WALL + 
                   NUM_SD * sd_slot_w + (NUM_SD - 1) * DIVIDER_WALL)
    
    # Back row width
    back_width = NUM_MICROSD * microsd_slot_w + (NUM_MICROSD - 1) * DIVIDER_WALL
    
    total_width = max(front_width, back_width) + 2 * OUTER_WALL
    
    # Slot depths in Y direction
    usb_slot_d = USB_THICKNESS + USB_CLEAR
    sd_slot_d = SD_THICKNESS + SD_CLEAR
    microsd_slot_d = MICROSD_THICKNESS + MICROSD_CLEAR
    
    # Two rows with spacing
    row_spacing = 8.0
    front_row_y = row_spacing / 2
    back_row_y = -row_spacing / 2
    
    total_depth = max(usb_slot_d, sd_slot_d) + microsd_slot_d + row_spacing + 2 * OUTER_WALL
    total_height = BASE_HEIGHT + HOLDER_HEIGHT
    
    # Base - use top_radius=0 to avoid overhangs on rounded top corners
    base = rounded_box(total_width, total_depth, total_height, 
                      radius=2.5, top_radius=0, bottom_chamfer=0.4)
    
    # Create slot cutters - MUST extend past the top to create open slots
    slots = []
    
    # Front row: USB slots (left side)
    x_pos = -total_width/2 + OUTER_WALL
    for i in range(NUM_USB):
        slot_x = x_pos + usb_slot_w/2
        # Extend cutter well beyond holder height to open the top
        cutter = Box(usb_slot_w, usb_slot_d, total_height + 10, 
                    align=(Align.CENTER, Align.CENTER, Align.MIN))
        cutter = Pos(slot_x, front_row_y, BASE_HEIGHT) * cutter
        slots.append(cutter)
        x_pos += usb_slot_w + DIVIDER_WALL
    
    # Front row: SD card slots (right side)
    x_pos += DIVIDER_WALL
    for i in range(NUM_SD):
        slot_x = x_pos + sd_slot_w/2
        cutter = Box(sd_slot_w, sd_slot_d, total_height + 10,
                    align=(Align.CENTER, Align.CENTER, Align.MIN))
        cutter = Pos(slot_x, front_row_y, BASE_HEIGHT) * cutter
        slots.append(cutter)
        x_pos += sd_slot_w + DIVIDER_WALL
    
    # Back row: MicroSD card slots (centered)
    x_pos = -back_width/2
    for i in range(NUM_MICROSD):
        slot_x = x_pos + microsd_slot_w/2
        cutter = Box(microsd_slot_w, microsd_slot_d, total_height + 10,
                    align=(Align.CENTER, Align.CENTER, Align.MIN))
        cutter = Pos(slot_x, back_row_y, BASE_HEIGHT) * cutter
        slots.append(cutter)
        x_pos += microsd_slot_w + DIVIDER_WALL
    
    # Subtract all slots
    result = base
    for slot in slots:
        result = result - slot
    
    # Add lowered rim cutters at top for finger access
    rim_cutter_front = Box(total_width + 1, usb_slot_d + sd_slot_d + 2, RIM_HEIGHT + 1,
                           align=(Align.CENTER, Align.CENTER, Align.MIN))
    rim_cutter_front = Pos(0, front_row_y, total_height - RIM_HEIGHT) * rim_cutter_front
    
    rim_cutter_back = Box(back_width + 2 * OUTER_WALL, microsd_slot_d + 2, RIM_HEIGHT + 1,
                          align=(Align.CENTER, Align.CENTER, Align.MIN))
    rim_cutter_back = Pos(0, back_row_y, total_height - RIM_HEIGHT) * rim_cutter_back
    
    result = result - rim_cutter_front - rim_cutter_back
    
    return result
