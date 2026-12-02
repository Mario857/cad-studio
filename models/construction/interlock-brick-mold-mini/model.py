"""interlock-brick-mold-mini: 1:2.5 scale TEST mold (box + lid) for casting interlocking "stud and socket" concrete bricks.

Function: cast an 80 x 40 x 24 mm dry-stack brick with 2 studs on top and 2 sockets underneath (running bond and
  90 degree corners both line up: stud pitch = brick width = half the brick length). This is the scaled test
  slice required before the full-size 200 x 100 x 60 mold (several hours, > 200 g of filament). It proves the
  casting routine, the lid/collar idea and the stud/socket fit of real cast bricks cheaply. It does NOT prove
  full-size release: sand does not scale and the full-size walls have ~6x the drafted contact area, so the
  full-size mold still needs its own cut-down slice (a one-stud half brick) before the full print.
  Use: garden walls, raised beds, planters, edging. NOT for load-bearing walls of a habitable building.
How to cast: wipe a thin film of cooking/form oil inside box, lid and lid seat. Stick a small square of tape on
  the tip of each cone INSIDE the box (keeps paste out of the vents). Mix 1 part cement : 3 parts sharp sand
  (0-2 mm) with enough water for a plastic, workable mortar (it should slump slightly, not crumble). Fill in two
  layers, tapping the box on the table ~20 times per layer, to just above the seat level. Wipe the seat ledge
  clean, press the lid down until it sits flush (tabs in the notches; excess rises through the collars), pack
  the two collars full straight away and strike them off flush. After 24 h (48 h below ~10 degC) lift the lid
  evenly by both tabs, turn the box over on sand or a folded cloth and tap the brick out. The vents only let air
  in: do not drive a nail through them into green mortar. Keep the brick damp (bag or wet cloth) for 7 days.
Environment: wet, alkaline cement paste (pH ~12-13), outdoors, abrasive sand, repeated flexing at demould.
Material: PETG (docs/materials.md: outdoors/wet row; tolerates alkaline paste and flexes a little at demould;
  PLA softens in sun and degrades in wet alkaline use).
Loads: none structural. ~0.16 kg of wet mortar sits on the floor, which is flat on the table; hand tapping.
  No META force/loads: nothing in the mold carries a load in bending.
Mechanism: rigid one-piece open mold with draft; lid located in a recessed seat so brick height is set by the
  mold (floor to lid), not by trowelling. Studs are formed through open tapered collars in the lid; sockets by
  solid cones on the floor. Vent holes break the vacuum at demould.

Dimensions: the brick mates only with other bricks from this same mold - no bought object is involved.
  Values are free design values fixed here (tagged MEASURED = defined by this file, not guessed from a product).
  brick length 80.0 / width 40.0      MEASURED (design; taken at the TOP face, the widest plane, so butted
                                      bricks give an 80 mm module and the 40 mm stud pitch repeats exactly)
  brick height 24.0                   MEASURED (design; mold floor to lid underside)
  draft 3.0 deg per side              MEASURED (design; bottom face is 77.5 x 37.5, V joints ~2.5 mm at the bottom)
  brick corner radius 2.5             MEASURED (design; no sharp vertical arris to chip)
  bottom arris chamfer 1.0            MEASURED (design; fillet strip in the mold floor corner)
  stud: base dia 16.0, top dia 11.0, height 4.0   MEASURED (design; 32 deg flank so bricks drop in easily)
  socket: base dia 17.4, tip dia 11.15, depth 5.0 MEASURED (design; stud flank offset by the clearance, +1.0 deep)
  stud/socket clearance 0.7 per side  UNVERIFIED (own interface; how accurately mortar reproduces the mold is
                                      not known yet - this test mold exists to confirm it. Check: Accept 3)
  mold wall 1.6, floor 1.6, rim 2.4   MEASURED (design; 4 perimeters, 6 around the lid seat)
  lid: 2.0 thick, seat ledge 2.0, lid clearance 0.6 per side   MEASURED (design; loose on purpose: sand grains)
  stud collars on the lid: wall 2.0, bed-side bore chamfer 0.5 MEASURED (design; chamfer cancels elephant foot,
                                      which would otherwise undercut the stud root and lock the lid on)
  lid tabs 12 wide, 6 beyond the box; vent holes dia 3.0       MEASURED (design)
Assumptions: mortar strength is not controlled here; a 1:3 cement:sand mortar cured damp typically reaches
  roughly 20 MPa or more in compression at 28 days, strongly dependent on water content and curing (general
  figure, not tested). Shrinkage of the mortar (~0.05 %) is ignored. The full-size mold will scale the brick and
  studs x2.5, with 2.0 mm walls; its clearance and draft are to be fixed from this test, not scaled.
Check notes: the spec WARN is intended - this model is the test piece for the one value tagged above. The walls
  check reports a thinnest ~1.1 mm (2nd percentile, status OK) although every nominal wall is >= 1.6 mm; not
  traced to a feature (out/ internals are off limits), most likely edge rays at rims and chamfers. Look at the
  seat corner / 45 deg flare on the first print before trusting it to be slurry-tight.
Risks:
  1. Brick sticks: FDM layer lines run across the pull direction and grip the mortar; 3 deg draft may not be
     enough, and less so at full size. Found by: brick will not drop out after tapping, or the wall cracks when
     flexed. Then: more oil, demould at 24 h not later, or raise DRAFT_DEG to 5.
  2. Studs with voids, a cold joint at the root, or broken off at demould: mortar too dry to pack through the
     11 mm collar opening, collars filled late, lid levered up by one tab, or brick dropped onto its studs.
     Found by: honeycombed, loose or missing studs.
  3. Stud/socket misfit (too tight: bricks rock on the studs; too loose: > 2 mm play). Found by Accept 3.
     SOCKET_CLEAR is the one-line fix (nominal total play is 1.4 mm).
  4. Lid does not seat flush (grit on the ledge, mortar too stiff to squeeze out) -> brick too tall; slurry in
     the seat glues the lid in and leaves fins on the brick top edge. Found by: lid proud of the rim, Accept 4
     fails, lid hard to lift. Mitigation: wipe and oil the seat, knock fins off with a trowel edge.
  5. Tape on a cone tip floats off and paste plugs a vent: clear it with a 2.5 mm drill before the next cast.
  6. Printed mold wears: sand scratches the PETG and release gets worse over tens of casts.
Accept:
  1. Lid drops into its seat by hand with the tabs in the notches and sits flush with the rim (+-0.3 mm).
  2. After 24 h the brick comes out by hand tapping, with no cracked mold wall and no broken brick corner.
  3. Two cast bricks stack stud-in-socket in running bond (offset 40 mm): top brick sits flat without rocking,
     total side play 0.5-2 mm.
  4. Brick height measured at 4 corners is 24 +-0.6 mm; studs are full, without voids larger than 2 mm.
  5. A 7-day-old brick survives a 1 m drop onto soil and carries an adult standing on it laid flat on concrete.
"""

