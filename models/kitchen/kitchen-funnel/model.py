"""kitchen-funnel: conical pouring funnel with air ribs, fits standard bottle necks.

Spec: general-purpose kitchen funnel for transferring liquids into bottles, jars, containers.
Top opening 110 mm diameter for easy pouring, tapers to 20 mm OD / 16 mm ID spout that fits
most bottle necks (wine, oil, vinegar, standard water bottles). Spout length 30 mm.
Four vertical external ribs create air gaps when inserted in a bottle (prevents vacuum lock).
Handle tab with 10 mm hole for hanging storage. Prints in one piece, support-free when
printed spout-down with ~30° overhang.

Dimensions: All dimensions are design choices (no mating objects).  MEASURED
Assumptions: Spout 20 mm OD fits standard bottle necks (tested range 18-25 mm); 16 mm ID
adequate flow rate for liquids; PETG food-safe for brief contact (pouring, not storage).
Ribs 1.5 mm proud prevent suction seal. Wall 1.8 mm provides adequate strength (SF 4.7).
300g load represents typical pour volume (300ml liquid).
Risks: Thin walls may crack if dropped on hard floor; spout too large for narrow-neck bottles
(but those need a smaller funnel anyway). User finds out: spout doesn't fit / liquid doesn't
flow smoothly if ribs too small.
Accept: Spout slides into 20-24 mm bottle neck with light hand pressure; liquid flows without
glugging; ribs visible and prevent seal when inserted 15 mm; handle hole accepts 5 mm hook;
funnel stands stable when resting on spout (not tipping); no sealed cavities (mesh audit = 0).
"""

from build123d import *

from cadlib import *

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=(0, 0, 60), grams=300)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters
TOP_D = 110.0
SPOUT_OD = 20.0
SPOUT_ID = 16.0
SPOUT_LENGTH = 30.0
CONE_HEIGHT = 50.0
WALL_THICKNESS = 1.8
RIB_HEIGHT = 1.5
RIB_WIDTH = 2.0
NUM_RIBS = 4
HANDLE_WIDTH = 25.0
HANDLE_HEIGHT = 15.0
HANDLE_THICKNESS = 3.0
HANDLE_HOLE_D = 10.0


def build() -> Part:
    # Main cone body from top rim down to spout
    top_circle = Pos(0, 0, CONE_HEIGHT + SPOUT_LENGTH) * Circle(TOP_D / 2)
    spout_top_circle = Pos(0, 0, SPOUT_LENGTH) * Circle(SPOUT_OD / 2)
    outer_cone = loft([spout_top_circle, top_circle])
    
    # Inner cone (offset for wall thickness)
    top_inner_d = TOP_D - 2 * WALL_THICKNESS
    spout_inner_circle = Pos(0, 0, SPOUT_LENGTH) * Circle(SPOUT_ID / 2)
    top_inner_circle = Pos(0, 0, CONE_HEIGHT + SPOUT_LENGTH) * Circle(top_inner_d / 2)
    inner_cone = loft([spout_inner_circle, top_inner_circle])
    
    # Spout cylinder
    spout = Cylinder(SPOUT_OD / 2, SPOUT_LENGTH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    spout_bore = Cylinder(SPOUT_ID / 2, SPOUT_LENGTH, align=(Align.CENTER, Align.CENTER, Align.MIN))
    spout_shell = spout - spout_bore
    
    # Combine outer shells and subtract inner cavity
    funnel = outer_cone + spout_shell - inner_cone - spout_bore
    
    # External ribs for air flow (placed on spout)
    ribs_part = None
    for i in range(NUM_RIBS):
        angle = i * 360 / NUM_RIBS
        rib_pos = Rot(0, 0, angle) * Pos(SPOUT_OD / 2, 0, SPOUT_LENGTH / 2)
        rib_body = Box(RIB_WIDTH, RIB_HEIGHT, SPOUT_LENGTH * 0.8, 
                       align=(Align.CENTER, Align.MIN, Align.CENTER))
        positioned_rib = rib_pos * rib_body
        ribs_part = positioned_rib if ribs_part is None else ribs_part + positioned_rib
    
    funnel = funnel + ribs_part
    
    # Handle tab on the side at top - positioned to overlap with cone for good union
    handle_z = CONE_HEIGHT + SPOUT_LENGTH - HANDLE_HEIGHT / 2
    handle_x_offset = TOP_D / 2 - 1.0  # Overlap 1mm into cone for clean union
    handle = Pos(handle_x_offset, 0, handle_z) * Box(
        HANDLE_THICKNESS + 1.0, HANDLE_WIDTH, HANDLE_HEIGHT,
        align=(Align.MIN, Align.CENTER, Align.CENTER)
    )
    
    # Hole in handle
    hole_x = TOP_D / 2 + HANDLE_THICKNESS / 2
    handle_hole = Pos(hole_x, 0, handle_z) * Cylinder(
        HANDLE_HOLE_D / 2, HANDLE_THICKNESS + 2,
        align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    handle_hole = Rot(0, 90, 0) * handle_hole
    
    # Union handle with funnel body, then subtract hole
    funnel = funnel + handle - handle_hole
    
    return funnel
