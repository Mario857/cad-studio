"""cat-hole-trowel: 160 mm leave-no-trace backpacking trowel, curved blade, serrated edge, depth marks.

Spec: 160 mm long, 52 mm wide blade, 3.2 mm thick curved (scoop) blade - the outline is cut from a
R60 cylindrical shell, so the whole tool is curved across its width for stiffness. Triangular spine rib
(9 mm deep, 45° flanks, blunt ridge) under the centreline, tapering out before the tip. Serrated top edge (pitch 4,
2 mm teeth) for cutting roots, pointed tip, 40 mm wide handle, diamond hang hole (8 mm).
Depth marks: grooves across the scoop at 5 cm (1 line), 10 cm (2 lines) and 15 cm (3 lines) from the
tip - dig until the 15 cm mark is level with the ground (cat-hole 15-20 cm deep, 60 m from water).
In-use: length along X (tip at +X), width Y, scoop concave up (+Z).

Print: on its straight lower (-Y) edge, rotated 90° about X, so the extrusion lines and layers run
along the length (bending strength while prying), the scoop curve and 45° rib print without supports.
That is why the outline has a straight bottom edge (with a 2 mm stiffening flange that forms a
~15 mm wide stable footprint) and the handle sits on that side.
Hardware: none.
Dimensions: all DESIGN (nothing mates with it); depth marks at 50 / 100 / 150 mm from the tip.
Loads: digging and prying by hand, taken as 40 N at the tip, short moments, hand at the front of the handle. The highest stress
  is at the handle neck (x about 59, between the two 10 cm marks): 40 N x 101 mm; the blade behind the tip sees less.
Risks: prying out stones bends or splits the tool at the neck: white marks there. Cut roots, do not lever them.
Accept: no white marks after digging one 15 cm hole in garden soil.
Assumptions: strength before weight (the 21 g version was at its limit at the neck); asymmetric (straight-backed) outline is the price of support-free
edge-on printing.
"""

from build123d import *

from cadlib import *

LENGTH = 160.0
BLADE_W = 52.0
HANDLE_W = 40.0
HANDLE_L = 55.0           # handle length from the back end
SHOULDER_L = 14.0         # handle widens to the blade over this length
TIP_LEN = 20.0            # pointed tip length
THICK = 3.2               # blade thickness (loaded)
SCOOP_R = 60.0            # cross curvature radius
RIB_H = 9.0               # spine rib depth (45° flanks)
RIB_FLAT = 2.0            # blunt ridge, it lies in the palm
RIB_END = 125.0           # rib has faded out here (x)
RIB_TAPER = 30.0          # length of the fade
SERR_X0, SERR_X1 = 70.0, 128.0
SERR_PITCH = 4.0
SERR_DEPTH = 2.0
FLANGE_T = 2.0            # back-edge flange thickness
FLANGE_DROP = 6.0         # flange reaches this far below the blade underside
HANG_D = 8.0              # diamond hang hole (diagonal)
HANG_X = 12.0
MARK_W = 0.8
MARK_DEPTH = 0.6
MARK_L = 34.0             # grooves stay off the edges: they carry the bending load
MARK_SPACING = 2.4

RIB_LOW = -THICK - RIB_H             # lowest line of the rib
Y0 = -BLADE_W / 2                    # straight bottom (print bed) edge
Y1 = BLADE_W / 2
YH = Y0 + HANDLE_W
HANG_Y = Y0 + 11.0                   # beside the rib
NECK_X = LENGTH - 100 - MARK_SPACING / 2   # weakest section: a depth mark right in front of the handle


def _mid(y: float) -> float:
    """Height of the middle of the blade below the depth marks at this y."""
    return SCOOP_R - ((SCOOP_R + (THICK + MARK_DEPTH) / 2) ** 2 - y ** 2) ** 0.5


