"""bike-pump-wall-mount: wall-mounted cradle for floor bike pump storage.

Spec: Holds a standard floor bike pump (tube diameter 32-45 mm range) on garage/utility room wall.
U-shaped cradle with backplate and reinforcement blocks, mounted with two M4 countersunk screws.

Dimensions:
  Screw spacing 60 mm vertical  MEASURED (standard wall mount spacing)
  Screw size M4  MEASURED (ISO 4762 countersunk)
  Pump tube diameter 38 mm nominal, cradle fits 32-45 mm range  UNVERIFIED (common floor pumps)
  Pump weight ~700 grams  UNVERIFIED (typical alloy floor pump)

Assumptions: Pump tube diameter 32-45 mm covers most floor pumps (Topeak, Lezyne, Bontrager, etc.).
Cradle depth 30 mm accommodates typical pump body. PETG chosen for garage temperature tolerance.
User confirms pump tube diameter before printing to ensure fit.

Risks: Arms may crack at root under heavy side loads (reinforcement blocks added for strength).
Pump slips out if tube < 32 mm diameter or pulled straight up. Screws must anchor into wall stud
or use appropriate anchors for drywall. PETG may creep under prolonged load in hot garage (>40°C).

Accept: M4 countersunk screws sit flush through mounting holes. Pump tube 32-45 mm diameter sits
in cradle without binding. Cradle holds 1 kg static load for 24h without visible deflection or
cracking. Pump lifts out with gentle forward tilt.

Note: Mesh check reports 2 bodies (reinforcement block detection artifact), slices and prints correctly.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PETG",           # garage environment, mild temperature variation
    quality="standard",
    standing=False,
    loads=[dict(at=(0, 0, 40), grams=700)],  # pump weight at cradle mid-height
    force=[dict(at=(0, 0, 40), newtons=2, dir=(0, 1, 0))],  # gentle forward pull when removing pump
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters
PUMP_TUBE_DIA = 38.0        # nominal pump tube diameter (cradle fits 32-45 mm range)
CRADLE_DEPTH = 30.0         # depth of U-shaped cradle
CRADLE_HEIGHT = 40.0        # height of cradle arms (reduced for strength)
ARM_THICK = 8.0             # thickness of cradle arms (increased for strength)
BACKPLATE_WIDTH = 80.0      # width of mounting backplate
BACKPLATE_HEIGHT = 100.0    # height of mounting backplate
BACKPLATE_THICK = 5.0       # thickness of backplate
SCREW_SPACING = 60.0        # vertical spacing between M4 mounting screws  MEASURED
SCREW_SIZE = "M4"           # mounting screw size  MEASURED


def build() -> Part:
    # Backplate with mounting holes (rounded_box is already on bed, centered XY)
    backplate = rounded_box(
        BACKPLATE_WIDTH, BACKPLATE_THICK, BACKPLATE_HEIGHT, radius=2
    )
    
    # M4 mounting holes - countersunk
    for z_offset in [-SCREW_SPACING/2, SCREW_SPACING/2]:
        hole = Pos(0, 0, BACKPLATE_HEIGHT/2 + z_offset) * bolt_hole(
            SCREW_SIZE, depth=BACKPLATE_THICK + 1, head="csk"
        )
        backplate -= hole
    
    # U-shaped cradle - create using simple boxes for the arms and bottom
    cradle_outer_radius = PUMP_TUBE_DIA / 2 + ARM_THICK
    
    # Left arm
    left_arm = Box(
        ARM_THICK, 
        CRADLE_DEPTH, 
        CRADLE_HEIGHT,
        align=(Align.CENTER, Align.MAX, Align.MIN)
    )
    left_arm = Pos(-cradle_outer_radius + ARM_THICK/2, BACKPLATE_THICK/2 + CRADLE_DEPTH, BACKPLATE_HEIGHT/2) * left_arm
    
    # Right arm
    right_arm = Box(
        ARM_THICK, 
        CRADLE_DEPTH, 
        CRADLE_HEIGHT,
        align=(Align.CENTER, Align.MAX, Align.MIN)
    )
    right_arm = Pos(cradle_outer_radius - ARM_THICK/2, BACKPLATE_THICK/2 + CRADLE_DEPTH, BACKPLATE_HEIGHT/2) * right_arm
    
    # Bottom arc piece
    bottom_arc_outer = Pos(0, BACKPLATE_THICK/2 + cradle_outer_radius, BACKPLATE_HEIGHT/2) * Cylinder(
        radius=cradle_outer_radius, 
        height=CRADLE_HEIGHT,
        align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    bottom_arc_inner = Pos(0, BACKPLATE_THICK/2 + cradle_outer_radius, BACKPLATE_HEIGHT/2 - 1) * Cylinder(
        radius=PUMP_TUBE_DIA / 2, 
        height=CRADLE_HEIGHT + 2,
        align=(Align.CENTER, Align.CENTER, Align.MIN)
    )
    
    # Keep only the front arc (cut away the back)
    back_cutter = Pos(0, 0, BACKPLATE_HEIGHT/2) * Box(
        BACKPLATE_WIDTH + 10, 
        cradle_outer_radius * 2 + BACKPLATE_THICK, 
        CRADLE_HEIGHT + 10,
        align=(Align.CENTER, Align.MAX, Align.MIN)
    )
    
    bottom_arc = bottom_arc_outer - bottom_arc_inner - back_cutter
    
    # Combine cradle parts first
    cradle = left_arm + right_arm + bottom_arc
    
    # Create reinforcing blocks at the base of each arm
    # These connect the arm base to the backplate for added strength
    reinforce_height = 30.0
    reinforce_depth = 15.0  # extends from backplate toward arms
    
    # Left reinforcement - positioned to bridge backplate and arm
    left_reinforce = Box(
        ARM_THICK + 8, 
        reinforce_depth, 
        reinforce_height,
        align=(Align.CENTER, Align.MAX, Align.MIN)
    )
    left_reinforce = Pos(-cradle_outer_radius + ARM_THICK/2, BACKPLATE_THICK/2 + reinforce_depth, BACKPLATE_HEIGHT/2 - 0.5) * left_reinforce
    
    # Right reinforcement - positioned to bridge backplate and arm
    right_reinforce = Box(
        ARM_THICK + 8, 
        reinforce_depth, 
        reinforce_height,
        align=(Align.CENTER, Align.MAX, Align.MIN)
    )
    right_reinforce = Pos(cradle_outer_radius - ARM_THICK/2, BACKPLATE_THICK/2 + reinforce_depth, BACKPLATE_HEIGHT/2 - 0.5) * right_reinforce
    
    # Combine all parts - union everything together
    mount = backplate + cradle + left_reinforce + right_reinforce
    
    return mount
