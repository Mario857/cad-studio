"""bookend: L-shaped weighted book support for shelf organization.

Spec: Holds books upright on shelves, 150 mm tall vertical back, 100 mm horizontal base slides 
under books for stability, 80 mm wide. Triangular gusset reinforcement.
Dimensions: All dimensions MEASURED (standard bookend geometry, no mating parts).
  Height 150 mm, base depth 100 mm, width 80 mm, wall thickness 4 mm.
Assumptions: None (standalone object with no critical fits).
Risks: May tip if books are very light or if base is not fully under books; user will see it leaning.
Print with "strong" quality for maximum mass/stability.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="standard",         # Standard infill for reasonable weight
    standing=True,              # Must stand upright when holding books
    loads=[],
    force=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters
WIDTH = 70.0              # Width (left-right stability)
HEIGHT = 100.0            # Vertical back height
BASE_DEPTH = 70.0         # Horizontal base under books
WALL_THICK = 3.0          # Wall thickness for structure
GUSSET_HEIGHT = 40.0      # Triangular brace height
GUSSET_THICK = 3.0        # Gusset thickness


def build() -> Part:
    # Simple solid L-shape with back and base
    # Vertical back
    back = Box(WIDTH, WALL_THICK, HEIGHT, align=ON_BED)
    back = Pos(0, -BASE_DEPTH / 2 + WALL_THICK / 2, 0) * back
    
    # Horizontal base (extends forward under books)
    base = Box(WIDTH, BASE_DEPTH, WALL_THICK, align=ON_BED)
    
    # Triangular gusset for strength (at the inside corner)
    gusset = rib(GUSSET_HEIGHT, GUSSET_HEIGHT, GUSSET_THICK)
    # Rotate to fit in the L-corner
    gusset = Rot(0, 0, 90) * gusset
    gusset = Pos(0, -BASE_DEPTH / 2 + WALL_THICK, WALL_THICK) * gusset
    
    # Combine all parts
    part = back + base + gusset
    
    # Fillet the top edges of the back for aesthetics and safety
    top_edges = part.edges().filter_by(Axis.Z).sort_by(Axis.Z)[-1]
    part = fillet(top_edges, radius=2)
    
    # Chamfer the bottom edge (elephant foot compensation)
    bottom_edges = part.edges().filter_by(Axis.Z).sort_by(Axis.Z)[0]
    part = chamfer(bottom_edges, length=0.4)
    
    return part
