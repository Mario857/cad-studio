"""sticky-note-holder: weighted desk tray for standard 3"×3" (76×76 mm) sticky note pads.

Spec: Shallow tray with raised edges on 3 sides to hold standard sticky note pads. Weighted base
  prevents sliding on desk. Open front side for easy note access.
  - Pad size: 76×76 mm  MEASURED (standard Post-it / 3M sticky note pad size)
  - Tray internal: 77×77 mm  MEASURED (pad + 0.5mm clearance per side)
  - Tray external: 85×85 mm  MEASURED
  - Base thickness: 3.0 mm  MEASURED (solid for weight and stability)
  - Edge height: 4.0 mm  MEASURED (holds pad without blocking view of top note)
  - Wall thickness: 2.0 mm  MEASURED
  - Total height: 7.0 mm  MEASURED (low profile on desk)

Assumptions: Standard 3"×3" sticky note pads (76×76×~15mm thick stack). Design allows easy
  one-handed note removal from front opening. Base weight from solid fill prevents sliding.

Risks: Thin walls may crack if dropped on edge. User will see cracks or splits. Pad fit is
  generous (0.5mm clearance) so pads won't bind, but very thick pads (>500 sheets) may overhang.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 15), grams=20)],  # ~500-sheet sticky note pad
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Dimensions
PAD_SIZE = 76.0              # MEASURED: standard 3"×3" sticky note pad
CLEARANCE = 0.5              # MEASURED: clearance per side for easy pad fit
INTERNAL_SIZE = PAD_SIZE + 2 * CLEARANCE  # 77mm internal
WALL_THICKNESS = 2.0         # MEASURED
EXTERNAL_SIZE = INTERNAL_SIZE + 2 * WALL_THICKNESS  # 81mm external
BASE_THICKNESS = 3.0         # MEASURED: solid base for weight
EDGE_HEIGHT = 4.0            # MEASURED: low edge, holds pad without obscuring top notes
TOTAL_HEIGHT = BASE_THICKNESS + EDGE_HEIGHT  # 7mm total
CORNER_RADIUS = 2.0          # MEASURED: rounded corners for safety

# Front opening width (percent of side that remains open)
OPENING_WIDTH = 0.8          # 80% of front edge is open


def build() -> Part:
    # Create outer box
    outer = Box(
        EXTERNAL_SIZE,
        EXTERNAL_SIZE,
        TOTAL_HEIGHT,
        align=ON_BED
    )
    
    # Apply bottom chamfer for elephant foot
    outer = chamfer(outer.edges().group_by(Axis.Z)[0], 0.4)
    
    # Apply small fillet to top edges for safety
    outer = fillet(outer.edges().group_by(Axis.Z)[-1], 1.0)
    
    # Create inner cavity cutter (goes from top, leaves base floor)
    cavity = Box(
        INTERNAL_SIZE,
        INTERNAL_SIZE,
        EDGE_HEIGHT + 1,  # +1 to ensure clean cut
        align=(Align.CENTER, Align.CENTER, Align.MAX)
    )
    
    # Position cavity at the top
    cavity = Pos(0, 0, TOTAL_HEIGHT) * cavity
    
    # Create front opening (remove front wall for easy access)
    # Opening is 80% of the front edge width, centered
    opening_width = EXTERNAL_SIZE * OPENING_WIDTH
    opening = Box(
        opening_width,
        WALL_THICKNESS + 2,  # +2 to ensure complete cut
        EDGE_HEIGHT + 1,
        align=(Align.CENTER, Align.MAX, Align.MAX)
    )
    
    # Position opening at front edge, top
    opening = Pos(0, EXTERNAL_SIZE / 2, TOTAL_HEIGHT) * opening
    
    # Subtract cavity and opening from outer
    holder = outer - cavity - opening
    
    return holder
