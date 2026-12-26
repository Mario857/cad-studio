"""curtain-hook-latch: screw-on J-hook for a Ø9 mm curtain rod with a hinged press-down latch.

HOW IT WORKS
  Profile lies in the XY plane and is extruded 20 mm along Z (= print Z, so layer lines never cross
  the load-bearing curve; the whole hook prints flat-profile, zero supports).  X = out from the frame
  face (base back at x=0), Y = up in use, rod axis at x=25 (25 mm out), cradle hole Ø10.5.
  Base 20 x 35 x 4 mm with ONE countersunk hole for a 3.5 mm self-tapping screw (10 mm recommended,
  12 mm max) at y=20.5 / z=10, ABOVE the tower: a screwdriver reaches it straight from the room while the
  latch is CLOSED (an open latch is in the way).  It used to sit
  behind the cradle at the end of a 5 mm corridor that no 7 mm head passes; the corridor is gone, tower and
  ring are solid.
  Rod drops into the cradle through a 10 mm top opening; a latch
  arm on a print-in-place vertical pin hinge (pin Ø3, hole Ø3.6 = 0.3 mm radial clearance, 0.3 mm
  Z clearance) swings from ~90 deg open down over the opening.  Press it down: the finger on the
  latch tip rides over a 0.7 mm 45 deg bump on the post (interference 0.4 mm) and clicks shut.
  Hinge stops at 90 deg (tower wall), so it cannot flop over.  Latch (13.4 mm tall, on the bed layer) sits under a
  tower ear; the pin hangs from the ear and has a 45 deg flared foot that traps the latch, no supports.
  Screw depth: 12 mm max screw - 4 mm base (csk head sits flush inside it) = max 8 mm into the
  frame: it bites the 2.5-3 mm outer uPVC wall plus the first chamber, but stops short of the steel
  liner (typically >= 10 mm behind the surface in the screw-line); use screws NOT longer than 12 mm.
PROS/CONS
  + rod cannot jump out when the window is slammed/moved; tool-less; one printed set.
  - small moving part (ABS finger fatigues if clicked thousands of times); bump retention is a
    detent, not a lock; pull on the latch tip with a finger to open.
HOLD STRENGTH (estimate)
  Latch click-open force ~5-10 N (finger flex ~1.5 % strain); fine for a light rod (<0.5 kg).
  Load-bearing arm 5.25 mm thick x 20 mm, bending along layers: holds >10 kg before failing.
  ONE SCREW: the hook hangs from it, the rod load turns it back to vertical.  Prying from the 25 mm lever is
  taken by the 28 mm of plate below the screw: screw tension ~ F*25/28 = 0.9 F.
SIZES
  Rod Ø9, bore Ø10.5, entry 10 mm: UNVERIFIED (the user's rod, never measured with calipers)
  Frame: outer wall 2.5-3 mm, steel liner deeper than 8 mm: UNVERIFIED
  3.5 mm countersunk screw, head Ø7 (DIN 7505): STANDARD
  Plate, tower, latch, rod 25 mm from the frame: DESIGN
RECOMMENDED SLICER SETTINGS
  Orientation: as exported (profile flat on bed, 20 mm tall, Z = extrusion), 2 copies side by side.
  Layer 0.20 mm (0.16 gives cleaner 0.3 mm hinge gap), 4 walls, 40 % gyroid (or 100 % infill
  - parts are small), 4 top/bottom layers, supports OFF, brim OFF (add 3 mm brim if ABS warps),
  enclosed chamber, no fan.  After printing, flex the latch once to break any hinge fusing.
PRINT POSE: the latch is printed LATCH_PRINT_DEG (45 deg) open.  Closed, its finger overlaps the detent
  bump by the 0.4 mm interference and the two would print welded together; part-open, nothing but the
  0.3 mm hinge clearance is close.  Swing it shut after printing.
KNOWN WARNS: 2 bodies = hook + print-in-place latch (intended). 'needs support' 0.8 cm2 = the 6 mm
  ear roof over the latch cavity (z 13.7) and the 0.3 mm gap, a <=8 mm bridge: prints fine with bridge
  settings, no supports.  Latch is 13.4 mm of the 20 mm width; the rod is retained by it.
Risks: the hinge prints fused (latch will not swing: 0.16 mm layers, or CL 0.35) or the finger snaps after many clicks.
Accept: the latch swings free after one firm push and clicks shut; the rod stays in when the hook is shaken upside down;
the screw head sits flush; 1 kg on each hook for a day, no visible sag.
Loads: 1 kg of rod and curtain per hook at the cradle, permanent.
Assumptions: copies=2 (identical hooks printed together); Ø9 rod, Ø10.5 hole; vertical window frame
  (Y = up); steel liner deeper than 8 mm behind the face.
"""

