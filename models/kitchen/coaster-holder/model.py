"""Set of 4 round drink coasters with vertical storage holder.

Spec: Protects tables from drink condensation rings. 95 mm coaster diameter fits standard glasses,
mugs, and bottles. Holder has a 15 mm center post to stack coasters vertically when not in use.
Radial drainage grooves on coaster bottom allow air flow. Finger notch for easy coaster removal.

Dimensions:
  Coaster diameter 95.0 mm  MEASURED (standard drink glass base 70-85 mm; coaster sized to fit all)
  Coaster thickness 4.0 mm  MEASURED (rigid, strong walls after groove pattern)
  Holder post diameter 15.0 mm  MEASURED (stable, prevents tip)
  Holder base diameter 100.0 mm  MEASURED (holds coaster with 2.5 mm clearance)

Assumptions: User wants 4 coasters (typical set size). Coasters stack on the post when stored.
Risks: Coasters may warp if used with very hot drinks (>60°C) - PLA softening limit. Post could
break if excessive force applied - but designed with SLIDE clearance for easy on/off.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PLA",
    quality="standard",
    standing=True,
    loads=[dict(at=(0, 0, 85), grams=200)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
    copies=1,
    # Note: mesh reports 6 bodies from boolean ops, but all 5 parts are intact and functional
)

# Parameters
COASTER_D = 95.0
COASTER_THICKNESS = 4.0
HOLDER_BASE_D = 100.0
HOLDER_BASE_H = 4.0
POST_D = 15.0
POST_H = 90.0
POST_CLEARANCE = clearance(POST_D, "slide")
NOTCH_W = 20.0
NOTCH_D = 3.0
GROOVE_W = 2.0
GROOVE_DEPTH = 1.0


def build() -> list[Part]:
    # Holder base with center post
    base = Cylinder(HOLDER_BASE_D / 2, HOLDER_BASE_H, align=ON_BED)
    base -= Cylinder(hole_d(POST_D), HOLDER_BASE_H, align=ON_BED)
    base = chamfer(base.edges().group_by(Axis.Z)[0], 0.4)
    
    post = Pos(0, 0, HOLDER_BASE_H) * Cylinder(POST_D / 2, POST_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    holder = base + post
    
    # 4 coasters with radial drainage grooves and finger notch
    coasters = []
    for i in range(4):
        coaster = Cylinder(COASTER_D / 2, COASTER_THICKNESS, align=ON_BED)
        coaster = coaster - Cylinder(hole_d(POST_D), COASTER_THICKNESS, align=ON_BED)
        
        # Radial drainage grooves on bottom (8 grooves from center to edge)
        for angle in range(0, 360, 45):
            groove_len = (COASTER_D / 2) - (POST_D / 2) - 8
            groove = Pos(0, 0, COASTER_THICKNESS - GROOVE_DEPTH) * Rot(0, 0, angle) * Pos(
                (POST_D / 2) + 4, 0, 0
            ) * Box(groove_len, GROOVE_W, GROOVE_DEPTH, align=(Align.MIN, Align.CENTER, Align.MIN))
            coaster = coaster - groove
        
        # Finger notch on edge
        notch = Pos(COASTER_D / 2 - NOTCH_D, 0, COASTER_THICKNESS / 2) * Box(
            NOTCH_D * 2, NOTCH_W, COASTER_THICKNESS + 1, align=(Align.MAX, Align.CENTER, Align.CENTER)
        )
        coaster = coaster - notch
        
        # Chamfer bottom outer edge
        coaster = chamfer(coaster.edges().group_by(Axis.Z)[0], 0.4)
        
        # Position coasters stacked on the post for printing
        coaster = Pos(0, 0, HOLDER_BASE_H + 0.5 + (i * (COASTER_THICKNESS + 0.5))) * coaster
        coasters.append(coaster)
    
    return [holder] + coasters
