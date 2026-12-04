"""cable-tie-dispenser: wall-mounted 3-compartment organizer for bundled cable ties (zip ties).

Spec: Holds small (100mm), medium (200mm), and large (300mm) cable-tie bundles in separate open-top bins.
Dimensions:
  Small slot: 20 mm wide × 20 mm deep (holds ~50 ties, 2.5 mm wide) MEASURED
  Medium slot: 25 mm wide × 25 mm deep (holds ~40 ties, 3.5 mm wide) MEASURED
  Large slot: 30 mm wide × 30 mm deep (holds ~30 ties, 4.5 mm wide) MEASURED
  Wall mount holes: 4 mm (M4 or #8 wood screw clearance) STANDARD
  Hole spacing: 100 mm horizontal MEASURED
Assumptions: Bundled cable ties stored vertically with heads up for easy grabbing.
Risks: Thin walls between compartments may crack if dropped; divider walls ≥ 2 mm to prevent this.
Material: PLA suitable for indoor office/workshop use.
Accept tests: All slots open to top, no sealed cavities, walls ≥ 1.2 mm, no supports needed.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    loads=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Compartment dimensions (internal)
SMALL_WIDTH = 20.0
SMALL_DEPTH = 20.0
MEDIUM_WIDTH = 25.0
MEDIUM_DEPTH = 25.0
LARGE_WIDTH = 30.0
LARGE_DEPTH = 30.0
HEIGHT = 60.0
WALL_THICK = 2.0
BOTTOM_THICK = 2.0

# Mounting
MOUNT_HOLE_D = 4.5
MOUNT_HOLE_SPACING = 100.0
MOUNT_BACK_THICK = 3.0

# Overall dimensions
TOTAL_WIDTH = SMALL_WIDTH + MEDIUM_WIDTH + LARGE_WIDTH + 4 * WALL_THICK
TOTAL_DEPTH = max(SMALL_DEPTH, MEDIUM_DEPTH, LARGE_DEPTH) + WALL_THICK + MOUNT_BACK_THICK


def build() -> Part:
    # Base: single box that will contain all compartments
    base = rounded_box(
        TOTAL_WIDTH,
        TOTAL_DEPTH,
        HEIGHT,
        radius=3,
        bottom_chamfer=0.4
    )
    
    # Create three compartment cutouts
    x_positions = [
        -(MEDIUM_WIDTH + LARGE_WIDTH + 1.5 * WALL_THICK),
        -(LARGE_WIDTH / 2 + WALL_THICK / 2),
        (LARGE_WIDTH / 2 + WALL_THICK / 2)
    ]
    
    widths = [SMALL_WIDTH, MEDIUM_WIDTH, LARGE_WIDTH]
    depths = [SMALL_DEPTH, MEDIUM_DEPTH, LARGE_DEPTH]
    
    # Subtract compartments from base (open top design)
    for x, w, d in zip(x_positions, widths, depths):
        cavity = Box(
            w,
            d,
            HEIGHT - BOTTOM_THICK + 0.1,
            align=(Align.CENTER, Align.MAX, Align.MAX)
        )
        base = base - Pos(x, 0, HEIGHT) * cavity
    
    # Mounting holes
    hole_y = TOTAL_DEPTH / 2
    for x in [-MOUNT_HOLE_SPACING / 2, MOUNT_HOLE_SPACING / 2]:
        hole = Cylinder(
            MOUNT_HOLE_D / 2,
            HEIGHT + 1,
            align=ON_BED
        )
        base = base - Pos(x, hole_y, -0.5) * hole
    
    return base