from build123d import *

from cadlib import *

# Parameters
W = 20.0                 # hook width (Z)
BASE_T = 4.0
ROD_X = 25.0
ROD_D = 9.0
HOLE_R = 10.5 / 2
WALL = 2.5
RING_R = HOLE_R + WALL
OPEN_X0, OPEN_X1 = 20.0, 30.0       # 10 mm entry opening for the 9 mm rod
TOWER_Y1 = 13.5
POST_X0, POST_X1, POST_Y1 = 30.0, 33.5, 5.6
PIN = (14.5, 7.5)
PIN_R = 1.5
CL = 0.3                 # hinge clearance
SLOT_Z0, SLOT_Z1 = 0.0, 13.7   # latch lives on the bed layer (z 0..13.4)
KNUCKLE_R = 4.0
ARM_Y0, ARM_Y1 = 6.0, 9.0
ARM_X1 = 35.8
BUMP = 0.7
LATCH_PRINT_DEG = 45.0  # latch pose on the bed, degrees open about the pin (0 = closed: fuses to the bump)
RIM = 0.6               # vertical rim of the pin foot (avoids a knife edge)
HEAD = 0.9              # pin retaining-cone flare (45 deg)
SCREW_Y = TOWER_Y1 + 7.0                # above the tower: a 12 mm driver passes over it
SCREW = ("W3.5", (BASE_T, SCREW_Y, W / 2), "-X", BASE_T)
BASE_Y0, BASE_Y1 = -RING_R, SCREW_Y + 7.0
LOAD_G = 1000.0         # rod + curtain per hook

META = dict(
    material="ABS",
    quality="standard",
    standing=False,
    # in use Y is up, so the weight is a force along -Y (META loads would pull along -Z); x3/5 for the creep target
    force=[dict(at=(ROD_X, -HOLE_R, W / 2), newtons=LOAD_G / 1000 * 9.81 * 5 / 3, dir=(0, -1, 0),
                root=((BASE_T + 0.2, 0, W / 2), (1, 0, 0)))],
    print_orientation=(0, 0, 0),   # profile in XY on the bed, Z = extrusion
    supports="off",
    unsupported="8 mm bridge over the print-in-place latch; supports there would lock the hinge",
    brim="off",
    copies=2,
    probes=[
        # part=0: the latch is closed (below y 11.5) while the screw is driven, not in its print pose
        *[dict(p, part=0) for p in screw_probes(*SCREW, what="frame screw")],
        dict(kind="free", a=(ROD_X, 0, -5), b=(ROD_X, 0, W + 5), d=ROD_D, what="rod in the cradle"),
        dict(kind="free", part=0, a=(ROD_X, 0, W / 2), b=(ROD_X, 40, W / 2), d=ROD_D, what="way in for the rod, latch open"),
        dict(kind="solid", part=0, a=(0.5, -5, W / 2), b=(ROD_X - 6, -5, W / 2), d=4.0, what="arm to plate"),
        dict(kind="solid", part=0, a=(*PIN, 0.1), b=(*PIN, W - 0.1), d=2 * PIN_R - 0.1, what="hinge pin"),
        dict(kind="free", part=1, a=(*PIN, -1), b=(*PIN, W), d=2 * PIN_R + 0.4, what="hinge hole in the latch"),
    ],
)