from math import radians, tan

from build123d import *

from cadlib import *

# Coordinates: casting position = use position of the mold = print position (opening up, lid underside down).
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
)

# Brick (1:2.5 test scale; the full-size mold multiplies these by 2.5)
BRICK_L = 80.0         # at the top face (widest plane)
BRICK_W = 40.0
BRICK_H = 24.0
DRAFT_DEG = 3.0
CORNER_R = 2.5
ARRIS = 1.0            # chamfer on the brick's bottom edges
STUD_D = 16.0
STUD_TOP_D = 11.0
STUD_H = 4.0
STUD_PITCH = BRICK_L / 2
SOCKET_CLEAR = 0.7     # per side, socket flank parallel to the stud flank
SOCKET_DEPTH_EXTRA = 1.0
# Mold
WALL = 1.6
FLOOR = 1.6
LIP_WALL = 2.4         # rim around the lid seat (thicker than WALL: the seat corner is the weak spot)
LEDGE = 2.0            # lid seat width
LID_T = 2.0
LID_CLEAR = 0.6        # per side, lid in seat and tab in notch
COLLAR_WALL = 2.0
BORE_CHAMFER = 0.5     # bed-side edge of the collar bores
TAB_W = 12.0
TAB_OUT = 6.0          # tab length beyond the box
VENT_D = 3.0
PART_GAP = 8.0         # box to lid on the plate

STUD_SLOPE = (STUD_D - STUD_TOP_D) / 2 / STUD_H      # radius lost per mm of height


def _prism(z0, z1, l0, w0, r0, l1, w1, r1):
    return loft(
        [Plane.XY.offset(z0) * RectangleRounded(l0, w0, r0), Plane.XY.offset(z1) * RectangleRounded(l1, w1, r1)],
        ruled=True,
    )


