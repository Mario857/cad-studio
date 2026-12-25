"""curtain-hook-snap: screw-mounted J-hook for a Ø9 mm curtain rod with a snap-fit retention lip.

HOW IT WORKS
  Base plate (12 x 31 x 4) screws to the uPVC frame face (x=0 plane) with ONE countersunk 3.5 mm
  self-tapping screw (10 mm recommended, 12 mm max), centred on the hook's centre line. The screw sits
  24.5 mm above the bottom edge, ABOVE the gusset, so a screwdriver reaches it straight from the room
  (it used to sit behind the gusset). The hook hangs from the screw: the rod load turns it back to
  vertical, and the 24.5 mm of plate below bears on the frame (tension in screw ~ F*25/24.5).
  A 12 mm wide arm projects 25 mm; its end is a U-cup (bore Ø10.5, rod axis 25 mm from the frame
  face). The outer wall of the cup continues upward as a flexible cantilever finger (2 mm thick,
  ~11.8 mm free length) ending in an inward lip: 45 deg lead-in on top, small shoulder below.
  Push the rod down into the mouth: the finger flexes 0.8 mm (mouth rest 8.2 mm vs rod 9 mm),
  clicks past the lip and the rod drops into the cup. Rod axis in use is along Y.
  Install: screw first, then press the rod in.

SIZES
  Rod Ø9, bore Ø10.5, mouth 8.2 mm: UNVERIFIED (the user's rod, never measured with calipers)
  Frame: outer wall 2.5-3 mm, screw max 12 mm: UNVERIFIED
  3.5 mm countersunk screw, head Ø7 (DIN 7505): STANDARD
  Plate, arm, gusset, rod 25 mm from the frame: DESIGN

NUMBERS
  Finger strain (cantilever eps = 3*t*d / (2*L^2)) = 3*2*0.8/(2*11.8^2) = ~1.7 % (< 2 % ABS limit).
  Lip engagement 2.3 mm, shoulder face ~21 deg from horizontal (retains, but a deliberate lift
  of ~2-3 N with a slight sideways push on the finger frees it). Rod-to-lip gap in the cup 0.3 mm.
  Hold strength: snap-out force roughly 5-10 N (ESTIMATE); one 10 mm screw in uPVC holds
  ~100-200 N pull-out, ample for a light rod (~0.1-0.5 kg => <5 N, prying tension ~1x that), far above a ~0.1 kg curtain-rod inertial load during window slamming.
  Downward load is carried by the stiff cup (2.5 mm bottom wall), not the lip.
  Screws: base 4 mm, csk 2 mm deep, so a 12 mm screw enters the frame max 12-4 = 8 mm (head flush
  to the csk). uPVC outer wall + chamber is normally >8 mm before the steel reinforcement,
  but a shorter 10 mm screw is safer if the profile is shallow (ASSUMPTION; check frame).

PROS: tool-free rod insertion, no extra parts, quiet, prints with zero supports.
CONS: lip can fatigue/creep after many cycles; fixed-size rod; ABS shrink may change the
  gap by ~0.1 mm (tune LIP_PROTRUSION).

Assumptions: flat vertical frame face at least 12 mm wide and 31 mm high; light curtain, ~1 kg per hook.
Risks: the finger snaps off or stays bent (rod jumps out when the window slams); the screw strips in thin uPVC.
Accept: the rod clicks in by hand and does not lift out when shaken; the plate sits flat with the head flush;
1 kg on each hook for a day, no visible sag.
Loads: 1 kg of rod and curtain per hook at the cradle, permanent.

PRINTING: 2 hooks per print (META copies=2: identical copies arranged by the studio).
  Hook and base are both 12 mm wide so the whole part lies flat on a side face, no overhang.
  Orientation: rotated 90 deg about X so the hook profile (J-curve and finger) lies in the XY
  plane; layer lines run across the 12 mm width and do NOT cross the load path or the finger
  bending plane. Zero supports. Slicer: ABS+ 0.20 mm layers (standard), 4 walls, 40 % gyroid
  (grid also fine) infill, 5 top/bottom layers, no supports, brim only if the base warps
  (ABS: enclosed chamber, 100 C bed, close the H2C door).
"""

from build123d import *

from cadlib import *

