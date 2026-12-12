"""air-layering-pod: reusable 54 mm rooting pod (2 identical half shells + 2 slide-on seam clips) for air layering.

Function: clamps a ball of wet sphagnum/coir around a ring-barked branch so it roots on the mother plant
  (figs, citrus, roses, olives, ficus, monstera...). Pack both halves, close them around the branch, slide the
  two clips down the seam flanges, then wire or tape the beaded top collar to the branch (this also closes the
  roof seam). On inclined branches pass a twist of garden wire or a 2.5 mm cable tie through the lock hole above
  each clip. Water through the 5 mm hole in the roof. Open after 4-10 weeks, cut below
  the pod, pot the new plant, reuse the pod.
  Why print: passes (b) + (c). Bought rooting balls cost roughly 8-15 EUR per set of 3-5 (estimate, not looked
  up) against well under 1 EUR of filament for this pod, and it is a reusable form that makes one new plant per use.
Environment: outdoors, wet inside, sun, 4-10 weeks per use, no food contact -> PETG (docs/materials.md
  "Outdoors / UV / rain": ASA best, PETG ok; clip arms flex slightly -> not plain PLA). Print it opaque/dark:
  roots avoid light.
Loads: ~150 g of wet moss hanging on the branch; moss packing pressure opens the seam with a few N, carried by
  the two clips (3 mm hooks, load along the layers of the clip arms). No dynamic load.
Mechanism: face-to-face seam flanges, a 45 deg cone pip + dimple per seam for X/Z alignment, and a C-channel
  clip that slides down over each flange pair (hooks behind the flange ribs) and rests on the flange foot.
  Halves are identical (180 deg symmetric): print 2 + 2 clips (this plate).

Dimensions (no dimension mates with a bought or measured object; printed-to-printed fits use cadlib FIT):
  body outer d 54, wall 1.3, cylinder height 28, roof 50 deg, total height 54   MEASURED (design choice, no mate)
  branch hole d 16 (floor + collar): takes any branch 8-15 mm, gap is filled by moss / tape
                                                                        MEASURED (range fit, not a mate)
  collar 5 high, 1.3 wall, 0.8 bead: wire anchor                            MEASURED (design choice)
  seam flange 7 long x 3 thick x 33 high, 0.8 lead-in chamfer on top, rib 2 x 1.2, foot 3 high (clip arms
  overhang it 2 mm = push-off ledge), lock hole d 2.6 above the clip, water hole d 5 in each roof half
                                                                        MEASURED (design choice)
  clip: 1.8 arms/back, 2 x 3 hooks, 24 long                             MEASURED (design choice)
  CLIP_CLEAR 0.25 per side around the ribs (FIT slide), CLAMP_GAP 0.2 per side on the flange faces (snug..slide)
                                                                        MEASURED (both sides printed)
  pip d 4 x 1.2 in dimple d 4.6 x 1.5 (0.3 radial play)                 MEASURED (both sides printed)
Assumptions: branch 8-15 mm (edit BRANCH_HOLE_D for thicker wood, keep < BODY_D / 3); rooting volume ~75 ml (sized, with quality=draft, to print in < 60 min; scale BODY_D / CYL_H up for thick branches);
  opaque filament; seam faces wiped clean of moss before the clips go on.
Risks: (1) clip fit is printer dependent: too tight = clip will not slide on, too loose = seam gap > 0.5 mm;
  found at first dry assembly; fix = CLIP_CLEAR / CLAMP_GAP (one-line edits). The print is not wasted meanwhile:
  ties through the two lock holes plus the collar wire hold the pod shut without clips. Clips give no preload
  (seam gap up to 0.4 mm) and grit or moss on the flange faces blocks them.
  (2) Moss dries out in full sun (thin wall, open collar): check weekly, shade with foil if needed.
  (3) The roof seam is a 1.3 mm butt joint held only by the collar wire; without it the roof edges gape and the
  pod creeps down the branch. Clips are gravity-seated: on inclined branches they walk off unless the lock holes
  are tied. On branches < 10 mm the 16 mm floor hole drains fast: pack moss into the gap.
  (4) PETG chalks after several seasons in sun; use ASA for permanent outdoor use.
  (5) Clear/translucent filament lets light onto the roots -> slow rooting, algae.
  (6) Review notes not changed: ~75 ml is small for 12-15 mm branches (scale up = > 60 min print); clips stand
  on end on ~0.4 cm2 (24 high, 12.5 wide base) with brim auto: add a brim if one tips.
Accept: (a) both halves close on a 8-15 mm stick, pips seat in the dimples, seam gap <= 0.5 mm;
  (b) each clip slides fully down to the foot by hand and comes off again by hand, no tools;
  (c) with both clips on, the halves cannot be pulled apart by hand;
  (d) packed with wet moss, wired at the collar on a vertical ~10 mm branch, it stays put and shut for 24 h;
  (e) a 2.5 mm cable tie or garden wire passes through each lock hole with the clip seated.
"""

