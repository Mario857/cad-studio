"""tile-drill-guide: hand-held starter guide that stops 5-12 mm diamond tile bits wandering on glaze.

Function: a diamond core bit has no centre point and skates across glaze when the hole is started. This
  plate has one guide bore per common wall-plug size (5 and 6 left of the thumb pad, 8/10/12 right of it).
  Use: stick masking tape on the tile, draw a cross through the mark with arms >= 25 mm, set the two
  long-edge V-notches of the chosen bore on one arm and centre the other arm by eye in the bore (or extend
  it ~80 mm and use the two end notches). Press the centre pad with the free thumb and/or tape the two end
  ledges down. Wet the bit and bore (spray bottle or wet sponge; on a wall hold the plate with the
  underside channels pointing UP and spray into them), start at low speed, no hammer, until the bit has
  cut a ~1 mm ring, then lift the guide off and finish the hole without it.
  Why print: passes (b) worth the cost and (c) task jig - the bought equivalent is a tile drill guide
  (Vitrex Mini Hard Tile Guide 4-12 mm GBP 11 at Wickes, Erbauer suction guide GBP 14.99 at Screwfix;
  cached listings, Dec 2026) against about EUR 0.5 of filament, and it is a wear part that can simply
  be reprinted when the bores get sloppy.
Environment: indoor, wet (cooling water, tile slurry), brief friction heat from the bit head, no UV,
  no food contact -> PETG (tougher and ~20 C more heat margin than PLA, unaffected by water).
Loads: thumb pressure ~20-30 N straight down onto a tile (pure compression, plate fully supported); side
  load from a wandering bit a few N. No bending, no cycles that matter -> no force=/loads= declared.
Mechanism: none (plain loose-fit guide bores; docs/mechanisms.md has no row for drill guides).

Dimensions:
  bit nominal diameters 5 / 6 / 8 / 10 / 12 mm      MEASURED (standard metric drill / wall-plug sizes)
  guide clearance +0.8 mm on diameter                design choice, loose guide (not a press/slide fit);
                                                     bit centre is held within ~+-0.5 mm at the tile
  plate thickness 8 mm (6.6 mm straight bore)        design choice
  plate 44 mm wide, body 121 mm, 141 mm over ledges  design choice, no mating
  6 mm of solid plate between bores, 6 mm at ends    design choice
  thumb pad 50 mm zone between the 6 and 8 bores     design choice (thumb 28-61 mm from any bore centre)
  notch: 90 deg V, 2.5 mm deep, full height          design choice (apex sits on the tile = no parallax)
  ledges 10 x 44 x 2 mm at both ends                 design choice (tape tabs + carry the end notches)
  underside V channel 2 wide x 1.2 high, bore -> one long edge  design choice (water in on a wall,
                                                     slurry out; 40 deg roof, no flat ceiling)
  No guessed mating dimension: the only mate is a standard bit in a loose bore; nothing fits tightly.
Assumptions:
  - Brazed diamond bits can measure up to ~0.3 mm over nominal at the grit head (from memory, not
    measured); the 0.8 mm clearance covers that plus print error. If a bit still does not enter, open the
    bore with an ordinary twist drill 1 mm over nominal - do not ream it with the diamond bit (smears
    PETG into the grit).
  - Meant for diamond core / brazed diamond bits. Spear-point carbide bits also start in it but touch the
    bore on two edges only and chew it much faster.
  - Bits larger than 12 mm (pipe cut-outs, 20 mm+) are out of scope; they need a different guide.
  - The guide only STARTS the hole (first ~1 mm). It is not a bushing for drilling the full depth.
Risks:
  - Slips on bare glaze under side load -> hole lands off the mark. Found out on the first hole; use it on
    masking tape (paper grips PETG) and tape the end ledges down for the 5 and 12 bores, which are furthest
    from the thumb. No suction cup or rubber pad, by design; wet tape loses grip, so spray sparingly.
  - Bore glazes/melts if the bit is run fast or dry inside it (the normal temptation on a wall) -> sloppy
    guidance after some tens of starts. Low speed, wet bit, lift off after ~1 mm. Reprint when worn.
  - Thumb is 28 mm from the 6 mm bore centre with the drill chuck above it: keep the thumb in the pad,
    never beside a bore; hammer action OFF (plate and tile both crack).
  - Warped plate, pillowed/bevelled tiles or a grout joint under the plate make it rock -> the bore lifts
    off the tile and guidance is lost. Check flatness after printing; keep the bore side on one tile.
  - Needs ~19 mm (5 bore) to ~22 mm (sideways) of free tile beside the hole: it will not reach a hole
    closer than that to an inside corner or a fitting.
  - Engraved numbers fill with slurry and get hard to read; bores are in size order as a fallback.
Accept:
  1. Each bit (5/6/8/10/12) drops through its numbered bore by hand; side play at the tile <= ~1 mm.
  2. Plate lies flat on a flat tile: no visible rocking, gap under either end <= 0.5 mm.
  3. With the notches on a pencilled cross, the started ring is centred on the mark within 1 mm.
  4. On masking-taped glazed tile, thumb on the pad, the guide does not creep while the first 1 mm is cut
     at low speed in the 6 and 8 bores (5 and 12: with the ledges taped).
  5. After 10 wet starts the used bore still passes test 1 (side play <= ~1.5 mm).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm (lying on the tile; on a wall the tile is simply vertical).
META = dict(
    material="PETG",
    quality="standard",
    standing=False,            # held/taped flat against the tile, never free-standing
    loads=[],
    force=[],                  # compression only, plate fully backed by the tile
    print_orientation=(0, 0, 0),  # flat: bores vertical (round, accurate), notches vertical, text on top
    supports="off",
    brim="auto",
)

# Parameters
BIT_D_LEFT = (5.0, 6.0)          # nominal bit sizes left of the thumb pad, MEASURED (standard)
BIT_D_RIGHT = (8.0, 10.0, 12.0)  # nominal bit sizes right of the thumb pad, MEASURED (standard)
GUIDE_CLEAR = 0.8     # diametral clearance bit -> bore (loose guide)
PLATE_T = 8.0         # guide length incl. funnel
PLATE_W = 44.0
END_MARGIN = 6.0      # solid plate between the outer bores and the body ends
HOLE_GAP = 6.0        # solid plate between neighbouring bores
GRIP_L = 50.0         # thumb zone between the two bore groups
LEDGE_L = 10.0        # tape tab at each end
LEDGE_T = 2.0
CORNER_R = 3.0
TOP_CHAMFER = 0.8
NOTCH_D = 2.5         # depth of the 90 deg sight V-notches
FUNNEL = 1.0          # 45 deg lead-in at the top of each bore
FOOT_RELIEF = 0.4     # chamfer at the bottom of each bore (elephant foot, slurry relief)
DRAIN_W = 2.0         # underside V channel (water in / slurry out) from each bore to the +Y edge
DRAIN_H = 1.2         # apex height: roof 40 deg from vertical, self-supporting
THUMB_D = 26.0        # flat thumb dish (45 deg rim) in the middle of the grip zone
THUMB_DEPTH = 1.5
LABEL_SIZE = 6.0
LABEL_DEPTH = 0.6
LABEL_Y = 13.0        # label centre offset from the bore row (-Y side)


def _layout():
    """Bore centres (x, d) along the row, grip-pad centre x and body length, centred on x=0."""
    bores, x = [], END_MARGIN
    for d in BIT_D_LEFT:
        bores.append((x + d / 2, d))
        x += d + HOLE_GAP
    x -= HOLE_GAP
    grip_x = x + GRIP_L / 2
    x += GRIP_L
    for d in BIT_D_RIGHT:
        bores.append((x + d / 2, d))
        x += d + HOLE_GAP
    body_l = x - HOLE_GAP + END_MARGIN
    return [(c - body_l / 2, d) for c, d in bores], grip_x - body_l / 2, body_l


def _v_notch(depth: float) -> Part:
    """Vertical 90 deg V prism, apex at y=-depth pointing -Y, opening towards +Y."""
    tri = Polygon((0, 0), (depth + 0.5, depth + 0.5), (-depth - 0.5, depth + 0.5), align=None)
    return Pos(0, -depth, -1) * extrude(Plane.XY * tri, PLATE_T + 2)


def _drain(length: float) -> Part:
    """Triangular channel cutter along Y, centred on the origin, base on z=0, apex up."""
    tri = Polygon((-DRAIN_W / 2 - 0.02, -0.02), (DRAIN_W / 2 + 0.02, -0.02), (0, DRAIN_H), align=None)
    return extrude(Plane.XZ * tri, length / 2, both=True)


def build() -> Part:
    bores, grip_x, body_l = _layout()
    total_l = body_l + 2 * LEDGE_L

    base = rounded_box(total_l, PLATE_W, LEDGE_T, radius=CORNER_R)
    body = Box(body_l, PLATE_W, PLATE_T, align=ON_BED)
    body = chamfer(body.edges().group_by(Axis.Z)[-1], TOP_CHAMFER)
    part = base + body

    for x, d in bores:
        r = hole_d(d + GUIDE_CLEAR) / 2
        # guide bore with top lead-in and bottom relief
        part -= Pos(x, 0, PLATE_T / 2) * Cylinder(r, PLATE_T + 2)
        part -= Pos(x, 0, PLATE_T - FUNNEL / 2 + 0.01) * Cone(r, r + FUNNEL, FUNNEL + 0.02)
        part -= Pos(x, 0, FOOT_RELIEF / 2 - 0.01) * Cone(r + FOOT_RELIEF, r, FOOT_RELIEF + 0.02)
        # underside V channel to the +Y edge (self-supporting roof)
        part -= Pos(x, PLATE_W / 4 + 0.5, 0) * _drain(PLATE_W / 2 + 1)
        # sight notches on both long edges
        part -= Pos(x, PLATE_W / 2, 0) * _v_notch(NOTCH_D)
        part -= Pos(x, -PLATE_W / 2, 0) * Rot(0, 0, 180) * _v_notch(NOTCH_D)
        # engraved size number on the -Y side
        part -= Pos(x, -LABEL_Y, PLATE_T - LABEL_DEPTH) * label(f"{d:g}", size=LABEL_SIZE, depth=LABEL_DEPTH + 0.1)

    # row-axis sight notches at the two ledge ends
    part -= Pos(total_l / 2, 0, 0) * Rot(0, 0, -90) * _v_notch(NOTCH_D)
    part -= Pos(-total_l / 2, 0, 0) * Rot(0, 0, 90) * _v_notch(NOTCH_D)

    # thumb dish between the two bore groups
    part -= Pos(grip_x, 0, PLATE_T - THUMB_DEPTH / 2 + 0.01) * Cone(
        THUMB_D / 2 - THUMB_DEPTH, THUMB_D / 2, THUMB_DEPTH + 0.02)

    return part
