"""cup-hinge-jig: flip-over marking jig for 35 mm concealed (cup) cabinet hinges, tab distance K 3/4/5/6 mm.

Function: hooks over the hinge edge of a cabinet door and gives awl marks for the 35 mm cup centre and the
  two fixing-screw pilot points, so every hinge on every door lands the same without measuring.
  T-shaped fence: the lip pointing DOWN is the stop against the door edge. The two lips have stop faces
  2 mm apart, and the two hole patterns sit 1 mm apart, so: thin lip down -> K5 (left) / K6 (right);
  flip the jig over (thick lip down) -> K4 / K3. The K label you can read face-up is the one you get.
  Each pattern has both common screw patterns: "45" row = 45/9.5 (Blum, most common), "48" = 48/6
  (Hettich/Salice/Haefele/generic). Engraved O35 ring shows where the cup will be (open at the far edge).
  A groove at x = 0 separates the two patterns; each pattern has its own centre-line V-notch.
  Use: door inside face up; pick K from the hinge data sheet; chosen K label readable; lower lip tight
  against the hinge edge; that pattern's V-notch on a pencil line at hinge height; prick the O3 centre hole
  and the two holes of your row with an awl (its cone self-centres; a loose 2 mm bit has +-0.25 mm play);
  drill O35 Forstner 12-13 mm deep at the centre mark.
  Why print: passes (c) + (b) - a jig printed once positions every hinge of a kitchen; bought equivalent is a
  hinge marking/drilling jig, e.g. Kreg KHI-HINGE $32.99 (looked up 2026-12), plastic templates ~8-15 EUR (estimate).
Environment: indoor workshop, dry, no heat, no food contact -> PETG (tougher than PLA when dropped; docs/materials.md).
Loads: none (hand-held marking template, awl pressure only) -> no force/loads declared.
Mechanism: none (rigid template; no fits, no moving parts, no mating clearance).

Dimensions:
  cup diameter 35.0 (engraved ring only)                         MEASURED (hinge standard; Titus/Blum/Hettich)
  screw pattern 45.0 spacing / 9.5 behind cup centre             MEASURED (standard pattern, Haefele + Titus docs)
  screw pattern 48.0 spacing / 6.0 behind cup centre             MEASURED (standard pattern, Haefele + Titus docs)
  "behind" = further from the door edge than the cup centre      MEASURED (maker drawings; re-check: Accept 1)
  tab distance K (door edge -> cup rim) 3 / 4 / 5 / 6            MEASURED (maker range 3-6; Kreg jig offers 3,4,5,6)
  cup centre from door edge = K + 17.5 -> 20.5 / 21.5 / 22.5 / 23.5   MEASURED (derived)
  lip height 6.0 (door thickness >= 16, any edge radius <= 3)    MEASURED (no fit: lip only has to catch the edge)
  plate 124 x 38.5 x 3.2, fence 4 / 6 thick, pattern pitch 66    free design values (no mate)
  0.8 x 0.8 relief groove at the root of both stop faces         free design value (clears arris burr / print bead)
  centre hole 3.0, mark holes 2.5 (awl point)                    free design values (no mate)
Guessed dimensions: none (every mating dimension above is a published hinge standard).
Assumptions: hinge height along the door is the user's pencil line (not built in); 52/5.5 and 42/11 patterns
  are left out (mark those through the hinge itself after drilling the cup); printed on the fence (rx=90) so
  the fence-to-hole distance runs along print Z (layer-accurate, both faces equal finish, no supports).
Support WARN (supports=off, ~1.4 cm2): only the ceilings of the 0.4-0.6 mm deep engravings and of the
  O2.5-3 holes in the upright plate; they bridge <= 3 mm and print clean without supports (cosmetic only).
Walls note: the ~1.0 mm "thinnest wall" is the 0.6 mm high ridges between engraved glyphs and the 1.3 mm web
  between a 45 and a 48 hole; nothing structural is below 2.0 mm (plate under two-sided engraving).
Risks: (1) wrong face up -> K off by 2 mm: found when the label reads mirrored / door reveal is off; always
  drill one scrap first. (2) holes wallow out if drilled through with a power drill -> marks drift: awl only.
  (3) thin upright plate warps or lip not square -> jig rocks on the door, marks shift < 1 mm: check on a flat
  board. (4) hinge brand uses another pattern -> screw marks miss: lay the hinge on the jig before marking.
  (5) K label ignored and hinge sheet not read -> overlay wrong by 1-2 mm (hinge side adjustment is +-2 mm).
  (6) edge-banding overhang or glue squeeze-out thicker than the 0.8 relief holds the door off the stop: trim first.
  (7) 45 and 48 holes are 3.8 mm apart (1.3 mm web): pricking the wrong row moves a screw 1.5 / 3.5 mm - read the row label.
Review (independent, 1 round): fixed - patterns moved apart + divider groove, stop-face relief grooves, brim on,
  awl-only wording, Accept tolerances widened to what an awl mark can hold; recorded as risks - (6), (7).
Accept:
  1. Hinge laid on the jig, cup centred on the engraved ring: its two screw holes sit over the "45" or "48" holes.
  2. "K5" readable, lower lip tight on a board edge: pricked centre mark is 22.5 +-0.5 mm from the edge
     (K6 23.5; flipped K4 21.5, K3 20.5).
  3. Pricked screw marks are 45.0 +-0.5 (or 48.0 +-0.5) mm apart and parallel to the edge within 0.5 mm.
  4. Jig lies flat on a flat board without rocking, both ways up; an awl point passes every hole.
  5. Scrap test: O35 hole drilled at the mark leaves K +-0.5 mm of wood to the edge and the hinge screws
     start in the marks.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation (thin lip down = "face A up"), Z up, mm.
# y = 0 is the door edge for face A (stop face of the thin lip); the door face is z = 0.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(90, 0, 0),  # fence outer face on the bed, plate upright: edge->hole distance along print Z
    supports="off",
    unsupported="0.6 mm deep engravings and 3 mm holes, bridges up to 3.2 mm",
    brim="on",                     # 124 x 15 mm PETG footprint: keep the ends down so the stop face stays straight
)

# Parameters (hinge standards)
CUP_D = 35.0                      # cup diameter (ring only)
PATTERNS = ((45.0, 9.5, "45"), (48.0, 6.0, "48"))  # (hole spacing, offset behind cup centre, label)
K_FACE_A = (5.0, 6.0)             # tab distance of left / right pattern, thin lip down
K_STEP = 2.0                      # stop face of thick lip sits this much closer -> face B = K_FACE_A - K_STEP

# Parameters (free)
LENGTH = 124.0
PITCH = 66.0                      # distance between the two patterns
PLATE_T = 3.2
LIP_T = 4.0                       # thin lip thickness (thick lip = LIP_T + K_STEP)
LIP_H = 6.0                       # lip projection beyond each plate face
EDGE_MARGIN = 5.5                 # material beyond the furthest hole centre
CENTRE_D = 3.0
MARK_D = 2.5
CORNER_R = 3.0
RING_W = 0.6
RING_DEPTH = 0.4
TEXT_DEPTH = 0.6
K_TEXT = 8.0
ROW_TEXT = 7.0                    # digits ~5.2 mm tall
NOTCH_W = 3.0
NOTCH_DEPTH = 2.5
RELIEF = 0.8                      # corner relief at the root of each stop face
DIVIDER_W = 0.8

PLATE_Y = CUP_D / 2 + max(K_FACE_A) + max(p[1] for p in PATTERNS) + EDGE_MARGIN  # far edge from y = 0


def _engrave(text, x, y, size, top):
    """Text cutter on the top face (readable from +Z) or the bottom face (readable from -Z after flipping)."""
    t = label(text, size=size, depth=TEXT_DEPTH)
    if top:
        return Pos(x, y, PLATE_T - TEXT_DEPTH) * t
    return Pos(x, y, 0) * mirror(t, about=Plane.YZ)


def build() -> Part:
    # Fence (T bar): outer face y = -LIP_T goes on the bed -> 0.4 chamfer there.
    fence = Pos(0, -LIP_T / 2, PLATE_T / 2) * Box(LENGTH, LIP_T, PLATE_T + 2 * LIP_H)
    fence = chamfer(fence.edges().group_by(Axis.Y)[0], 0.4)

    plate = Pos(0, PLATE_Y / 2, PLATE_T / 2) * Box(LENGTH, PLATE_Y, PLATE_T)
    plate = fillet(plate.edges().filter_by(Axis.Z).group_by(Axis.Y)[-1], CORNER_R)

    # Thick lip: extra K_STEP of stop on the +Z side only.
    step = Pos(0, K_STEP / 2, PLATE_T + LIP_H / 2) * Box(LENGTH, K_STEP, LIP_H)

    body = fence + plate + step

    cuts = []
    ring = Circle(CUP_D / 2 + RING_W / 2) - Circle(CUP_D / 2 - RING_W / 2)
    notch = Polygon((-NOTCH_W / 2, 0.5), (NOTCH_W / 2, 0.5), (0, -NOTCH_DEPTH), align=None)
    for i, k in enumerate(K_FACE_A):
        xc = (i - 0.5) * PITCH
        yc = CUP_D / 2 + k

        cuts.append(Pos(xc, yc, PLATE_T / 2) * Cylinder(CENTRE_D / 2, PLATE_T * 3))
        for spacing, behind, tag in PATTERNS:
            for sx in (-1, 1):
                cuts.append(Pos(xc + sx * spacing / 2, yc + behind, PLATE_T / 2) * Cylinder(MARK_D / 2, PLATE_T * 3))

        # Cup outline on both faces
        cuts.append(Pos(xc, yc, PLATE_T - RING_DEPTH) * extrude(ring, RING_DEPTH))
        cuts.append(Pos(xc, yc, 0) * extrude(ring, RING_DEPTH))

        # Labels: K inside the ring, "45" between its holes, "48" under each of its holes
        for top in (True, False):
            k_here = k if top else k - K_STEP
            cuts.append(_engrave(f"K{k_here:g}", xc, yc - 9.5, K_TEXT, top))
            cuts.append(_engrave("45", xc, yc + PATTERNS[0][1] - 0.7, ROW_TEXT, top))
            for sx in (-1, 1):
                cuts.append(_engrave("48", xc + sx * PATTERNS[1][0] / 2, yc - 0.5, ROW_TEXT, top))

        # Centre-line V-notch in the far edge
        cuts.append(Pos(xc, PLATE_Y, PLATE_T / 2) * extrude(notch, PLATE_T, both=True))

    # Corner relief so a sharp arris / print bead cannot hold the door off the stop faces
    cuts.append(Pos(0, -RELIEF / 2, -RELIEF / 2) * Box(LENGTH, RELIEF, RELIEF))
    cuts.append(Pos(0, K_STEP - RELIEF / 2, PLATE_T + RELIEF / 2) * Box(LENGTH, RELIEF, RELIEF))
    # Divider groove between the two patterns, both faces
    div_len = PLATE_Y - 6.0
    for z in (RING_DEPTH / 2, PLATE_T - RING_DEPTH / 2):
        cuts.append(Pos(0, 6.0 + div_len / 2 + 0.5, z) * Box(DIVIDER_W, div_len + 1.0, RING_DEPTH))

    for c in cuts:
        body -= c
    return body
