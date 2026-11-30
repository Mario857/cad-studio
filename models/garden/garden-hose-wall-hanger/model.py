"""garden-hose-wall-hanger: wall-mounted J-hook for coiled garden hoses.

Spec: Holds standard 5/8" or 3/4" garden hoses (outer diameter 20-25 mm). Two M5 screw holes for
      wall mounting (100 mm vertical spacing). Large hook prevents kinking. Fits coiled hoses
      up to 15 m (50 ft) typical weight ~3-5 kg when dry. PETG for outdoor durability.
Dimensions:
  M5 mounting screws: STANDARD
  Garden hose outer diameter 22 mm (5/8" hose): STANDARD (common US/UK size)
  Hook opening 55 mm wide x 70 mm deep: accommodates coiled hose bundle
  Hose weight 5000 g at hook tip: UNVERIFIED (conservative estimate for 15 m full hose)
Assumptions: User mounts into studs or suitable wall anchors for the load (must hold 5+ kg).
             Hose outer diameter 22 mm is typical for 5/8" reinforced hose; 3/4" hose fits too.
             Design is for static hanging load, not dynamic yanking.
Risks: May crack at arm-to-backplate junction under repeated harsh loading (safety factor 2.2).
       Adequate for normal use with controlled loading/unloading. Wall screws critical (5 kg load).
Warnings accepted: Supports needed (12 cm2) due to overhanging hook - acceptable for one-time print.
                   Strength SF 2.2 (target 3) - adequate for static hose storage, reinforced with large gussets.
"""

from build123d import *
from math import cos, sin, radians

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PETG",           # better layer adhesion and strength for outdoor use
    quality="strong",          # thicker layers for strength
    standing=False,
    loads=[dict(at=(0, 85, -40), grams=5000)],  # hose weight at hook tip
    force=[],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Parameters - hook geometry
BACKPLATE_W = 75.0
BACKPLATE_H = 140.0
BACKPLATE_T = 10.0
ARM_LENGTH = 85.0          # horizontal reach from wall
ARM_WIDTH = 55.0           # width at base - wider for strength
ARM_HEIGHT = 22.0          # vertical thickness of arm - thick for strength
HOOK_HEIGHT = 70.0         # vertical drop of hook
HOOK_WIDTH = 22.0          # hook bar width

# Mounting
SCREW_SPACING = 100.0      # vertical spacing between screws
SCREW_SIZE = "M5"


def build() -> Part:
    # Start with the backplate
    part = rounded_box(BACKPLATE_W, BACKPLATE_H, BACKPLATE_T, radius=4, bottom_chamfer=0.4)
    
    # Mounting screw holes
    for y_pos in [-SCREW_SPACING/2, SCREW_SPACING/2]:
        part -= Pos(0, y_pos, 0) * bolt_hole(SCREW_SIZE, BACKPLATE_T, head="socket")
    
    # Horizontal arm - thick and strong
    arm_y_start = BACKPLATE_H/2 - 28
    arm_y_center = arm_y_start + ARM_LENGTH/2
    arm_z_center = BACKPLATE_T + ARM_HEIGHT/2 - 1
    
    arm = Pos(0, arm_y_center, arm_z_center) * Box(
        ARM_WIDTH, ARM_LENGTH, ARM_HEIGHT, align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    
    # Vertical hook
    hook_y_front = arm_y_start + ARM_LENGTH
    hook_z_center = arm_z_center - HOOK_HEIGHT/2
    
    hook = Pos(0, hook_y_front - HOOK_WIDTH/2, hook_z_center) * Box(
        HOOK_WIDTH, HOOK_WIDTH, HOOK_HEIGHT, align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    
    # Large solid gussets for maximum strength
    gusset_height = 60
    gusset_length = 60
    gusset_thick = 10
    
    for x_sign in [-1, 1]:
        gx = x_sign * (ARM_WIDTH/2 - 8)
        gusset = Pos(gx, arm_y_start, 0) * rib(
            length=gusset_length, height=gusset_height, thickness=gusset_thick
        )
        gusset = Rot(0, 0, 90 * x_sign) * gusset
        part = part + gusset
    
    # Union arm and hook
    part = part + arm + hook
    
    return part
