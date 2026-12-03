"""level-fall-block: stepped block that turns a 600 / 1000 mm spirit level into a fall (gradient) setter.

Function: put the block on the LOW end of flat or straight work (screed rail, formwork, paving, shower
  former, a straightedge, a batten laid on a drain pipe), rest one end of the level on the step marked with
  the wanted fall and the other end directly on the work. Adjust the work until the bubble is centred: the
  work now falls by that percentage. Two staircases back to back, each for one level length; the length is
  engraved on the tower top next to its staircase AND on the side face ("600 mm" / "1000 mm").
  Steps: 1 / 1.5 / 2 / 2.5 / 3 % (10 to 30 mm per metre). Fall labels sit on a low side flange so they stay
  readable while the level covers the steps.
  Why print: passes (a) not easily available - no shop sells a labelled fall block; the bought route is a
  digital level or a level with graduated fall vials (roughly 25-60 EUR, estimate) against < 1 EUR filament.
  The site alternative is hunting for an offcut of exactly the right thickness for every fall.
Environment: building site / garden, wet, dirt, mortar, sun -> PETG (docs/materials.md: outdoors PETG ok,
  PLA softens). Unloaded solid block, so a hot car boot is fine; keep it off a sunlit dashboard (PETG ~70 C).
Loads: static, compressive only: half the weight of a level (<= ~5 N) on a step. No bending, no cycles.
Mechanism: none (solid block, no fits, no moving parts).

Geometry (in-use = print orientation, X along the level, flat on z=0):
  the block tilts with the work, so the level bears on the step edge that faces its far end;
  span = level length - STEP_D (level end over the step, against the riser).
  Step height = fall x span, snapped to the 0.2 mm layer height.
  600 side  (span 585): 5.8 / 8.8 / 11.6 / 14.6 / 17.6 mm
  1000 side (span 985): 9.8 / 14.8 / 19.6 / 24.6 / 29.6 mm
  A 6 mm toe (3.6 mm high) beyond each lowest step keeps its bearing edge away from the block's end edge.
  Toe and flange are 3.6 mm thick so they survive being stood on (and pass the audit's beam estimate).

Dimensions:
  fall steps 1..3 %                        MEASURED (definition: rise / run, no object involved)
  level lengths 600 and 1000 mm            MEASURED (standard catalogue spirit-level lengths; engraved on
                                           the part, so a mismatch with the user's level is visible)
  layer height 0.2 mm (height snapping)    MEASURED (repo "standard" process)
  step depth 15, track width 22, flange 10 x 3.6, toe 6, tower 14 x 36 high, text 6 mm / 0.6 deep, decimal
    dots 1.2 mm square: free design choices, nothing is a fit (a wider level simply overhangs the track).
  Overall 176 x 32 x 36 mm. Fits that need measuring: none (but see the end-cap check, Accept 1).
Assumptions:
  - The user owns a 600 mm and/or 1000 mm level. Other lengths: fall = step height / (length - 15), or edit
    LEVEL_A / LEVEL_B (e.g. 400, 800, 1200) and re-run. A 2000 mm level on the 1000 side gives half the
    engraved fall; a 1200 mm level on the 600 side gives half.
  - The level's metal measuring face reaches to within 15 mm of its end, i.e. the plastic end cap is neither
    proud of nor the only thing touching in the last 15 mm (Accept 1 checks this BEFORE printing). A face
    that merely stops a few mm short changes the fall by <= 2.6 % of its value: ignored.
Risks:
  - Wrong staircase / wrong level length gives a wrong fall with a perfectly centred bubble (1000 mm level
    on the 600-side "2" = 1.2 %; 600 mm level on the 1000-side "2" = 3.4 %). Mitigated by the length on the
    tower top and side face; found by Accept 4.
  - End cap proud of or recessed from the measuring face where it bears: 0.5 mm = 0.085 % on a 600 mm
    level. Found by Accept 1; if it fails, do not print - ask for a variant with deeper steps.
  - Block on the high end, on a mortar crumb or on rough gravel: 1 mm of dirt = 0.17 % on a 600 mm level.
    Sweep the spot. On a bare pipe crown the flat base does not self-centre: lay a straight batten on the
    pipe or hold the block; this is a flat-work tool first.
  - Z accuracy / warp: first-layer squish can make steps ~0.1-0.2 mm low and a 176 mm PETG base can lift at
    the ends; worst case is the lowest 600 step (1 % reads ~0.97 %). Layer snapping alone is <= 1.7 %
    of the value (2 % steps are 11.6 / 19.6 instead of 11.7 / 19.7). Found by Accept 2 and 3.
  - Level slides off a low step when knocked (2-3 mm riser): hold the block end or tape it to the level for
    repetitive work. Engraving packs with mortar: wipe before it sets.
  - Audit note: walls "thinnest ~0.56 mm (p2)" are the islands inside engraved glyphs (cosmetic, not load
    bearing); structural sections are >= 2 mm.
Accept:
  1. BEFORE printing: lay the level on a flat table; no light gap and no cap standing proud under its last
     15 mm at either end.
  2. Calipers: 600-side "1" step 5.8 and "2" step 11.6, 1000-side "1" step 9.8 and "2" step 19.6, all
     +/- 0.15 mm.
  3. Block does not rock on a flat table; the 11 flange labels, both tower-top lengths and both side labels
     are readable, "1.5" / "2.5" show a clear dot.
  4. Set a straight 1 m board to the "2" step with the matching level: measured drop over 1000 mm of board
     is 20 +/- 1.5 mm.
  5. The level end rests stably on every step without tipping the block.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. The audit picks the print orientation.
META = dict(
    material="PETG",
    quality="standard",
    standing=True,             # stands on the work in use
    loads=[dict(at=(-82.0, 0.0, 5.8), grams=500)],  # level end on the bearing edge of the lowest step
    force=[],                  # compression only, far below any limit
    print_orientation="auto",
    supports="off",
    brim="auto",
)

# Parameters
FALLS = (1.0, 1.5, 2.0, 2.5, 3.0)  # percent
LABELS = ("1", "1.5", "2", "2.5", "3")
LEVEL_A = 600.0        # level length for the -X staircase
LEVEL_B = 1000.0       # level length for the +X staircase
STEP_D = 15.0          # step depth along the level
TRACK_W = 22.0         # width of the stepped track
TOWER_L = 14.0         # centre stop between the two staircases
TOWER_RISE = 6.4       # tower height above the highest step
TOE_L = 6.0            # low toe beyond each lowest step
FLANGE_W = 10.0        # label flange beside the track
FLANGE_T = 3.6         # flange and toe height
LAYER_H = 0.2          # step heights are snapped to this
TEXT_SIZE = 6.0
TEXT_D = 0.6
TEXT_EDGE = 1.3        # text margin from the outer flange edge
DOT = 1.2              # decimal dot (square), larger than the font's own
DOT_SPACE = 0.7
BED_CHAMFER = 0.4


def step_heights(level_len: float) -> list[float]:
    span = level_len - STEP_D
    return [round(round(f / 100.0 * span / LAYER_H) * LAYER_H, 2) for f in FALLS]


def _text(s: str) -> list:
    """Engraving solids for s, centred on the origin, z 0..TEXT_D. Decimals get a fat square dot."""
    if "." not in s:
        t = label(s, size=TEXT_SIZE, depth=TEXT_D)
        c = t.bounding_box().center()
        return [Pos(-c.X, -c.Y, 0) * t]
    a, b = (label(p, size=TEXT_SIZE, depth=TEXT_D) for p in s.split("."))
    ba, bb = a.bounding_box(), b.bounding_box()
    total = ba.size.X + bb.size.X + DOT + 2 * DOT_SPACE
    h = max(ba.size.Y, bb.size.Y)
    x = -total / 2
    out = [Pos(x - ba.min.X, -h / 2 - ba.min.Y, 0) * a]
    x += ba.size.X + DOT_SPACE
    out.append(Pos(x + DOT / 2, -h / 2 + DOT / 2, 0) * Box(DOT, DOT, TEXT_D, align=ON_BED))
    x += DOT + DOT_SPACE
    out.append(Pos(x - bb.min.X, -h / 2 - bb.min.Y, 0) * b)
    return out


def _place(loc, solids: list) -> list:
    return [loc * s for s in solids]


def build() -> Part:
    n = len(FALLS)
    ha, hb = step_heights(LEVEL_A), step_heights(LEVEL_B)
    tower_h = round(max(ha[-1], hb[-1]) + TOWER_RISE, 2)
    x0 = -(n * STEP_D + TOWER_L / 2)   # bearing edge of the lowest A step
    xe = x0 - TOE_L                    # block end

    # Staircase profile in XZ: toe, side A rising to the tower, side B falling away, toe.
    pts = [(xe, 0.0), (xe, FLANGE_T), (x0, FLANGE_T)]
    for i, h in enumerate(ha):
        pts += [(x0 + i * STEP_D, h), (x0 + (i + 1) * STEP_D, h)]
    pts += [(-TOWER_L / 2, tower_h), (TOWER_L / 2, tower_h)]
    for i, h in enumerate(reversed(hb)):
        pts += [(TOWER_L / 2 + i * STEP_D, h), (TOWER_L / 2 + (i + 1) * STEP_D, h)]
    pts += [(-x0, FLANGE_T), (-xe, FLANGE_T), (-xe, 0.0)]
    track = extrude(Plane.XZ * Polygon(*pts, align=None), TRACK_W / 2, both=True)

    flange = Pos(0, -(TRACK_W / 2 + FLANGE_W / 2) + 0.5, 0) * Box(
        -2 * xe, FLANGE_W + 1.0, FLANGE_T, align=ON_BED
    )
    part = track + flange
    part = chamfer(part.edges().group_by(Axis.Z)[0], BED_CHAMFER)

    cuts = []
    # Fall labels on the flange, one beside each step, "%" beside the tower; read from the flange side.
    y_lab = -(TRACK_W / 2 + FLANGE_W) + TEXT_EDGE + 2.25
    z_lab = FLANGE_T - TEXT_D
    cuts += _place(Pos(0, y_lab, z_lab), _text("%"))
    for i, s in enumerate(LABELS):
        xa = x0 + (i + 0.5) * STEP_D
        cuts += _place(Pos(xa, y_lab, z_lab), _text(s))
        cuts += _place(Pos(-xa, y_lab, z_lab), _text(s))

    # Level length on the tower top, each line next to (and read from) its own staircase.
    z_top = tower_h - TEXT_D
    cuts += _place(Pos(-TOWER_L / 4, 0, z_top) * Rot(0, 0, -90), _text(f"{LEVEL_A:.0f}"))
    cuts += _place(Pos(TOWER_L / 4, 0, z_top) * Rot(0, 0, 90), _text(f"{LEVEL_B:.0f}"))

    # Level length again on the vertical track face above the flange, under the three highest steps.
    y_face = -TRACK_W / 2 + TEXT_D
    xs = TOWER_L / 2 + 1.5 * STEP_D
    za = FLANGE_T + (ha[-3] - FLANGE_T) / 2
    zb = FLANGE_T + (hb[-3] - FLANGE_T) / 2
    cuts += _place(Pos(-xs, y_face, za) * Rot(90, 0, 0), _text(f"{LEVEL_A:.0f} mm"))
    cuts += _place(Pos(xs, y_face, zb) * Rot(90, 0, 0), _text(f"{LEVEL_B:.0f} mm"))

    for c in cuts:
        part -= c
    return part
