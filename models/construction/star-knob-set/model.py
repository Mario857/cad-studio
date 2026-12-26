"""star-knob-set: M6 + M8 five-lobe clamping knobs that take a standard hex nut OR hex bolt head.

Function: hand knobs for shop jigs, fences, stops and T-track hold-downs. Each knob has a through hole and a
  deep hex pocket open at the top. Drop in a hex nut -> female knob for a stud / hanger bolt. Push a hex bolt
  through from the top -> male knob with any shank length you have in the screw box. Six crush ribs at the
  bottom of the pocket grip the hex: the first hard tightening draws it down onto the seat and it stays there.
  Why print: passes (b) worth the cost - shop star knobs are ~1.50-3.50 EUR each (estimate, not looked up),
  two knobs are ~0.5 EUR of PETG plus a nut/bolt already in the box; partly (a): bought male knobs exist only
  in a few stud lengths, this makes one from any hex bolt.
  Plate: SIZES = ("M6", "M8") - the first print proves the fit of both sizes. Then set e.g.
  SIZES = ("M6", "M6") or ("M8", "M8") for the pair a jig needs and re-run ./cad check.
Environment: indoor workshop, dry, room temperature, occasional oil/dust. No food contact, no UV.
Material: PETG (docs/materials.md "indoor, tougher"): ductile, so the crush ribs deform instead of the hub
  cracking and the lobes survive a drop. It creeps a little more than PLA under a standing load (see Risks 1).
  quality=strong = 4 wall loops, 40 % infill, 6 top layers: the 4 loops around the through hole (1.8 mm) put
  the whole hex seat on solid plastic.
Mechanism: nut trap with crush ribs, no printed threads (docs/mechanisms.md). Pocket walls are the repo snug
  fit (AF+0.30) and carry the torque. Ribs (0.8 wide, one per flat) taper from flush with the wall at their
  top to AF-0.30 at the seat: interference exists in CAD for every nut in the ISO range (AF 9.78-10.00 /
  12.73-13.00) and does not rely on hole shrink; thin ribs crush, so a max nut on a tight print still seats.
Loads: axial clamp load through the seat ring in compression across layers (good direction):
  hard hand torque ~2 Nm on D32 / ~3 Nm on D40 -> F = T/(0.2 d) ~ 1.7 kN (M6) / 1.9 kN (M8). Static.
  Seat bearing by hand calc: hex area minus hole = 52 mm2 (M6) / 88 mm2 (M8) -> ~32 / ~22 MPa against ~50 MPa
  PETG short-term compressive yield: SF ~1.6 / ~2.3 at the hardest hand torque, less under sustained load
  (creep, Risks 1). Failure is benign: the hex beds in, nothing fractures. META force is left empty on
  purpose: the audit's strength check is a bending-beam estimate over the whole plate and returns a
  meaningless number for a pure compression seat (it put the peak on the neighbouring knob).

Dimensions (all mating dimensions are standards):
  M6 hex nut / hex bolt head across flats 10.0 (min 9.78)   MEASURED (ISO 4032 / ISO 4017, cadlib METRIC)
  M8 hex nut / hex bolt head across flats 13.0 (min 12.73)  MEASURED (ISO 4032 / ISO 4017, cadlib METRIC)
  M6 / M8 clearance hole 6.6 / 8.6                    MEASURED (cadlib METRIC table)
  nut height: plain 5.2 / 6.8 max, nyloc 6.0 / 8.0 (DIN 985); bolt head 4.0 / 5.3   MEASURED (standards)
  pocket across flats AF+0.30 (walls), AF-0.30 over the ribs at the seat   design choice (fit, not a mate size)
  seat floor 6.0 (M6) / 7.0 (M8) -> pocket depth 11 / 14: every nut type sits fully recessed   design choice
  rib zone height 6.0 (M6) / 8.0 (M8) = tallest nut                        design choice
  knob D32 x H17 (M6), D40 x H21 (M8); hub face D20 / D24; 5 lobes         design choice (common shop sizes)
Assumptions: nuts/bolts are ISO metric hex (not square, not flange nuts: a flange nut does not enter the pocket).
  Female mode needs the stud to stand >= 11 mm (M6) / 14 mm (M8) proud of the clamped surface for full nut
  engagement (floor + nut height). Male mode uses up 6 / 7 mm of bolt length inside the knob.
  Underside is a cone 40 deg from vertical (50 deg from the bed) so it prints hub-down with zero supports;
  the cone also hides any elephant foot behind the hub face.
  The hex fit is tolerance-robust by design but has not been printed: this 2-knob plate IS the fit test.
Risks: (1) PETG creeps under the nut seat -> a knob left clamped loses preload over days; user notices a
  fence that can be nudged: retighten. Not for guards or anything safety-critical.
  (2) Ribs too weak on a loose print / minimum nut -> nut or bolt drops out when the knob is taken off and
  turned over: one drop of CA glue on the flats (then the knob is dedicated to that nut or bolt).
  (3) Ribs too tight on a tight print -> nut stops above the seat: draw it down with a bolt and washer from
  below, or shave the ribs; do not hammer it in.
  (4) Tightening with a spanner/impact instead of by hand rounds out the pocket or splits the lobes.
  (5) Softens above ~70 C: not for hot machines / car dashboards.
Accept:
  1. An M6 (M8) hex nut drops into the pocket by hand until it meets the ribs and sits on the seat (no gap
     visible past a flat) after one hard hand tightening against a washer on a bolt.
  2. After that tightening the nut stays in when the knob is removed, turned over and shaken.
  3. An M6 (M8) hex bolt pushed through from the top: thread passes the hole without reaming, and after one
     tightening the bolt does not slide back out when the knob is held horizontally and shaken.
  4. Tightened as hard as the hand can on a steel plate: no crack, hex does not spin. After 24 h clamped the
     jig part still cannot be moved by hand (a 1/8 turn retighten is acceptable).
  5. Hub face sits flat on a table, knob does not rock.
"""

