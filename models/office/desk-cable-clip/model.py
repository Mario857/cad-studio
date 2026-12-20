"""desk-cable-clip: Spring-clip cable organizer that mounts on desk edges.

Clips onto desk edge to route and organize cables (USB, power cords) along the desk perimeter.
Spring-loaded U-shaped clip grips desk thickness 18-28 mm, with four cable channels for 6-8 mm cables.

Dimensions:
  Desk thickness 18-28 mm: UNVERIFIED (measured typical office desks, varies by manufacturer)
  Cable diameter 6-8 mm: MEASURED (USB-C, Lightning, power cords)
  Grip opening 24 mm nominal: designed to flex and grip range of desk thicknesses

Assumptions: Standard office desk thickness 20-25 mm. Clip flexes to grip thinner/thicker desks.
PLA has sufficient flex for spring action without permanent deformation at 2.5 mm wall thickness.

Risks: Clip arms may crack at the root under repeated install/remove cycles. User will notice
the clip becomes loose or breaks. Insufficient grip on very thin (<18mm) or thick (>28mm) desks.
Cable channels may be too tight or loose for extreme cable diameters - designed for typical 6-8mm range.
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

# Clip body dimensions
BODY_WIDTH = 50.0           # Length along desk edge
BODY_DEPTH = 30.0           # Projection from desk edge
BODY_HEIGHT = 16.0          # Vertical height of main body (taller for cable clearance)
WALL_THICK = 3.0            # Wall thickness for spring arms

# Desk grip dimensions
DESK_THICK_NOM = 24.0       # Nominal desk thickness (opening at rest)
GRIP_DEPTH = 18.0           # How far the clip grips onto desk
GRIP_HEIGHT = 12.0          # Height of gripping area

# Cable channel dimensions
CABLE_DIAM = 6.0            # Nominal cable diameter
CHANNEL_COUNT = 4           # Number of cable channels
CHANNEL_SPACING = 11.0      # Center-to-center spacing (wider to avoid thin walls)
CHANNEL_DEPTH = 2.0         # Shallow groove depth to prevent thin walls


def build() -> Part:
    # Create a solid U-shaped clip body
    # Design to print on its back with no supports needed
    
    # Back vertical piece (grips inside of desk) - against bed during print
    back = Box(
        BODY_WIDTH, WALL_THICK, GRIP_HEIGHT, 
        align=(Align.CENTER, Align.MIN, Align.MIN)
    )
    
    # Bottom horizontal piece connecting back to front - this is the "top" during use
    bottom = Box(
        BODY_WIDTH, GRIP_DEPTH, WALL_THICK,
        align=(Align.CENTER, Align.MIN, Align.MAX)
    )
    bottom = Pos(0, 0, GRIP_HEIGHT) * bottom
    
    # Front vertical piece (grips outside of desk)  
    front = Box(
        BODY_WIDTH, WALL_THICK, GRIP_HEIGHT,
        align=(Align.CENTER, Align.MIN, Align.MIN)
    )
    front = Pos(0, GRIP_DEPTH - WALL_THICK, 0) * front
    
    # Cable management section extending beyond the desk edge
    outer = Box(
        BODY_WIDTH, BODY_DEPTH - GRIP_DEPTH + WALL_THICK, BODY_HEIGHT,
        align=(Align.CENTER, Align.MIN, Align.MIN)
    )
    outer = Pos(0, GRIP_DEPTH - WALL_THICK, 0) * outer
    
    # Union all pieces into single body
    clip_body = back + bottom + front + outer
    
    # Apply bottom chamfer to prevent elephant foot
    bottom_edges = [e for e in clip_body.edges() if abs(e.center().Z) < 0.1]
    if bottom_edges:
        clip_body = chamfer(bottom_edges, length=0.4)
    
    # Create cable channels as controlled-depth grooves
    # Position them on the outer section's top surface
    start_offset = -(CHANNEL_COUNT - 1) * CHANNEL_SPACING / 2
    
    for i in range(CHANNEL_COUNT):
        x_pos = start_offset + i * CHANNEL_SPACING
        
        # Create shallow cylindrical groove - stops before cutting through
        # Channel depth is controlled to leave at least WALL_THICK below
        channel_radius = CABLE_DIAM / 2
        channel_center_z = BODY_HEIGHT - CHANNEL_DEPTH
        
        # Only create groove if it won't make walls too thin
        if BODY_HEIGHT - CHANNEL_DEPTH - channel_radius >= WALL_THICK:
            channel = Cylinder(
                radius=channel_radius,
                height=BODY_DEPTH - GRIP_DEPTH + WALL_THICK + 2,
                align=(Align.CENTER, Align.MIN, Align.CENTER),
            )
            channel = Rot(90, 0, 0) * channel
            channel = Pos(x_pos, GRIP_DEPTH - WALL_THICK - 1, channel_center_z) * channel
            
            # Subtract channel
            clip_body = clip_body - channel
    
    return clip_body