from math import cos, radians, tan

from build123d import *

from cadlib import *

# Coordinates = in-use orientation (branch along Z), mm. Plate layout: 2 halves + 2 clips, printed as modelled.
META = dict(
    material="PETG",
    quality="draft",            # coarse layers are fine for a garden pod; fits are on vertical walls
    standing=False,             # hangs on a branch
    loads=[],
    force=[],                   # few-N seam load only, see docstring Loads
    print_orientation=(0, 0, 0),  # as modelled: halves stand on their floor, clips stand on end
    supports="off",
    brim="auto",
)

# Parameters
BODY_D = 54.0          # outer diameter of the pod
WALL = 1.3             # shell wall (3 perimeters; not structural)
CYL_H = 28.0           # height of the cylindrical part (= flange height)
ROOF_DEG = 50.0        # roof slope from horizontal (inside overhang 40 deg from vertical)
BRANCH_HOLE_D = 16.0   # hole in floor and collar
COLLAR_H = 5.0         # straight collar on top (tape / wire anchor)
FLOOR_T = 1.4

FLANGE_L = 7.0         # flange length beyond the body
FLANGE_T = 3.0         # flange thickness (each half)
RIB_W = 2.0            # hook rib at the flange tip
RIB_H = 1.2
FOOT_H = 3.0           # clip stop at the bottom of each flange
FLANGE_EXTRA = 5.0     # flange height above the cylinder (lead-in + lock hole above the clip)
LEAD_IN = 0.8          # chamfer on the flange top
LOCK_HOLE_D = 2.6      # wire / 2.5 mm cable tie through both flanges, above the seated clip
WATER_HOLE_D = 5.0     # watering hole in each roof half
BEAD = 0.8             # wire-retaining bead on the collar top

CLIP_T = 1.8           # clip back and arm thickness
HOOK_W = 2.0           # hook length behind the rib
CLIP_CLEAR = 0.25      # per side around ribs and tip (FIT slide)
CLAMP_GAP = 0.2        # per side between hook and flange face (snug..slide) -> max seam gap 0.4
CLIP_LEN = 24.0

PIP_D = 4.0            # alignment cone on the seam face
PIP_H = 1.2
PIP_PLAY = 0.3
PIP_X = 2.8            # centre, measured outward from the body surface
PIP_Z = 15.0

PLATE_GAP = 8.0        # spacing between parts on the plate

R = BODY_D / 2
HOLE_R = BRANCH_HOLE_D / 2
COLLAR_R = HOLE_R + WALL
ROOF_H = (R - COLLAR_R) * tan(radians(ROOF_DEG))
H_TOT = CYL_H + ROOF_H + COLLAR_H
FLANGE_H = CYL_H + FLANGE_EXTRA
LOCK_Z = FOOT_H + CLIP_LEN + 1.0 + LOCK_HOLE_D / 2 + 0.3   # hole centre, clear of the clip top
_DROP = WALL * (tan(radians(ROOF_DEG)) - 1 / cos(radians(ROOF_DEG)))  # inner cone offset (negative)
ARM_Y = FLANGE_T + RIB_H + CLIP_CLEAR   # clip inner half width at the ribs
HOOK_Y = FLANGE_T + CLAMP_GAP           # clip inner half width at the hooks
CLIP_Y = ARM_Y + CLIP_T                 # clip outer half width
CLIP_BACK_X = R + FLANGE_L + CLIP_CLEAR + CLIP_T  # outer face of the clip back in use


