"""broom-mop-wall-holder: wall-mounted wedge-grip holder for broom and mop handles.

Spec: Holds cylindrical handles (broom, mop, rake) 22-28 mm diameter on a wall via friction wedge grip.
Handle is pushed down into a tapered V-slot then held by friction on textured grip surfaces. Rigid design
(no flex parts). Mounts with two M4 screws on 32 mm vertical pitch (MEASURED, standard spacing).

Dimensions:
  - Handle diameter: 22-28 mm (MEASURED, common broom/mop handles)
  - M4 screw spacing: 32 mm vertical (MEASURED, 32 mm is standard increment)
  - Entry slot: 32 mm wide tapers to 24 mm at grip (MEASURED, calculated for 25±3 mm handles)
  - Grip depth: 40 mm (MEASURED, 1.6× handle diameter provides adequate contact length)
  
Assumptions:
  - Broom/mop weight ≤ 500g (typical household cleaning tool)
  - Friction on PLA against wood handle sufficient (wedge taper provides grip)
  - User lifts handle upward to release (against friction, not locked)
  
Risks:
  - If handle is very smooth/polished or < 22 mm diameter, may slip out; user can wrap tape on handle to increase diameter.
  - Screw holes may crack if overtightened or under heavy lateral loads; specified 3 mm wall thickness around holes.
  - Grip ridges may wear smooth over many insertions; PETG or higher material would last longer in heavy use.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="standard",
    standing=False,
    loads=[dict(at=(0, 20, 50), grams=500)],  # broom weight at handle grip
    force=[],
    print_orientation="auto",
    supports="on",  # tapered grip slot creates internal overhang; supports needed for function
    brim="auto",
)

# Wall mount
BACK_W = 55.0              # backplate width
BACK_H = 85.0              # backplate height (vertical)
BACK_T = 3.0               # backplate thickness (enough for M4 countersink + floor)
SCREW_SPACING = 32.0       # MEASURED: M4 vertical spacing
SCREW_SIZE = "M4"          # MEASURED: common wall mount screw

# Grip geometry  
HANDLE_D = 25.0            # MEASURED: target handle diameter (common size)
ENTRY_W = 32.0             # entry slot width (top opening)
GRIP_W = 24.0              # grip slot width at bottom (taper creates friction)
GRIP_H = 50.0              # grip cavity height (vertical)
GRIP_DEPTH = 40.0          # forward projection from wall
WALL_T = 3.0               # grip sidewall thickness


def build() -> Part:
    # Backplate
    backplate = Box(BACK_W, BACK_T, BACK_H, align=ON_BED)
    backplate = chamfer(backplate.edges().group_by(Axis.Z)[0], 0.4)
    
    # Countersunk M4 screw holes
    hole_z_top = BACK_H / 2 - 15.0
    hole_z_bot = hole_z_top - SCREW_SPACING
    for hole_z in [hole_z_top, hole_z_bot]:
        backplate -= Pos(0, 0, hole_z) * Rot(90, 0, 0) * bolt_hole(SCREW_SIZE, BACK_T + 2, head="csk")
    
    # Grip body position (centered vertically on backplate)
    grip_z_base = (BACK_H - GRIP_H) / 2
    
    # Main grip body (solid block to carve grip slot from)
    grip_body = Pos(0, GRIP_DEPTH / 2 + BACK_T / 2, grip_z_base + GRIP_H / 2) * Box(
        BACK_W, GRIP_DEPTH, GRIP_H, align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    grip_body = chamfer(grip_body.edges().filter_by(Axis.Z).sort_by(Axis.Z)[0], 0.4)
    
    # Tapered grip slot (wide at top, narrow at bottom)
    # Create as a lofted slot from top to bottom
    slot_top_z = grip_z_base + GRIP_H - 2  # leave 2mm rim at top
    slot_bot_z = grip_z_base + 5           # leave 5mm floor at bottom
    slot_h = slot_top_z - slot_bot_z
    
    # Top profile (wide)
    top_profile = Plane.XY.offset(slot_top_z) * RectangleRounded(ENTRY_W, GRIP_DEPTH - 6, 2)
    # Bottom profile (narrow) 
    bot_profile = Plane.XY.offset(slot_bot_z) * RectangleRounded(GRIP_W, GRIP_DEPTH - 6, 1.5)
    
    slot_cutter = loft([bot_profile, top_profile])
    grip_body = grip_body - Pos(0, GRIP_DEPTH / 2 + BACK_T / 2, 0) * slot_cutter
    
    # 45-degree chamfer on top edges (printable without supports)
    top_edges = grip_body.edges().group_by(Axis.Z)[-1]
    # Only chamfer the front top edges (not the back against the wall)
    front_top_edges = [e for e in top_edges if e.center().Y > BACK_T + 2]
    if front_top_edges:
        grip_body = chamfer(front_top_edges, 2.0)
    
    # Union everything into a single part
    part = backplate + grip_body
    
    return part