# Parameters
ROD_D = 9.0
BORE_D = 10.5
BASE_W = 12.0
BASE_L = 31.0
BASE_T = 4.0
HOOK_W = 12.0
ROD_X = 25.0            # rod axis distance from frame face
ARM_H = 6.0
CUP_R = 7.75            # outer radius of the cup (wall 2.5 around the bore)
FINGER_T = 2.0
FINGER_ROOT = 3.0       # finger free below zc - this
FINGER_TOP = 8.8        # above rod axis
LIP_Z = 4.8             # lip start above rod axis
LIP_TIP = 2.3           # protrusion into bore
GUSSET_TOP = 18.0      # gusset meets the plate here
SCREW_Z = GUSSET_TOP + 6.5   # single screw above the gusset: a 12 mm driver passes; y = hook centre
SCREW = ("W3.5", (BASE_T, 0, SCREW_Z), "-X", BASE_T)
LOAD_G = 1000.0        # rod + curtain per hook

ZC = CUP_R
R = BORE_D / 2

META = dict(
    material="ABS",
    quality="standard",
    standing=False,
    loads=[dict(at=(ROD_X, 0, ZC - R), grams=LOAD_G, root=((BASE_T + 0.2, 0, ARM_H), (1, 0, 0)))],
    print_orientation=(90, 0, 0),
    supports="off",
    brim="auto",
    copies=2,
    probes=[
        *screw_probes(*SCREW, what="frame screw"),
        dict(kind="free", a=(ROD_X, -HOOK_W, ZC), b=(ROD_X, HOOK_W, ZC), d=ROD_D, what="rod in the cradle"),
        dict(kind="free", a=(ROD_X - 1.1, 0, ZC), b=(ROD_X - 1.1, 0, ZC + 40), d=8.0,
             what="way in for the rod from above (finger flexes for the last 1 mm)"),
        dict(kind="solid", a=(0.5, 0, 3), b=(ROD_X - R, 0, 3), d=4.0, what="arm to plate"),
        dict(kind="solid", a=(ROD_X + R + 0.95, 0, ZC - 3.5), b=(ROD_X + R + 0.95, 0, ZC + FINGER_TOP - 0.5), d=1.6,
             what="snap finger"),
    ],
)


def build() -> Part:
    cup = Pos(ROD_X, 0, ZC) * (Rot(90, 0, 0) * Cylinder(CUP_R, HOOK_W))
    arm = Pos(0, -HOOK_W / 2, 0) * Box(ROD_X, HOOK_W, ARM_H, align=(Align.MIN, Align.MIN, Align.MIN))
    base = Pos(0, -BASE_W / 2, 0) * Box(BASE_T, BASE_W, BASE_L, align=(Align.MIN, Align.MIN, Align.MIN))
    gusset = Pos(0, 0, 0) * extrude(Plane.XZ * Polygon((BASE_T, ARM_H), (16, ARM_H), (16, ARM_H + 1.6),
                                                        (BASE_T, GUSSET_TOP), align=None), amount=HOOK_W / 2, both=True)
    lwall = Pos(ROD_X - CUP_R, -HOOK_W / 2, ZC) * Box(CUP_R - R, HOOK_W, 4.5, align=(Align.MIN, Align.MIN, Align.MIN))
    fx = ROD_X + R
    finger = Pos(fx, -HOOK_W / 2, ZC - 4.5) * Box(FINGER_T, HOOK_W, FINGER_TOP + 4.5, align=(Align.MIN, Align.MIN, Align.MIN))
    zl = ZC + LIP_Z
    tipx = fx - LIP_TIP
    lip = extrude(Plane.XZ * Polygon((fx + 0.1, zl), (tipx, zl + 0.8), (tipx, zl + 1.7),
                                     (fx + 0.1, zl + 3.9), align=None), amount=HOOK_W / 2, both=True)
    cup = cup - Pos(ROD_X - CUP_R - 1, -HOOK_W, ZC + 4.5) * Box(CUP_R + 1 - R, 2 * HOOK_W, 20, align=(Align.MIN, Align.MIN, Align.MIN))
    part = arm + gusset + cup + lwall
    # free the finger from the cup above FINGER_ROOT
    part = part - Pos(ROD_X, -HOOK_W, ZC - FINGER_ROOT) * Box(CUP_R + 1, 2 * HOOK_W, 20, align=(Align.MIN, Align.MIN, Align.MIN))
    # bore + open throat above the rod axis (between left wall and finger)
    part = part - Pos(ROD_X, 0, ZC) * (Rot(90, 0, 0) * Cylinder(R, 40))
    part = part - Pos(ROD_X - R, -20, ZC) * Box(2 * R, 40, 30, align=(Align.MIN, Align.MIN, Align.MIN))
    part = part + finger + lip
    # hook and base share the same width and side faces
    part = part + base
    return part - wall_screw(*SCREW)