from math import radians, sqrt, tan

from build123d import *

from cadlib import *

# Parameters (mm)
# -- M6 knob
M6_D = 32.0             # outer diameter over the lobes
M6_H = 17.0             # total height
M6_HUB_D = 20.0         # flat hub face that bears on the work (also the bed contact)
M6_FLOOR = 6.0          # seat floor under the hex (bolt length used up inside the knob)
M6_RIB_H = 6.0          # crush-rib zone above the seat = tallest M6 nut (nyloc)
# -- M8 knob
M8_D = 40.0
M8_H = 21.0
M8_HUB_D = 24.0
M8_FLOOR = 7.0
M8_RIB_H = 8.0          # tallest M8 nut (nyloc)
# -- shared
LOBES = 5
SCALLOP_R_RATIO = 0.25      # scallop cutter radius / knob diameter
SCALLOP_DEPTH_RATIO = 0.14  # scallop depth / knob diameter
LOBE_FILLET = 1.5           # rounds the lobe tips (2D, before extrude)
TOP_CHAMFER = 1.5
UNDERCUT_DEG = 40.0         # underside cone, degrees from vertical (<= 45 prints without supports)
POCKET_CLEAR = 0.30         # added to AF for the pocket walls (repo snug fit; these carry the torque)
RIB_CLEAR_SEAT = -0.30      # added to AF across opposite ribs at the seat (negative = interference)
RIB_W = 0.8                 # crush rib width (2 extrusion lines), one rib per flat
MOUTH_CHAMFER = 0.6         # lead-in at the pocket mouth
HOLE_LEAD = 0.6             # 45 deg lead-in on the through hole at the hub face (elephant foot relief)
PLATE_GAP = 6.0             # gap between knobs on the plate

SIZES = ("M6", "M8")        # knobs on the plate, in a row along X; e.g. ("M6", "M6") or ("M8", "M8")

DIMS = {
    "M6": (M6_D, M6_H, M6_HUB_D, M6_FLOOR, M6_RIB_H),
    "M8": (M8_D, M8_H, M8_HUB_D, M8_FLOOR, M8_RIB_H),
}

# Coordinates = in-use orientation (hub face down on the work), Z up, mm. Printed exactly like this.
META = dict(
    loose_set=True,            # independent parts, nothing to assemble
    material="PETG",
    quality="strong",
    standing=False,
    loads=[],
    force=[],  # pure compression seat: hand calc in the docstring (beam estimate does not apply)
    print_orientation=(0, 0, 0),  # hub on the bed, pocket up: zero supports, clamp load across layers
    supports="off",
    brim="auto",
)


def _hex(af: float):
    return RegularPolygon(af / sqrt(3), 6)


def knob(size: str) -> Part:
    d, h, hub_d, floor, rib_h = DIMS[size]
    af = METRIC[size]["nut_af"]
    clear = METRIC[size]["clear"]
    r, hub_r = d / 2, hub_d / 2

    # five-lobe plan: disc minus scallops, lobe tips rounded
    scal_r = d * SCALLOP_R_RATIO
    scal_c = r + scal_r - d * SCALLOP_DEPTH_RATIO
    plan = Circle(r) - PolarLocations(scal_c, LOBES) * Circle(scal_r)
    plan = fillet(plan.vertices(), LOBE_FILLET)
    body = extrude(plan, h)

    # revolved envelope: support-free cone under the lobes, chamfer on top
    rise = (r - hub_r) / tan(radians(UNDERCUT_DEG))
    env = Polygon(
        (0, 0), (hub_r, 0), (r, rise), (r, h - TOP_CHAMFER), (r - TOP_CHAMFER, h), (0, h),
        align=None,
    )
    body = body & revolve(Plane.XZ * env, Axis.Z, 360)

    # through hole with a small lead-in at the hub face
    body -= Cylinder(clear / 2, h, align=ON_BED)
    body -= Cone(clear / 2 + HOLE_LEAD, clear / 2, HOLE_LEAD, align=ON_BED)

    # hex pocket, open at the top, with a lead-in chamfer at the mouth
    wall_af = af + POCKET_CLEAR
    pocket = extrude(Plane.XY.offset(floor) * _hex(wall_af), h - floor)
    pocket += loft([
        Plane.XY.offset(h - MOUTH_CHAMFER) * _hex(wall_af),
        Plane.XY.offset(h) * _hex(wall_af + 2 * MOUTH_CHAMFER),
    ])
    body -= pocket

    # six crush ribs, one per flat (flat normals are at 30/90/150 deg): flush with the wall at the top of
    # the rib zone, AF + RIB_CLEAR_SEAT across opposite ribs at the seat
    slabs = Part() + [
        Pos(0, 0, floor) * Rot(0, 0, a) * Box(wall_af, RIB_W, rib_h, align=ON_BED) for a in (30, 90, 150)
    ]
    free = loft([
        Plane.XY.offset(floor) * _hex(af + RIB_CLEAR_SEAT),
        Plane.XY.offset(floor + rib_h) * _hex(wall_af),
    ])
    body += slabs - free
    return body


def build() -> list[Part]:
    parts, x = [], 0.0
    for size in SIZES:
        d = DIMS[size][0]
        parts.append(Pos(x + d / 2, 0, 0) * knob(size))
        x += d + PLATE_GAP
    return [Pos(-(x - PLATE_GAP) / 2, 0, 0) * p for p in parts]
