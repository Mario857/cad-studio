"""screwdriver-bit-index: organizer tray for standard 1/4" hex screwdriver bits.

Spec: Desktop tray that holds 20 standard hex bits (Phillips, Torx, hex, etc.) upright in a 4×5 grid.
Each bit sits in a hex-shaped socket with enough depth to hold it securely but allow easy removal.
Dimensions:
  - Bit hex size: 6.35 mm across flats (1/4" standard)  STANDARD
  - Socket size: 6.6 mm across flats (slide fit clearance)
  - Bit length: typically 25 mm standard bits  STANDARD
  - Socket depth: 12 mm (holds bit securely, leaves ~13 mm exposed for gripping)
  - Grid spacing: 16 mm centers (adequate wall thickness between sockets)
Assumptions: Standard 1/4" hex bits (the most common type). Tray sits on desk or in drawer.
Risks: Thin walls between sockets could crack if dropped; minimum 2 mm walls enforced.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

BIT_HEX_AF = 6.35
BIT_CLEAR = clearance(BIT_HEX_AF, "slide")
SOCKET_DEPTH = 12.0
BASE_THICKNESS = 2.0
GRID_SPACING = 16.0
GRID_COLS = 4
GRID_ROWS = 5
CORNER_RADIUS = 3.0
BOTTOM_CHAMFER = 0.4


def build() -> Part:
    total_width = (GRID_COLS - 1) * GRID_SPACING + 2 * GRID_SPACING
    total_depth = (GRID_ROWS - 1) * GRID_SPACING + 2 * GRID_SPACING
    total_height = BASE_THICKNESS + SOCKET_DEPTH
    
    base = rounded_box(
        total_width,
        total_depth,
        total_height,
        radius=CORNER_RADIUS,
        bottom_chamfer=BOTTOM_CHAMFER
    )
    
    hex_cutter = RegularPolygon(BIT_CLEAR / 2, 6, major_radius=False, 
                                 align=(Align.CENTER, Align.CENTER))
    hex_hole = extrude(Plane.XY * hex_cutter, SOCKET_DEPTH + 0.1)
    hex_hole = Pos(0, 0, BASE_THICKNESS) * hex_hole
    
    chamfer_size = 0.8
    chamfer_top = RegularPolygon((BIT_CLEAR + chamfer_size * 2) / 2, 6, 
                                  major_radius=False,
                                  align=(Align.CENTER, Align.CENTER))
    chamfer_cone = loft([
        Plane.XY.offset(BASE_THICKNESS + SOCKET_DEPTH) * hex_cutter,
        Plane.XY.offset(BASE_THICKNESS + SOCKET_DEPTH + chamfer_size) * chamfer_top
    ])
    
    combined_cutter = hex_hole + chamfer_cone
    
    x_start = -(GRID_COLS - 1) * GRID_SPACING / 2
    y_start = -(GRID_ROWS - 1) * GRID_SPACING / 2
    
    holes = []
    for row in range(GRID_ROWS):
        for col in range(GRID_COLS):
            x = x_start + col * GRID_SPACING
            y = y_start + row * GRID_SPACING
            holes.append(Pos(x, y, 0) * combined_cutter)
    
    result = base
    for hole in holes:
        result = result - hole
    
    return result
