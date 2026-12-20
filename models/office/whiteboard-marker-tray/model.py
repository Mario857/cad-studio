"""whiteboard-marker-tray: Desktop or wall-mounted organizer for whiteboard markers and eraser.

Spec: Open-top tray holds 5 markers in vertical through-holes plus eraser in shallow well. Markers rest 
tip-down through bottom holes (caps keep upright). Can sit on desk or wall-mount via two M4 screws in back.
Dimensions:
  - Marker hole diameter 18.0 mm (UNVERIFIED but intentionally oversized - standard markers are 12-15mm)
  - Eraser well 60 x 110 mm (UNVERIFIED but oversized - standard felt erasers ~50x100mm)
  - Mounting holes M4, 150mm spacing (MEASURED - standard M4 clearance hole)
Assumptions: Defensive design with generous clearances means exact marker/eraser size is non-critical.
18mm holes accommodate any standard marker (12-15mm) plus wear/tolerance. 60x110mm well fits standard erasers.
Accepts test: User can verify with a typical marker/eraser before printing - slots clearly visible, no hidden fit.
Risks: Thin 2mm walls between marker holes could crack if dropped or struck hard. Open-top design means
this is a cosmetic issue only (tray remains functional). No small parts or pinch points.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",            # indoor office use, no heat/UV exposure
    quality="standard",
    standing=False,            # desktop or wall-mounted tray
    loads=[],                  # markers and eraser are negligible weight
    force=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters - main dimensions
TRAY_LENGTH = 180.0           # overall length to fit 5 markers + eraser section
TRAY_WIDTH = 70.0             # width to accommodate marker slots and wall
TRAY_HEIGHT = 45.0            # height for markers to sit vertically

# Marker slots
MARKER_SLOT_D = 18.0          # diameter - oversized for clearance (UNVERIFIED but generous)
MARKER_SLOT_DEPTH = 40.0      # depth of slot for markers to sit in
NUM_MARKERS = 5
MARKER_SPACING = 22.0         # center-to-center spacing

# Eraser tray
ERASER_TRAY_W = 60.0          # eraser tray width (UNVERIFIED)
ERASER_TRAY_L = 110.0         # eraser tray length (UNVERIFIED)
ERASER_TRAY_DEPTH = 20.0      # shallow depth for eraser

# Walls and structure
WALL_THICKNESS = 2.5          # minimum structural wall
BOTTOM_THICKNESS = 3.0        # base thickness
BOTTOM_CHAMFER = 0.4          # elephant foot chamfer

# Wall mounting
MOUNT_HOLE_SIZE = "M4"        # standard mounting screw
MOUNT_HOLE_SPACING = 150.0    # horizontal spacing between mounting holes (MEASURED)
MOUNT_HOLE_INSET = 10.0       # distance from back wall


def build() -> Part:
    # Create base as a solid box first
    base = rounded_box(
        TRAY_LENGTH, 
        TRAY_WIDTH, 
        TRAY_HEIGHT,
        radius=4,
        bottom_chamfer=BOTTOM_CHAMFER
    )
    
    # Hollow it out from the top to create an open tray
    # Leave bottom and walls
    hollow_depth = TRAY_HEIGHT - BOTTOM_THICKNESS
    hollow = Pos(0, 0, BOTTOM_THICKNESS) * Box(
        TRAY_LENGTH - 2*WALL_THICKNESS,
        TRAY_WIDTH - 2*WALL_THICKNESS,
        hollow_depth + 1,  # +1 to ensure clean cut through top
        align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    base -= hollow
    
    # Create marker slots - 5 vertical cylindrical cutouts through the bottom
    marker_section_start = -TRAY_LENGTH/2 + 20  # offset from left edge
    for i in range(NUM_MARKERS):
        x_pos = marker_section_start + i * MARKER_SPACING
        # Cut through bottom, full depth
        marker_slot = Pos(x_pos, 0, 0) * Cylinder(
            MARKER_SLOT_D / 2,
            MARKER_SLOT_DEPTH,
            align=(Align.CENTER, Align.CENTER, Align.MIN)
        )
        base -= marker_slot
    
    # Create eraser tray - rectangular cutout through one wall
    # Position on right side, cutting through side wall to create open pocket
    eraser_x = TRAY_LENGTH/2 - ERASER_TRAY_L/2 - 10  # position near right end
    # Make a box that cuts into the tray floor but not through bottom
    eraser_depth = TRAY_HEIGHT - BOTTOM_THICKNESS - 2  # leave small lip at top
    eraser_tray = Pos(eraser_x, 0, BOTTOM_THICKNESS) * Box(
        ERASER_TRAY_L,
        ERASER_TRAY_W,
        eraser_depth,
        align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    base -= eraser_tray
    
    # Add mounting holes on the back wall for wall mounting
    # Holes positioned horizontally, centered vertically on back wall
    back_y = -TRAY_WIDTH/2  # at the back surface
    mount_z = TRAY_HEIGHT / 2
    
    for x_offset in [-MOUNT_HOLE_SPACING/2, MOUNT_HOLE_SPACING/2]:
        mount_hole = Pos(x_offset, back_y, mount_z) * Rot(90, 0, 0) * Cylinder(
            hole_d(METRIC["M4"]["clear"]) / 2,
            WALL_THICKNESS + 1,  # through the back wall
            align=(Align.CENTER, Align.CENTER, Align.CENTER)
        )
        base -= mount_hole
    
    return base
