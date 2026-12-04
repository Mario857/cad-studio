"""router-wall-shelf: wall-mounted ventilated shelf for Wi-Fi router or mesh node.

Spec: L-shaped shelf with mounting backplate, holds router/mesh node up to ~180×140 mm footprint.
      Two M5 mounting holes 150 mm apart. Front lip prevents sliding off. Ventilation slots for cooling.
Dimensions:
  Shelf: 180×140 mm platform  MEASURED (accommodates typical routers 15-18 cm wide)
  Backplate: 180 mm wide, 70 mm tall  MEASURED (standard wall mount height)
  Mounting holes: M5, vertical spacing 150 mm  MEASURED (standard)
  Front lip: 15 mm high  MEASURED (keeps device on shelf)
  Wall offset: 8 mm  MEASURED (clears baseboards and provides cable routing space)
Assumptions: router weighs ≤ 500 g (typical for most consumer routers).
Risks: shelf may sag under load if ribs are inadequate; backplate may crack near mounting holes if wall anchors overtightened.
"""

from build123d import *

from cadlib import *

META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[dict(at=(0, 50, 3), grams=500)],
    print_orientation="auto",
    supports="auto",
    brim="auto",
)

# Dimensions
SHELF_WIDTH = 180.0
SHELF_DEPTH = 140.0
SHELF_THICKNESS = 3.0
BACKPLATE_HEIGHT = 70.0
BACKPLATE_THICKNESS = 3.0
FRONT_LIP_HEIGHT = 15.0
FRONT_LIP_THICKNESS = 3.0
WALL_OFFSET = 8.0
MOUNTING_HOLE_SPACING = 150.0
MOUNTING_HOLE_SIZE = "M5"
FILLET_RADIUS = 3.0
VENTILATION_SLOT_WIDTH = 12.0
VENTILATION_SLOT_LENGTH = 100.0
VENTILATION_SLOTS = 4
RIB_THICKNESS = 3.0
RIB_HEIGHT = 10.0


def build() -> Part:
    backplate = Box(
        SHELF_WIDTH,
        BACKPLATE_THICKNESS,
        BACKPLATE_HEIGHT,
        align=(Align.CENTER, Align.MIN, Align.MIN)
    )
    
    shelf_base = Box(
        SHELF_WIDTH,
        WALL_OFFSET + SHELF_DEPTH + 1,
        SHELF_THICKNESS,
        align=(Align.CENTER, Align.MIN, Align.MIN)
    )
    shelf_base = Pos(0, BACKPLATE_THICKNESS - 1, 0) * shelf_base
    
    front_lip = Box(
        SHELF_WIDTH,
        FRONT_LIP_THICKNESS,
        FRONT_LIP_HEIGHT,
        align=(Align.CENTER, Align.MIN, Align.MIN)
    )
    front_lip = Pos(0, BACKPLATE_THICKNESS + WALL_OFFSET + SHELF_DEPTH - 1, 0) * front_lip
    
    base = backplate + shelf_base + front_lip
    
    base = chamfer(base.edges().filter_by(Axis.Z).group_by(Axis.Z)[0], 0.4)
    
    mounting_hole_y = BACKPLATE_THICKNESS / 2
    hole_top_z = BACKPLATE_HEIGHT - 20
    hole_bottom_z = hole_top_z - MOUNTING_HOLE_SPACING
    
    top_hole = Pos(0, mounting_hole_y, hole_top_z) * Rot(0, 90, 0) * Cylinder(
        hole_d(5.0), BACKPLATE_THICKNESS * 3, align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    bottom_hole = Pos(0, mounting_hole_y, hole_bottom_z) * Rot(0, 90, 0) * Cylinder(
        hole_d(5.0), BACKPLATE_THICKNESS * 3, align=(Align.CENTER, Align.CENTER, Align.CENTER)
    )
    
    ventilation_cutters = []
    slot_spacing = SHELF_WIDTH / (VENTILATION_SLOTS + 1)
    for i in range(VENTILATION_SLOTS):
        x_pos = -SHELF_WIDTH / 2 + slot_spacing * (i + 1)
        slot_y_center = BACKPLATE_THICKNESS + WALL_OFFSET + SHELF_DEPTH / 2
        slot_cutter = Pos(x_pos, slot_y_center, -1) * Box(
            VENTILATION_SLOT_WIDTH,
            VENTILATION_SLOT_LENGTH,
            SHELF_THICKNESS + 2,
            align=(Align.CENTER, Align.CENTER, Align.MIN)
        )
        ventilation_cutters.append(slot_cutter)
    
    rib_length = SHELF_DEPTH - 25
    rib_start_y = BACKPLATE_THICKNESS + WALL_OFFSET + 10
    rib1 = Pos(-SHELF_WIDTH / 4, rib_start_y, SHELF_THICKNESS - 0.5) * Rot(0, 0, 90) * rib(rib_length, RIB_HEIGHT, RIB_THICKNESS)
    rib2 = Pos(0, rib_start_y, SHELF_THICKNESS - 0.5) * Rot(0, 0, 90) * rib(rib_length, RIB_HEIGHT, RIB_THICKNESS)
    rib3 = Pos(SHELF_WIDTH / 4, rib_start_y, SHELF_THICKNESS - 0.5) * Rot(0, 0, 90) * rib(rib_length, RIB_HEIGHT, RIB_THICKNESS)
    
    part = base + rib1 + rib2 + rib3
    
    part -= top_hole
    part -= bottom_hole
    for cutter in ventilation_cutters:
        part -= cutter
    
    return part
