"""wall-mixer-jig: 150 mm setting bar for the two G1/2 wall elbows of a wall-mounted mixer tap.

Function: plumbing first-fix aid. A wall-mounted bath / shower / kitchen mixer hangs on two G1/2 female wall
  elbows that must sit 150 mm apart, level, with parallel faces. Screw two G1/2 blanking plugs (or nipples /
  tap extensions) through the two eyes into the elbows: the bar now holds the pair as one rigid unit at
  150 mm. Push the bar DOWN onto both threads before tightening (takes out the eye play), wing handles
  horizontal. Offer it to the wall, lay a spirit level on the straight top edge, line the centre notch up with
  the tap axis, fix the elbows, take the bar off before plastering / tiling (plugs go back in).
  It sets pitch, level and parallel faces, NOT depth: check the elbow faces against the planned finished-tile
  plane separately. Only useful with separate elbows; a double wall plate already fixes the pitch.
  Flat face = wall side (sits on the elbow faces, i.e. on the future finished-tile plane); text faces the room,
  H = hot on the left, C = cold on the right.
Why print: passes (a) task-specific setting jig + (c) printed once, sets every tap in the house; the bought
  alternative is a plug set with spacer bar or a mounting plate that stays in the wall (roughly 4-15 EUR,
  estimate) against about 0.5 EUR of filament. Plain plugs without any spacer cost 3.49-4.99 EUR each (toom.de, 2026).
Environment: building site, indoor, wet mortar / plaster splashes, no heat, no UV, no food contact -> PETG
  (tough, alkali- and water-resistant; PLA would do but chips when dropped).
Loads: none in use beyond hand forces and the plug clamp (compression through the eye). No `force` declared.
Mechanism: none (two clearance eyes). No snap, thread or press fit.

Dimensions:
  elbow centre distance 150.0          STANDARD (wall mixers; Hansgrohe data sheet: 150 +- 12 mm,
                                        the tap's S-unions absorb the +-12)
  G1/2 thread major diameter 20.955    STANDARD ISO 228-1
  eye diameter 21.5 printed            DESIGN: thread + 0.55 (EYE_CLEAR); worst-case pitch error +-0.55 mm
  eye lug thickness 4.0                DESIGN (uses 4 mm of the plug's >= 10 mm thread, >= 3 turns remain)
  bar 190 x 40, beam 9 deep            DESIGN (no mating feature)
Assumptions: the plug / nipple has a collar or flange >= 26 mm that clamps the lug (plastic site plugs do; a
  24 mm hex or a bare nipple bears on ~1 mm only: add a 3/4" tap washer or a backnut). The lug is flat for
  19 mm around each eye axis, so collars up to 38 mm seat flat; wing handles turn above the 9 mm beam.
Risks: (1) bar left on while plastering gets buried / bonded: remove it once the elbows are fixed.
  (2) plug overtightened against the 4 mm lug: the lug creeps and the eye ovalises; hand-tight is enough, the
  user sees a dented ring around the eye. (3) elbows fixed to an uneven wall twist the bar instead of the
  bar correcting them: the beam is stiff in-plane (pitch, level) but only moderately stiff out of plane
  (4 mm lugs + gussets, PETG); check both elbow faces with a straightedge. (4) PETG shrink / XY scale error
  of 0.3-0.5 % = 0.45-0.75 mm on 150: harmless with S-unions (+-12), check with a rule once before using it
  for a rigid direct-fit tap. (5) one-sided rim on a thin plate can bow the bar slightly; a bow tilts the
  lugs, so reprint with brim on if Accept 5 fails. (6) eye play 0.55 mm can skew the bar 0.2 deg (3.7 mm/m)
  if it is not pushed down onto both threads before tightening.
Accept:
  1. Distance between the eye centres (inner edge to inner edge + one eye diameter) is 150.0 +- 0.8 mm.
  2. A G1/2 male thread (plug, nipple, tap extension) drops through each eye by hand, with visible play < 1 mm.
  3. With both plugs hand-tight in two loose elbows, the elbows cannot be moved relative to each other.
  4. A spirit level laid on the top edge reads the same turned end for end (edge is straight).
  5. Lying wall-face down on a flat table the bar does not rock (no warp > 0.5 mm).
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation: bar on the wall, X along the bar, Z up, wall at y = 0, room at -Y.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(-90, 0, 0),  # wall face flat on the bed, beam rim up: no overhangs
    supports="off",
    brim="auto",
)

# Parameters (mm)
PITCH = 150.0          # STANDARD: wall-mixer connection centres
G12_MAJOR = 20.955     # STANDARD: G1/2 thread major diameter, ISO 228-1
EYE_CLEAR = 0.55       # diametral clearance of the eye over the thread
BAR_W = 40.0           # bar width (vertical extent on the wall)
PLATE_T = 2.0          # web thickness inside the beam
LUG_T = 4.0            # thickness of the two eye lugs (clamped by the plug)
GUSSET_L = 14.0        # rim run-out ramp from the beam end onto each lug (stiffens the neck)
BEAM_L = 104.0         # rimmed box-beam length (centred); ends 23 mm short of each eye centre
BEAM_H = 9.0           # total beam depth = width of the level ledge
RIM_W = 2.4            # beam rim wall
NOTCH = 1.0            # depth of the centre / eye-axis V notches
TEXT_SIZE = 7.0
TEXT_DEPTH = 0.6
CENTRE_GROOVE_W = 0.8

BAR_L = PITCH + BAR_W  # semicircular ends concentric with the eyes


def _probes() -> list[dict]:
    def across(kind, x, z, d, what):          # room side -> wall side
        return dict(kind=kind, a=(x, -BEAM_H - 1, z), b=(x, 1, z), d=d, what=what)

    mid = BAR_W / 2
    return [
        *[across("hole", sx * PITCH / 2, mid, G12_MAJOR, f"G1/2 eye {side}") for sx, side in ((-1, "left"), (1, "right"))],
        *[across("free", x, z, 0.6, f"V notch {what} {edge}")
          for x, what in ((-PITCH / 2, "left eye"), (0, "tap axis"), (PITCH / 2, "right eye"))
          for z, edge in ((BAR_W - NOTCH / 2, "top"), (NOTCH / 2, "bottom"))],
    ]


META["probes"] = _probes()


def _flat() -> Part:
    """Bar lying wall-face down on z=0 (the print pose): X along the bar, Y across, Z = away from the wall."""
    outline = SlotOverall(BAR_L, BAR_W)
    bar = extrude(outline, PLATE_T)

    # eye lugs: thicker pads outside the beam
    lug_zone = Rectangle(BAR_L, BAR_W) - Rectangle(BEAM_L, BAR_W)
    bar += extrude(outline & lug_zone, LUG_T)

    # box-beam rim: stiffness + a 9 mm wide ledge for the spirit level
    rim = Rectangle(BEAM_L, BAR_W) - Rectangle(BEAM_L - 2 * RIM_W, BAR_W - 2 * RIM_W)
    bar += extrude(rim, BEAM_H)

    # gussets: the long rims ramp down onto the lugs so the neck between beam and eye is not a hinge
    ramp = extrude(Plane.XZ * Polygon((0, LUG_T), (GUSSET_L, LUG_T), (0, BEAM_H), align=None), -RIM_W)
    for sx in (-1, 1):
        for y in (BAR_W / 2 - RIM_W, -BAR_W / 2):
            g = Pos(BEAM_L / 2, y, 0) * ramp
            bar += g if sx > 0 else mirror(g, about=Plane.YZ)

    # elephant-foot chamfer on the bed (= wall) face
    bar = chamfer(bar.edges().group_by(Axis.Z)[0], 0.4)

    # eyes for the G1/2 threads
    eye_d = hole_d(G12_MAJOR + EYE_CLEAR)
    for sx in (-1, 1):
        bar -= Pos(sx * PITCH / 2, 0, -1) * Cylinder(eye_d / 2, BEAM_H + 2, align=ON_BED)

    # V notches: tap axis (x = 0) and both eye axes, on the top and bottom edges, full depth
    vee = extrude(Polygon((0, -NOTCH), (NOTCH, 0), (-NOTCH, 0), align=None), BEAM_H + 2)   # counter-clockwise: extrudes up
    for x in (-PITCH / 2, 0, PITCH / 2):
        bar -= Pos(x, BAR_W / 2, -1) * vee
        bar -= Pos(x, -BAR_W / 2, -1) * (Rot(0, 0, 180) * vee)

    # engraved centre line and labels on the beam floor (read from the room side)
    z_eng = PLATE_T - TEXT_DEPTH
    bar -= Pos(0, 0, z_eng) * Box(CENTRE_GROOVE_W, BAR_W - 2 * RIM_W - 4, TEXT_DEPTH + 1, align=ON_BED)
    for x, txt in ((-42, "H"), (-19, "G1/2"), (16, "150"), (42, "C")):
        bar -= Pos(x, 0, z_eng) * label(txt, size=TEXT_SIZE, depth=TEXT_DEPTH + 1)
    return bar


def build() -> Part:
    # stand the bar up on the wall plane: flat +Z (room side) -> -Y, flat +Y -> +Z
    return Pos(0, 0, BAR_W / 2) * (Rot(90, 0, 0) * _flat())