def _flange(sign: int) -> Part:
    """Seam flange + rib + foot on the y >= 0 half; sign = +1 (x > 0) or -1 (x < 0)."""
    x0 = R - 1.0  # starts inside the wall
    bar = Pos(x0, 0, 0) * Box(R + FLANGE_L - x0, FLANGE_T, FLANGE_H, align=(Align.MIN, Align.MIN, Align.MIN))
    rib = Pos(R + FLANGE_L - RIB_W, FLANGE_T, 0) * Box(RIB_W, RIB_H, FLANGE_H, align=(Align.MIN, Align.MIN, Align.MIN))
    post = bar + rib
    post = chamfer(post.edges().group_by(Axis.Z)[-1], LEAD_IN)  # lead-in for the clip
    post -= Pos(R + FLANGE_L / 2, FLANGE_T / 2, LOCK_Z) * teardrop_hole(LOCK_HOLE_D, 3 * FLANGE_T, along="Y")
    # foot = clip stop; narrower than the clip so ~2 mm of each clip arm overhangs it as a push-off ledge
    foot = Pos(x0, 0, 0) * Box(CLIP_BACK_X - x0, FLANGE_T + RIB_H, FOOT_H, align=(Align.MIN, Align.MIN, Align.MIN))
    f = post + foot
    return f if sign > 0 else mirror(f, about=Plane.YZ)


def half() -> Part:
    """One half shell, y >= 0, seam on the XZ plane. Rotating it 180 deg about Z gives the mating half."""
    prof = Polygon(
        (HOLE_R, 0), (R, 0), (R, CYL_H), (COLLAR_R, CYL_H + ROOF_H), (COLLAR_R, H_TOT - 2 * BEAD),
        (COLLAR_R + BEAD, H_TOT - BEAD), (COLLAR_R + BEAD, H_TOT), (HOLE_R, H_TOT),
        (HOLE_R, CYL_H + ROOF_H + _DROP), (R - WALL, CYL_H + _DROP), (R - WALL, FLOOR_T), (HOLE_R, FLOOR_T),
        align=None,
    )
    shell = revolve(Plane.XZ * prof, Axis.Z, 180)
    if shell.bounding_box().min.Y < -1:  # make sure the half is on the y >= 0 side
        shell = Rot(0, 0, 180) * shell
    shell -= Pos(0, (R + COLLAR_R) / 2, CYL_H) * Cylinder(WATER_HOLE_D / 2, ROOF_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    part = shell + _flange(+1) + _flange(-1)
    # pip on the +x flange (points to -y), dimple in the -x flange
    pip = Cone(PIP_D / 2, PIP_D / 2 - PIP_H * 0.9, PIP_H, align=(Align.CENTER, Align.CENTER, Align.MIN))
    part += Pos(R + PIP_X, 0, PIP_Z) * Rot(90, 0, 0) * pip
    dep = PIP_H + PIP_PLAY
    dimple = Cone(PIP_D / 2 + PIP_PLAY, PIP_D / 2 + PIP_PLAY - dep * 0.9, dep,
                  align=(Align.CENTER, Align.CENTER, Align.MIN))
    part -= Pos(-(R + PIP_X), 0, PIP_Z) * Rot(-90, 0, 0) * dimple
    return part


def clip() -> Part:
    """C-channel clip, local X = from the back inner face towards the pod, standing on z = 0."""
    u1 = RIB_W + 2 * CLIP_CLEAR      # end of the rib pocket
    u2 = u1 + HOOK_W                 # end of the hooks
    prof = Polygon(
        (-CLIP_T, -CLIP_Y), (u2, -CLIP_Y), (u2, -HOOK_Y), (u1, -HOOK_Y), (u1, -ARM_Y), (0, -ARM_Y),
        (0, ARM_Y), (u1, ARM_Y), (u1, HOOK_Y), (u2, HOOK_Y), (u2, CLIP_Y), (-CLIP_T, CLIP_Y),
        align=None,
    )
    c = extrude(prof, CLIP_LEN)
    return chamfer(c.edges().group_by(Axis.Z)[0], 0.4)  # elephant foot + lead-in


def clip_in_use(sign: int = 1) -> Part:
    """Clip in its use position on the +x (sign=1) or -x seam; used by the fit self-check only."""
    c = Pos(R + FLANGE_L + CLIP_CLEAR, 0, FOOT_H) * Rot(0, 0, 180) * clip()
    return c if sign > 0 else Rot(0, 0, 180) * c


def build() -> list[Part]:
    h = half()
    h = chamfer(h.edges().group_by(Axis.Z)[0], 0.4)
    c = clip()
    dy = PLATE_GAP
    return [
        h,                                             # half 1, y >= 0
        Pos(0, -dy, 0) * Rot(0, 0, 180) * h,           # half 2, already turned to its mating side
        Pos(-12, R + dy + CLIP_Y, 0) * c,
        Pos(12, R + dy + CLIP_Y, 0) * c,
    ]
