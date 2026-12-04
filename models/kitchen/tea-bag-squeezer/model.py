"""tea-bag-squeezer: handheld spatula tool to squeeze water from used tea bags before disposal.

Spec: Paddle-like press with drainage holes and ergonomic handle, for pressing tea bags against a cup rim
  or into a sink. Pressing surface 50×45 mm with 4×4 grid of 4 mm drainage holes, handle 95×20 mm.
Dimensions: All design choices (MEASURED: none; tool dimensions optimized for typical tea bag size).
Assumptions: Tea bags ~40-50 mm when folded; 4 mm holes provide drainage without bag material slipping through.
Risks: Handle may flex under heavy squeezing force; thin paddle edges may chip if dropped.
Accept test: Paddle flat, all holes open through, no thin walls <1.2mm, stable drainage, smooth surfaces.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

PADDLE_LENGTH = 50.0
PADDLE_WIDTH = 45.0
PADDLE_THICK = 3.0

HOLE_DIAMETER = 4.0
HOLE_SPACING = 8.0
HOLES_X = 4
HOLES_Y = 4

HANDLE_LENGTH = 95.0
HANDLE_WIDTH = 20.0
HANDLE_THICK = 8.0

FILLET_RADIUS = 2.0


def build() -> Part:
    paddle = rounded_box(PADDLE_LENGTH, PADDLE_WIDTH, PADDLE_THICK, 
                        radius=FILLET_RADIUS, bottom_chamfer=0.4)
    paddle = Pos(0, -PADDLE_WIDTH / 2, 0) * paddle
    
    handle = rounded_box(HANDLE_WIDTH, HANDLE_LENGTH, HANDLE_THICK, 
                        radius=FILLET_RADIUS, bottom_chamfer=0.4)
    handle = Pos(0, HANDLE_LENGTH / 2, 0) * handle
    
    part = paddle + handle
    
    hole_locs = GridLocations(HOLE_SPACING, HOLE_SPACING, HOLES_X, HOLES_Y)
    holes = Pos(0, -PADDLE_WIDTH / 2, 0) * (hole_locs * Cylinder(HOLE_DIAMETER / 2, PADDLE_THICK + 1, 
                                                                   align=(Align.CENTER, Align.CENTER, Align.MIN)))
    part = part - holes
    
    return part