META = dict(
    material="ABS",
    quality="strong",
    standing=False,
    loads=[],
    force=[dict(at=(LENGTH, 0, 0), newtons=40, dir=(0, 0, 1), root=((x, 0, -THICK / 2), (1, 0, 0)))
           for x in (NECK_X, RIB_END + 1)],
    print_orientation=(90, 0, 0),  # on the straight -Y edge: layers along the length
    supports="off",
    brim="on",
    probes=[
        dict(kind="solid", a=(10, 0, -THICK - 1.5), b=(RIB_END - RIB_TAPER, 0, -THICK - 1.5), d=2.0, what="spine rib"),
        dict(kind="solid", a=(HANDLE_L - 5, 0, -THICK - 5.5), b=(HANDLE_L + 15, 0, -THICK - 5.5), d=4, what="deep rib at the neck"),
        dict(kind="solid", a=(HANDLE_L - 5, YH - 2, _mid(YH - 2)), b=(HANDLE_L + 15, YH - 2, _mid(YH - 2)), d=1.8, what="wide neck"),
        dict(kind="free", a=(RIB_END - 3, -8, -THICK - 2.0), b=(RIB_END - 3, 8, -THICK - 2.0), d=1.0, what="rib fades out"),
        dict(kind="hole", a=(HANG_X, HANG_Y, 10), b=(HANG_X, HANG_Y, -10), d=5.0, what="hang hole"),
    ],
)


def _outline():
    pts = [(0, Y0), (LENGTH - TIP_LEN, Y0), (LENGTH, 0.0), (LENGTH - 30, Y1)]
    # serrated top edge, from the tip side back
    x = SERR_X1
    while x - SERR_PITCH >= SERR_X0:
        pts += [(x, Y1), (x - SERR_PITCH / 2, Y1 - SERR_DEPTH)]
        x -= SERR_PITCH
    pts += [(x, Y1), (HANDLE_L + SHOULDER_L, Y1), (HANDLE_L, YH), (0, YH)]
    return Polygon(*pts, align=None)


def _shell(r_in, r_out) -> Part:
    c = Pos(LENGTH / 2, 0, SCOOP_R) * Rot(0, 90, 0)
    return c * Cylinder(r_out, LENGTH + 10) - c * Cylinder(r_in, LENGTH + 12)


def build() -> Part:
    prism = extrude(Plane.XY.offset(-30) * _outline(), 60)
    blade = prism & _shell(SCOOP_R, SCOOP_R + THICK)
    # spine rib under the centreline, 45° flanks, tapering out toward the tip
    half = RIB_H + 1 + RIB_FLAT / 2
    tri = Polygon((-RIB_FLAT / 2, -RIB_H - 1), (RIB_FLAT / 2, -RIB_H - 1), (half, 0), (-half, 0), align=None)   # counter-clockwise: extrudes to +X
    rib = Pos(4, 0, -THICK + 1) * extrude(Plane.YZ * tri, RIB_END - 4)
    ramp = Polygon((RIB_END - RIB_TAPER, RIB_LOW), (RIB_END + 1, RIB_LOW), (RIB_END + 1, -THICK), (RIB_END, -THICK), align=None)
    rib -= extrude(Plane.XZ * ramp, 20, both=True)
    blade += rib & prism
    # back-edge flange: stiffens the straight edge and is the wide, stable print footprint
    fl_z0 = -THICK - FLANGE_DROP
    fl_z1 = SCOOP_R - (SCOOP_R ** 2 - Y0 ** 2) ** 0.5 + THICK
    blade += Pos(0, Y0, fl_z0) * Box(LENGTH - TIP_LEN - 4, FLANGE_T, fl_z1 - fl_z0, align=(Align.MIN, Align.MIN, Align.MIN))
    # hang hole (diamond: 45° roof when printed on edge)
    blade -= Pos(HANG_X, HANG_Y, -30) * extrude(Rot(0, 0, 45) * Rectangle(HANG_D / 1.414, HANG_D / 1.414), 60)
    # depth marks: 1/2/3 grooves at 5/10/15 cm from the tip, cut into the scoop face
    skin = _shell(SCOOP_R - 1, SCOOP_R + MARK_DEPTH)
    for n, d in ((1, 50.0), (2, 100.0), (3, 150.0)):
        for i in range(n):
            x = LENGTH - d + (i - (n - 1) / 2) * MARK_SPACING
            blade -= skin & Pos(x, 0, 0) * Box(MARK_W, MARK_L, 100)
    return blade
