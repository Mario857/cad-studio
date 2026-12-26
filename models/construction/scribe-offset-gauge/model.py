"""scribe-offset-gauge: pointed scribing block that copies an uneven wall or floor onto a workpiece at 5-55 mm.

Function: a flat 24 x 64 x 5 mm plate with a pointed nose and a row of 11 pencil-point holes on its axis.
  Nose mode (fence lip up, "WALL cm" readable): lay the plate on the workpiece (worktop, shelf, skirting,
  last floor board, panel), touch the nose to the wall, put a sharp pencil in the smallest hole whose distance
  is >= the widest gap, and slide along keeping the tool square to the wall: the pencil draws the wall
  profile, shifted by that distance, to cut to. Practical up to ~40 mm gaps (beyond that too little plate
  rests on the workpiece).
  Edge mode (flip over, lip down, "EDGE cm" readable): the lip hooks over a board edge and the same holes
  draw lines parallel to the edge at 5-55 mm (screw lines, reveals, rip lines).
  Reading: the n-th hole from the nose (nose mode) or from the lip (edge mode) is n x 5 mm; the engraved
  digits 2 3 4 5 (top) and 1 2 3 4 (bed face) mark the whole centimetres beside their holes.
  Why print: passes (b) worth the cost and (a) task-specific jig - bought scribing tools (Trend EasyScribe,
  Simple Scribe, FastCap AccuScribe) cost roughly 10-25 EUR (estimate, not looked up) against about 0.15 EUR
  of filament; the usual improvised alternative is hunting for a washer of exactly the right size.
Environment: indoor/jobsite, dust, rubbed along plaster and masonry, left in a toolbox or car -> PETG
  (tougher nose than PLA, no softening at 60 C). No load: hand pressure only, so no force/loads in META.
  quality "strong": more solid plastic behind the nose tip, which is the wearing datum.
Mechanism: none (rigid one-piece gauge, no fits, no moving parts).

Dimensions (no real-world mating dimension is critical; all lengths are design values):
  hole offsets from nose tip 5,10,...,55 mm (OFFSETS)            MEASURED (design datum, check with a ruler)
  fence inner face 60 mm from nose tip -> edge distance = 60 - x  MEASURED (design datum)
  plate 24 wide x 5 thick, lip 4 thick x 7 high                  MEASURED (design, nothing mates)
  nose 80 deg included, tip radius 1.0                           MEASURED (design; flanks clear wall steps
    up to ~50 deg off the wall line, steeper steps are bridged as with any scribing tool)
  pencil-point hole d 3.0 through 5 mm plate                     loose guide, not a fit: takes a point with
    a worn flat up to ~1 mm; assumes a ~22 deg sharpener cone   UNVERIFIED (non-critical: it only sets
    the +-0.6 mm side play stated under Risks; a blunter pencil just needs sharpening)
Assumptions: user scribes with a sharpened wooden pencil (a 0.5/0.7 mechanical pencil works with more play;
  flat carpenter pencils do not fit); 5 mm steps are enough because any offset >= the widest gap gives the
  same fit; boards used in edge mode are >= 8 mm thick or overhang the bench (lip hangs 7 mm below the face).
Risks: (1) pencil point has up to +-0.6 mm side play in the hole -> line offset is nominal +-0.7 mm; harmless
  for scribing (the line stays parallel if the pencil is kept pulled toward the nose), noticed as a ruler
  mismatch. (2) Tool yawed instead of square to the wall -> offset shrinks by cos(angle) and the pencil is
  displaced along the wall by offset x sin(angle) (9.5 mm at the 55 hole, 10 deg), so wall features land
  shifted: use the smallest hole that covers the gap. (3) Nose wears flat on rough masonry after long use ->
  offsets shrink a few tenths; noticed by the ruler check; reprint. (4) Digits engraved in the bed face may
  print soft from elephant foot; holes are still identifiable by counting (5 mm pitch).
Accepted WARNs: spec (counts 1) - the tagged item is the assumed pencil cone, not a fit; no coupon is
  useful because this ~7 g part is itself the cheapest test. support (~1 cm2 "needs support", supports off) -
  that area is the 0.6 mm deep "EDGE cm" marks engraved in the bed face: ceilings are narrow bridges three
  layers above the bed and print unsupported; supports there could not be removed from the strokes.
Accept: (a) lies flat on a table without rocking, nose mode; (b) pencil point passes every hole and marks the
  surface; (c) ruler: line from the "3" hole (top face) is 30 +-0.7 mm from a straight board the nose rides
  on; (d) flipped, lip hooked on a board edge: line from the "2" hole is 20 +-0.7 mm from the edge;
  (e) digits on both faces are readable and the bed-face ones are not mirror-reversed.
"""

import math

from build123d import *

from cadlib import *