def mold_box() -> Part:
    d = BRICK_H * tan(radians(DRAFT_DEG))            # draft run per side over the brick height
    zc = FLOOR + BRICK_H                             # lid seat plane = brick top face
    lb, wb, rb = BRICK_L - 2 * d, BRICK_W - 2 * d, CORNER_R - d
    # outside: drafted body, 45 deg flare under the seat, straight lip around the lid
    ob = (lb + 2 * WALL, wb + 2 * WALL, rb + WALL)
    ot = (BRICK_L + 2 * WALL, BRICK_W + 2 * WALL, CORNER_R + WALL)
    body = _prism(0, zc, *ob, *ot)
    body = chamfer(body.edges().group_by(Axis.Z)[0], 0.4)
    flare = LEDGE + LIP_WALL - WALL                  # 45 deg: run = rise
    f = (zc - flare) / zc
    of = tuple(a + f * (b - a) for a, b in zip(ob, ot))
    ol = (ot[0] + 2 * flare, ot[1] + 2 * flare, ot[2] + flare)
    body += _prism(zc - flare, zc, *of, *ol)
    body += _prism(zc, zc + LID_T, *ol, *ol)
    # inside: drafted cavity with a 45 deg strip in the floor corner, then the lid seat
    cavity = _prism(FLOOR, zc, lb, wb, rb, BRICK_L, BRICK_W, CORNER_R)
    cavity = chamfer(cavity.edges().group_by(Axis.Z)[0], ARRIS)
    seat = (BRICK_L + 2 * LEDGE, BRICK_W + 2 * LEDGE, CORNER_R + LEDGE)
    body -= cavity
    body -= _prism(zc, zc + LID_T + 1, *seat, *seat)
    # notches in the lip for the lid tabs (down to the seat plane only: the cavity stays sealed)
    notch = Box(2 * LIP_WALL + 2, TAB_W + 2 * LID_CLEAR, LID_T + 1, align=ON_BED)
    for s in (1, -1):
        body -= Pos(s * (BRICK_L / 2 + LEDGE + LIP_WALL / 2), 0, zc) * notch
    # socket formers (stud flank offset outward by the clearance) + vacuum vents
    depth = STUD_H + SOCKET_DEPTH_EXTRA
    r_base = STUD_D / 2 + SOCKET_CLEAR
    r_tip = r_base - STUD_SLOPE * depth
    for s in (1, -1):
        body += Pos(s * STUD_PITCH / 2, 0, FLOOR) * Cone(r_base, r_tip, depth, align=ON_BED)
    for s in (1, -1):
        body -= Pos(s * STUD_PITCH / 2, 0, -1) * Cylinder(VENT_D / 2, FLOOR + depth + 2, align=ON_BED)
    return body


def lid() -> Part:
    ll = BRICK_L + 2 * LEDGE - 2 * LID_CLEAR
    lw = BRICK_W + 2 * LEDGE - 2 * LID_CLEAR
    tab_span = BRICK_L + 2 * (LEDGE + LIP_WALL + TAB_OUT)
    outline = RectangleRounded(ll, lw, CORNER_R + LEDGE - LID_CLEAR) + Rectangle(tab_span, TAB_W)
    plate = extrude(outline, LID_T)
    plate = chamfer(plate.edges().group_by(Axis.Z)[0], 0.4)
    for s in (1, -1):
        x = s * STUD_PITCH / 2
        plate += Pos(x, 0, 0) * Cone(STUD_D / 2 + COLLAR_WALL, STUD_TOP_D / 2 + COLLAR_WALL, STUD_H, align=ON_BED)
    for s in (1, -1):
        x = s * STUD_PITCH / 2
        plate -= Pos(x, 0, -1) * Cone(STUD_D / 2 + STUD_SLOPE, STUD_TOP_D / 2 - STUD_SLOPE, STUD_H + 2, align=ON_BED)
        plate -= Pos(x, 0, 0) * Cone(
            STUD_D / 2 + BORE_CHAMFER, STUD_D / 2 - STUD_SLOPE * BORE_CHAMFER, BORE_CHAMFER, align=ON_BED
        )
    return plate


def build() -> list[Part]:
    dy = (BRICK_W / 2 + LEDGE + LIP_WALL) + PART_GAP + (BRICK_W / 2 + LEDGE)
    return [mold_box(), Pos(0, -dy, 0) * lid()]
