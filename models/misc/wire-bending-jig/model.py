"""wire-bending-jig: peg-board bending jig with screw-on round formers for making hooks, eyes and S-hooks from 1-3 mm wire.

Function: an 82 x 50 x 8.6 mm plate with a 5 x 4 grid of M4 positions (12 mm pitch). Each position is an M4
  clearance hole with a captive hex nut in the underside. Printed round formers (3 x 10, 14, 20, 30 mm) are
  screwed on from above with M4x16 socket screws wherever the shape needs them: one former sets the bend
  radius, one or two 10 mm pins brace the straight leg, and the free end is pulled round by hand or pliers.
  Set up once, then every hook / eye / S-hook / clip / plant-support loop comes out the same.
  Why print: passes (c) tool that multiplies value - printed once, it turns cheap garden / tie wire into any
  number of identical hooks and clips; the bought alternative is a steel-pin wire bending jig (roughly
  15-30 EUR online, estimate, not a hardware-shop item) or jewellery peg boards that only take wire <= 1 mm.
Environment: workshop bench, indoor, room temperature, dry. No heat, UV or food contact.
Material: PETG - tougher than PLA around the screw holes and under the point loads of the pegs; stiffness is
  not critical because the plate lies flat on the bench and the M4 screws carry the bending.
Loads: wire pulled round a former by hand. Plastic moment of 3 mm soft steel wire ~ 1.6 N*m -> 80-150 N
  sideways on a former. Low cycle count, static. Hand check instead of META force= (the audit's beam estimate
  treats the loose formers and the bench-supported plate as one cantilever, which this is not):
  - screw snug with a hex key ~500 N preload: head bears on 22.6 mm2 of former = ~22 MPa (PETG ~45 MPa), so do
    not overtighten; friction 500 x 0.3 = 150 N holds the former up to the design load;
  - past that the former moves <= 0.15 mm until the steel screw bears on 4 x 4.2 mm of hole wall = ~9 MPa;
  - tipping of a pin: 150 N x 4 mm = 0.6 N*m, needs ~120 N of screw tension on the 10 mm base;
  - plate prying off the bench: 150 N x 13 mm = 2 N*m about the long edge, ~80 N on the two wood screws.
Mechanism (docs/mechanisms.md): screw into plastic -> nut traps (no printed threads < M8); >= 2 mm plastic
  around every hole (formers 2.75 mm wall); mounting screws countersunk with >= 2 mm floor.

Dimensions:
  M4 clearance hole 4.5 in the plate (cadlib bolt_hole)         MEASURED (ISO 273 / cadlib table)
  M4 hex nut 7.0 AF x 3.2 high (cadlib nut_trap)                MEASURED (ISO 4032, ./cad objects m4-nut)
  M4 socket screw head 7.0 dia, length 16 +/- 0.35              MEASURED (ISO 4762, ./cad objects m4-screw)
  former bore 4.3 (0.15 per side on the 4.0 screw)              MEASURED (derived, cadlib hole_d)
  plate thickness 8.6 + former height 8.6 = 17.2 -> M4x16 tip stays 1.2 inside the plate (0.65 worst case
    with a long screw and tall prints)                          MEASURED (derived from the standard lengths)
  nut trap depth 4.4 -> nut seats at 1.2..4.4, screw fully through the nut (>= 2.85 worst case), 4.2 floor
                                                                MEASURED (derived from nut height)
  grid pitch 12.0, 5 x 4 positions                              free design choice (no mate)
  former diameters 10 / 14 / 20 / 30 (inside bend radius 5 / 7 / 10 / 15)   free design choice
  flange on the 20 and 30 formers: lip 1.5, wire channel 5.5 high   free design choice (wire is not a fit)
  mounting holes: 2 x countersunk for 4 mm wood screws, 68 apart   MEASURED (nominal 4 mm csk, head ~8; not critical)
  Guessed mating dimensions: none (every mate is an ISO fastener).
Assumptions:
  - Wire is soft / galvanised steel, copper or aluminium up to 3 mm (hard stainless or spring wire up to ~2 mm).
  - The plate is screwed to a scrap board or the bench with 2 wood screws; the board then closes the nut
    traps, so nuts cannot fall out. Fit all 20 M4 nuts once before mounting. An F-clamp on a plain corner
    also works, but then loose nuts drop out when the plate is lifted.
  - Hardware not printed: up to 6 x M4x16 socket head screws, 20 x M4 nuts, 2 x 4 mm countersunk wood screws.
  - Prints flipped (working face on the bed): nut traps open upward (no bridges), working face is smooth.
    Plate and formers have the same height so the whole set flips onto the bed together.
    The 45 deg underside of the former flanges prints without support in either orientation.
  - Brace-pin gaps come from the fixed grid (pin to 14 former: 5 mm on the diagonal; to 20 former: 2 or 9 mm;
    to 30 former: 4 or 7 mm). The gap does not have to match the wire: the leg settles on the tangent line
    between pin and former. For an exact leg direction use two pins, one each side of the leg.
Risks:
  - Nut trap fit depends on the printer (cadlib default fit, not a coupon-tested value): a loose nut still
    cannot turn in the hex but drops out of an unmounted plate; a tight one is pulled in with a screw.
    Found on the first nut; trap floor is 4.2 mm PETG.
  - A former shifts sideways under hard wire (bore clearance 0.15 per side) or its seat creeps if the screw
    is overtightened -> bend radius varies slightly; found as a former that can be moved by hand: re-snug.
  - Springback: the part opens after bending, more with harder wire, so the inside width is former diameter
    plus springback (about 1-2 mm on the 20 former in 2 mm soft wire; test piece first, then overbend).
  - Flanged 20 / 30 formers hold open hooks down but trap a closed eye (> 270 deg wrap): unscrew the former
    to release it, or make closed eyes on the plain 10 / 14 formers.
  - Wire thicker / harder than assumed levers the plate off the bench or dents the pins -> found as a plate
    that lifts or pins that mark; stay <= 3 mm soft wire.
  - Never fit a screw without a former: the former is the spacer, a bare M4x16 runs into the bench board.
Accept:
  1. An M4 nut pushes into every trap by hand or with light screw pull and does not turn when the screw is tightened.
  2. With a former clamped by an M4x16, nothing protrudes from the plate underside (plate sits flat on the bench).
  3. A former snugged with a hex key cannot be turned or shifted by hand.
  4. 2 mm galvanised wire bent 180 deg round the 20 mm former with a 10 mm pin as brace gives a hook with a
     20-22 mm inside width (former + springback), and five hooks in a row match within 1 mm.
  5. After 20 bends in 3 mm soft wire: no cracks around the used holes, pins not visibly dented.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Parts are laid out side by side for printing.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,                 # screwed / clamped to the bench in use
    loads=[],
    force=[],                       # see Loads: hand check, beam estimate does not apply to a bench plate
    print_orientation=(180, 0, 0),  # working face on the bed, nut traps open upward
    supports="off",
    brim="auto",
)

# Parameters
BOLT = "M4"
PLATE_L = 82.0          # X
PLATE_W = 50.0          # Y
PLATE_T = 8.6           # = FORMER_H so plate and formers flip onto the bed together
CORNER_R = 4.0
EDGE_CHAMFER = 0.4
PITCH = 12.0
NX = 5
NY = 4
TRAP_DEPTH = 4.4        # M4 nut 3.2 + 1.2: the nut seats where an M4x16 tip ends
MOUNT_X = 34.0          # +/- X of the two countersunk bench-screw holes (on the centre line)

FORMER_H = 8.6          # PLATE_T + FORMER_H = 17.2 -> an M4x16 ends 1.2 inside the plate
FORMER_BORE = 4.3       # printed size; tighter than the plate holes so formers stay centred
PIN_D = 10.0            # plain brace pins (also the smallest former)
PIN_COUNT = 3
FORMER_DS = (14.0, 20.0, 30.0)
FLANGE_FROM_D = 20.0    # formers this size and up get a wire-retaining flange
FLANGE_LIP = 1.5        # radial
FLANGE_T = 1.6          # straight rim height
PART_GAP = 4.0          # spacing between parts on the bed


def former(d: float) -> Part:
    r = d / 2
    c = EDGE_CHAMFER
    if d >= FLANGE_FROM_D:
        ro = r + FLANGE_LIP
        z_rim = FORMER_H - FLANGE_T
        pts = [(0, 0), (r - c, 0), (r, c), (r, z_rim - FLANGE_LIP), (ro, z_rim),
               (ro, FORMER_H - c), (ro - c, FORMER_H), (0, FORMER_H)]
    else:
        pts = [(0, 0), (r - c, 0), (r, c), (r, FORMER_H - c), (r - c, FORMER_H), (0, FORMER_H)]
    body = revolve(Plane.XZ * Polygon(*pts, align=None), Axis.Z, 360)
    body -= Pos(0, 0, -0.5) * Cylinder(hole_d(FORMER_BORE) / 2, FORMER_H + 1, align=ON_BED)
    return body


def plate() -> Part:
    p = rounded_box(PLATE_L, PLATE_W, PLATE_T, radius=CORNER_R, bottom_chamfer=EDGE_CHAMFER)
    p = chamfer(p.edges().group_by(Axis.Z)[-1], EDGE_CHAMFER)
    for ix in range(NX):
        for iy in range(NY):
            x = (ix - (NX - 1) / 2) * PITCH
            y = (iy - (NY - 1) / 2) * PITCH
            p -= Pos(x, y, PLATE_T) * bolt_hole(BOLT, PLATE_T + 1, head=None)
            p -= Pos(x, y, 0) * Rot(180, 0, 0) * nut_trap(BOLT, depth=TRAP_DEPTH)
    for sx in (-1, 1):
        p -= Pos(sx * MOUNT_X, 0, PLATE_T) * bolt_hole(BOLT, PLATE_T + 1, head="csk")
    return p


def build() -> list:
    parts = [plate()]
    sizes = [PIN_D] * PIN_COUNT + list(FORMER_DS)
    outer = [d + (2 * FLANGE_LIP if d >= FLANGE_FROM_D else 0) for d in sizes]
    total = sum(outer) + PART_GAP * (len(sizes) - 1)
    x = -total / 2
    y0 = PLATE_W / 2 + PART_GAP
    for d, od in zip(sizes, outer):
        parts.append(Pos(x + od / 2, y0 + od / 2, 0) * former(d))
        x += od + PART_GAP
    return parts