# Coordinates: plate lies on the workpiece (z=0), nose tip at the origin pointing -X, axis = +X.
META = dict(
    material="PETG",
    quality="strong",          # solid nose tip (wearing datum)
    standing=False,            # hand tool, lies flat
    loads=[],
    force=[],                  # hand pressure only
    print_orientation=(0, 0, 0),  # flat as modelled: bottom face on the bed, lip up (auto stands it on edge)
    supports="off",
    unsupported="0.6 mm deep digits on the bed face; supports would fuse in",
    brim="auto",
)

# Parameters
PLATE_W = 24.0                 # plate width (finger grip, room for numbers)
PLATE_T = 5.0                  # plate thickness (guides the pencil point)
NOSE_HALF_ANGLE = 40.0         # deg; 80 deg included nose
NOSE_R = 1.0                   # nose tip radius
SHOULDER_R = 3.0               # rounding where the nose meets the straight sides
OFFSETS = (5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55)   # hole centres from the nose tip
HOLE_D = 3.0                   # pencil-point guide hole
HOLE_CHAMFER = 0.4             # lead-in on both faces
FENCE_X = 60.0                 # inner face of the lip, from the nose tip
FENCE_T = 4.0                  # lip thickness
FENCE_H = 7.0                  # lip height above the plate
TAIL_R = 2.0                   # tail corner rounding
DIGIT_SIZE = 8.0              # single cm digits, big strokes: survive the first layer on the bed face
WORD_SIZE = 7.0
TEXT_DEPTH = 0.6
DIGIT_Y = 5.6                  # digit baseline offset from the hole row (glyph spans -2.0..+3.8 about it)
WORD_Y = 7.0                   # legend baseline offset on the opposite side
TOP_CM = (2, 3, 4, 5)          # nose-mode digits (cm from the nose tip); 1 would fall on the nose taper
BED_CM = (1, 2, 3, 4)          # edge-mode digits (cm from the lip face); 5 would fall on the nose taper
WORD_X = 37.0                  # centre of the WALL cm / EDGE cm legends


def _hole(x: float) -> Part:
    r = hole_d(HOLE_D) / 2
    c = HOLE_CHAMFER
    cut = Pos(x, 0, -0.1) * Cylinder(r, PLATE_T + 0.2, align=ON_BED)
    cut += Pos(x, 0, 0) * Cone(r + c, r, c, align=ON_BED)                 # bed-face lead-in
    cut += Pos(x, 0, PLATE_T - c) * Cone(r, r + c, c, align=ON_BED)       # top-face lead-in
    return cut


def _top_text(text: str, x: float, y: float, size: float) -> Part:
    return Pos(x, y, PLATE_T - TEXT_DEPTH) * label(text, size=size, depth=TEXT_DEPTH + 0.05)


def _bottom_text(text: str, x: float, y: float, size: float) -> Part:
    # mirrored so it reads correctly when the tool is flipped about its long axis
    return Pos(x, y, -0.05) * mirror(label(text, size=size, depth=TEXT_DEPTH + 0.05), about=Plane.XZ)


def build() -> Part:
    half = PLATE_W / 2
    ha = math.radians(NOSE_HALF_ANGLE)
    apex = -NOSE_R * (1 / math.sin(ha) - 1)       # virtual apex so the rounded tip lands on x = 0
    x_sh = apex + half / math.tan(ha)             # where the nose flanks meet the straight sides
    length = FENCE_X + FENCE_T

    # One solid: extrude the outline to full height, round the corners, then cut away everything above
    # the plate in front of the lip (a separate lip + union left two bodies).
    total_h = PLATE_T + FENCE_H
    outline = Polygon((apex, 0), (x_sh, -half), (length, -half), (length, half), (x_sh, half), align=None)  # CCW: extrudes +Z
    part = extrude(Plane.XY * outline, total_h)
    vert = part.edges().filter_by(Axis.Z)
    part = fillet(vert.filter_by(lambda e: e.center().X < apex + 0.1), NOSE_R)
    vert = part.edges().filter_by(Axis.Z)
    part = fillet(vert.filter_by(lambda e: abs(e.center().X - x_sh) < 0.5), SHOULDER_R)
    vert = part.edges().filter_by(Axis.Z)
    part = fillet(vert.filter_by(lambda e: e.center().X > length - 0.1), TAIL_R)
    part = chamfer(part.edges().group_by(Axis.Z)[0], 0.4)
    part -= Pos(FENCE_X - 50, 0, PLATE_T) * Box(100, PLATE_W + 2, FENCE_H + 1, align=ON_BED)
    part = chamfer(part.edges().group_by(Axis.Z)[-1], 0.8)

    for x in OFFSETS:
        part -= _hole(x)

    for cm in TOP_CM:                                       # nose mode: distance from the nose tip
        part -= _top_text(str(cm), cm * 10, DIGIT_Y, DIGIT_SIZE)
    for cm in BED_CM:                                       # edge mode: distance from the lip face
        part -= _bottom_text(str(cm), FENCE_X - cm * 10, -DIGIT_Y, DIGIT_SIZE)
    part -= _top_text("WALL cm", WORD_X, -WORD_Y, WORD_SIZE)
    part -= _bottom_text("EDGE cm", WORD_X, WORD_Y, WORD_SIZE)
    return part