def prism(x0, x1, y0, y1, z0=0.0, z1=W):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, z0) * Box(
        x1 - x0, y1 - y0, z1 - z0, align=(Align.CENTER, Align.CENTER, Align.MIN))


def cyl(cx, cy, r, z0, z1):
    return Pos(cx, cy, z0) * Cylinder(r, z1 - z0, align=ON_BED)


def latch_blank(grow=0.0):
    z0, z1 = SLOT_Z0 - grow, SLOT_Z1 - CL + grow
    s = cyl(*PIN, KNUCKLE_R + grow, z0, z1)
    s = s + prism(PIN[0], ARM_X1 + grow, ARM_Y0 - grow, ARM_Y1 + grow, z0, z1)
    return s


def build():
    hook = prism(0, BASE_T, BASE_Y0, BASE_Y1)
    hook += prism(BASE_T - 0.1, ROD_X, -RING_R, -2.5)
    hook += cyl(ROD_X, 0, RING_R, 0, W)
    hook += prism(BASE_T - 0.1, OPEN_X0, -RING_R, TOWER_Y1)   # tower, solid up to the plate
    hook += prism(POST_X0, POST_X1, 0, POST_Y1)
    # detent bump on the post's outer face
    bump = extrude(Polygon((POST_X1 - 0.1, 2.8), (POST_X1 + BUMP, 3.8), (POST_X1 - 0.1, 4.8),
                           align=None), amount=W)
    hook += bump
    hook -= cyl(ROD_X, 0, HOLE_R, -1, W + 1)
    hook -= prism(OPEN_X0, OPEN_X1, 0, 30, -1, W + 1)
    hook -= prism(OPEN_X1, 40, POST_Y1, 30, -1, W + 1)   # trim ring crown flush with post top
    hook -= wall_screw(*SCREW)
    # latch swing clearance in the slot layer (0..90 deg), then the pin
    sweep_h = 1.5 + CL
    hook -= cyl(*PIN, KNUCKLE_R + CL, SLOT_Z0 - 1, SLOT_Z1)
    hook -= prism(PIN[0] - sweep_h, PIN[0] + 25, PIN[1] - sweep_h, PIN[1] + 30, SLOT_Z0 - 1, SLOT_Z1)
    hook += cyl(*PIN, PIN_R, 0, W)
    hook += cyl(*PIN, PIN_R + HEAD, 0, RIM)
    hook += Pos(*PIN, RIM) * Cone(PIN_R + HEAD, PIN_R, HEAD, align=ON_BED)

    # latch
    z0, z1 = SLOT_Z0, SLOT_Z1 - CL
    latch = latch_blank()
    finger = extrude(Polygon((ARM_X1 - 2.0, 1.3), (ARM_X1 - 1.2, 0.5), (ARM_X1, 0.5),
                             (ARM_X1, ARM_Y1), (ARM_X1 - 2.0, ARM_Y1), align=None),
                     amount=z1 - z0)
    latch += Pos(0, 0, z0) * finger
    latch -= cyl(*PIN, PIN_R + CL, z0 - 1, z1 + 1)
    # conical retaining head: latch hole flares to the bed (45 deg), pin flares to match
    latch -= cyl(*PIN, PIN_R + CL + HEAD, -1, RIM)
    latch -= Pos(*PIN, RIM) * Cone(PIN_R + CL + HEAD, PIN_R + CL, HEAD, align=ON_BED)
    latch = Pos(*PIN, 0) * Rot(0, 0, LATCH_PRINT_DEG) * Pos(-PIN[0], -PIN[1], 0) * latch
    return [hook, latch]
