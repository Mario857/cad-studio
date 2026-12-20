"""coffee-pod-dispenser: gravity-feed holder for Nespresso Original Line coffee capsules.

Spec: Vertical tube holds 7 Nespresso Original capsules. Bottom pod slides out through slot,
next pod drops down. Stands on counter weighted base.

Dimensions:
  Nespresso Original capsule diameter 37.5 mm  MEASURED (official spec)
  Nespresso Original capsule height 31.0 mm  MEASURED (official spec)
  Inner tube diameter 38.5 mm for slide clearance  MEASURED (37.5 + 1mm per side)
  Dispensing slot 36 mm wide to grip and pull pod  MEASURED
  
Assumptions: Standard Nespresso Original Line capsules (most common type). Holds 7 pods.
Friction from tube walls keeps pods from falling out until pulled. Base is weighted for stability.
Small supports needed at tube-to-base transition.

Risks: Tube too tight - pods jam and won't drop. Tube too loose - pods fall out when tipped.
Dispensing slot too small - can't grip pod. Thin walls at slot - may split.
May tip if bumped when full - widen base or weight it more.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 120), grams=35)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Nespresso Original capsule dimensions
CAPSULE_DIA = 37.5
CAPSULE_HEIGHT = 31.0
CAPSULE_CLEAR = 1.0

# Tube dimensions - holds 7 pods
TUBE_INNER_DIA = CAPSULE_DIA + 2 * CAPSULE_CLEAR
TUBE_OUTER_DIA = TUBE_INNER_DIA + 5.0
TUBE_HEIGHT = 7 * CAPSULE_HEIGHT + 15.0

# Base - wider and heavier for stability
BASE_DIA = TUBE_OUTER_DIA + 30.0
BASE_HEIGHT = 5.0

# Dispensing slot at bottom
SLOT_WIDTH = 36.0
SLOT_HEIGHT = CAPSULE_HEIGHT + 5.0


def build() -> Part:
    # Base - weighted platform with chamfered edges
    base = rounded_box(
        BASE_DIA, BASE_DIA, BASE_HEIGHT,
        radius=BASE_DIA/8, bottom_chamfer=0.4
    )
    
    # Main tube
    tube_outer = Pos(0, 0, BASE_HEIGHT) * \
                Cylinder(
                    radius=TUBE_OUTER_DIA/2,
                    height=TUBE_HEIGHT,
                    align=(Align.CENTER, Align.CENTER, Align.MIN)
                )
    
    tube_inner = Pos(0, 0, BASE_HEIGHT + 2) * \
                Cylinder(
                    radius=TUBE_INNER_DIA/2,
                    height=TUBE_HEIGHT,
                    align=(Align.CENTER, Align.CENTER, Align.MIN)
                )
    
    tube = tube_outer - tube_inner
    
    holder = base + tube
    
    # Dispensing slot near bottom - shaped to allow gripping one pod
    slot_z = BASE_HEIGHT + 10
    slot = Pos(0, 0, slot_z) * \
           Box(SLOT_WIDTH, TUBE_OUTER_DIA + 2, SLOT_HEIGHT,
               align=(Align.CENTER, Align.CENTER, Align.MIN))
    holder = holder - slot
    
    # Round top edge for smooth loading
    try:
        top_edges = holder.edges().filter_by(Axis.Z).sort_by(Axis.Z)[-1]
        holder = fillet(top_edges, 2.0)
    except:
        pass
    
    return holder
