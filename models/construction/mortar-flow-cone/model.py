"""mortar-flow-cone: 70/100/60 mm mini-slump cone for checking mortar and fine-concrete consistency.

Function: the small truncated cone of the mortar flow / mini-slump-flow test. Stand it big end down on a
  damp glass pane or glazed tile, fill it, strike it off, lift it straight up and measure how far the
  mortar spreads (mean of two perpendicular diameters). Write the number next to the water dose and every
  later batch for the brick mold / wall-cap form can be mixed to the same consistency instead of "by feel".
  Why print: passes (a) + (b) - it is laboratory equipment, not sold in DIY shops; a brass / stainless /
  bronze flow mould costs roughly EUR 60-240 from lab suppliers, against well under EUR 1 of filament.
Environment: wet, alkaline cement paste, abrasive sand, rinsed with cold water, stored indoors -> PETG
  (docs/materials.md "Indoor, tougher"; PLA is attacked by alkali and turns brittle when wet).
Use: 1 wipe the plate and the inside of the cone with a damp (or lightly oiled) cloth. 2 centre the cone and
  hold it down on BOTH lugs - thumb and middle finger of one hand span them (~100 mm), the other hand
  scoops; runny mixes float a cone that is held on one side only. Fill in two layers, poke each ~10 times
  with a rod, strike off level, wipe spilt mortar off the plate. 3 wait 15 s, pinch each lug between thumb
  (top) and forefinger (underside) and lift vertically in 1-2 s. 4 measure, rinse the cone at once.
  Flowable mixes (grout, self-levelling, wet-cast) spread on their own. Plastic / stiff mixes barely move:
  after lifting, raise one edge of the plate 10 mm and let it drop, 15 times, then measure - not a
  standard flow table, but repeatable on the same plate. Earth-moist mixes cannot be tested this way.
  Fill volume 344 cm3 (~0.75 kg mortar). Only for mixes with aggregate up to ~4 mm.

Dimensions:
  inner diameter, small (top) end      70.0   MEASURED (standard: EN 1015-3 flow mould; same 60/70/100 cone
  inner diameter, big (bottom) end    100.0   MEASURED  as the UCL / EFNARC mortar spread test, fig. A1.1)
  inner height                         60.0   MEASURED (same standard)
  cone wall                             1.4   design choice, uniform (1.36 normal to the surface; the
                                              standard asks >= 2 mm of brass, not needed for hand use)
  foot ring 4.0 wide x 3.6 high, top rim 2.8 wide x 1.6 high, hoop band 1.2 x 4 at lug height,
  lugs 16 wide reaching r = 55, 0.4 lead-in chamfer on both bed edges: design choices
  No mating dimension: nothing has to fit another object.
Assumptions: used hand-lifted on a plate (no jolting table); results are for comparing your own batches,
  not for certifying to EN 1015-3 (which needs the 2 mm metal mould, tamper and flow table).
  quality "draft" (0.24 mm layers): fewer layers on a part whose size the standard fixes; the layer steps
  on the 14 deg wall stay < 0.1 mm. Print on a smooth plate (the bed face seals).
Loads: ~10 N hand pressure down on each lug while filling (the mortar's own uplift on the sloping wall
  is only ~3 N in total); < 5 N up on each lug when lifting. Static, a few hundred cycles.
Risks: 1 layer lines grip the mortar so the cone drags the pile on lifting -> wet or oil the inside; shows
  as a lopsided spread. 2 held down on one lug only, or lifted crooked, the reading is worthless -> Use 2/3;
  shows as paste creeping under the foot or a spread that is not round. 3 hardened mortar left inside ruins
  the surface -> rinse at once; never chip it out. 4 a lug tears from the wall if the cone is yanked off
  set mortar or levered while rodding (root is wall + hoop band, 2.6 mm; not load-tested). 5 PETG shrink
  or elephant foot moves the 100 mm mouth -> Accept A before trusting numbers against published values.
Check notes: strength - the audit's beam estimate governs at a sliver of the foot ring (x ~ 52), which
  in use is pressed flat on the plate and only carries compression; the foot land was still raised to
  3.6 mm to give that estimate margin (SF 1.3 at 1.6 mm, 1.7 at 2.0 mm, 2.4 at 2.8 mm). The real weak
  point is the lug root, see Risk 4.
  cost WARN kept on purpose - 72 min / 36 g is over the 60 min first-print gate. The size is fixed by the
  standard (166 cm2 of cone wall), there is no mating, snap or fit feature that a coupon could prove, and
  a cut-down slice cannot test what matters (roundness, release, Accept A-D): the whole part is the
  test, at ~EUR 0.8 of filament. A lighter 27 g variant still took 66 min and its wall thinned to 0.8 mm
  at the rim (found in review); the uniform 1.4 mm wall and hoop band are worth the extra 6 min.
Accept: A calipers: big end 100 +-0.5 (just above the 0.4 lead-in), small end 70 +-0.5, height 60 +-0.5 mm.
  B on a glass pane it does not rock and a folded sheet of paper (0.3 mm) does not slide under the foot.
  C filled with mortar and lifted by the lugs it comes off in one pull, lugs do not visibly flex or whiten.
  D two tests from the same batch, same method, differ by <= 10 mm mean spread.
  E after a rinse and a brush no mortar remains in the layer lines.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Printed as modelled (big end on the bed), no supports.
META = dict(
    material="PETG",
    quality="draft",
    standing=True,
    loads=[],
    force=[
        dict(at=(53, 0, 42), newtons=10, dir=(0, 0, -1)),
        dict(at=(-53, 0, 42), newtons=10, dir=(0, 0, -1)),
    ],
    print_orientation=(0, 0, 0),
    supports="off",
    brim="auto",
)

# Parameters
D_TOP = 70.0      # inner diameter small end (standard)
D_BOT = 100.0     # inner diameter big end (standard)
HEIGHT = 60.0     # inner height (standard)
WALL = 1.4        # cone wall, measured horizontally, uniform over the height
FOOT_W = 4.0      # foot ring radial width incl. wall
FOOT_H = 3.6      # foot ring vertical land before the 45 deg shoulder
RIM_W = 2.8       # top rim radial width incl. wall
RIM_H = 1.6       # top rim vertical land above its 45 deg underside
BAND_T = 1.2      # hoop band at lug height: extra thickness over the wall
BAND_H = 4.0      # hoop band vertical land
LUG_R = 55.0      # lug tip radius
LUG_Z = 42.0      # lug top face height (= top of the hoop band)
LUG_T = 3.0       # lug tip thickness
LUG_W = 16.0      # lug width
LUG_FILLET = 3.0  # lug tip corner radius
BED_CHAMFER = 0.4

R_TOP = D_TOP / 2
R_BOT = D_BOT / 2
TAPER = (R_BOT - R_TOP) / HEIGHT  # radius lost per mm of height (0.25)


def _r_out(z: float) -> float:
    """Outer wall radius at height z."""
    return R_BOT + WALL - TAPER * z


def build() -> Part:
    # Every point between the foot and the rim lies on the outer wall line _r_out(z), so the wall is uniform.
    r_foot = R_BOT + FOOT_W
    d_foot = (FOOT_W - WALL + TAPER * FOOT_H) / (1 - TAPER)   # 45 deg shoulder of the foot ring
    r_rim = R_TOP + RIM_W
    d_rim = (RIM_W - WALL - TAPER * RIM_H) / (1 + TAPER)       # 45 deg underside of the top rim
    z_band = LUG_Z - BAND_H
    r_band = _r_out(z_band) + BAND_T
    d_band = BAND_T / (1 + TAPER)                              # 45 deg underside of the hoop band
    z_foot = FOOT_H + d_foot
    z_rim = HEIGHT - RIM_H - d_rim
    profile = Polygon(
        (0, 0),
        (r_foot - BED_CHAMFER, 0),
        (r_foot, BED_CHAMFER),
        (r_foot, FOOT_H),
        (_r_out(z_foot), z_foot),
        (_r_out(z_band - d_band), z_band - d_band),
        (r_band, z_band),
        (r_band, LUG_Z),
        (_r_out(LUG_Z), LUG_Z),
        (_r_out(z_rim), z_rim),
        (r_rim, HEIGHT - RIM_H),
        (r_rim, HEIGHT),
        (0, HEIGHT),
        align=None,
    )
    body = revolve(Plane.XZ * profile, Axis.Z, 360)

    # lifting / hold-down lug: flat top, 45 deg underside, root buried in the wall and the hoop band
    drop = LUG_R - R_TOP
    lug_profile = Polygon(
        (R_TOP, LUG_Z),
        (LUG_R, LUG_Z),
        (LUG_R, LUG_Z - LUG_T),
        (R_TOP, LUG_Z - LUG_T - drop),
        align=None,
    )
    lug = extrude(Plane.XZ * lug_profile, LUG_W / 2, both=True)
    tip_edges = lug.edges().filter_by(Axis.Z).sort_by(Axis.X)[-2:]
    lug = fillet(tip_edges, LUG_FILLET)
    body = body + lug + mirror(lug, about=Plane.YZ)

    # cavity: the standard cone, overshooting both ends by 1 mm, with a 0.4 lead-in at the bed edge
    c = BED_CHAMFER
    cavity_profile = Polygon(
        (0, -1),
        (R_BOT + c + (1 + TAPER), -1),
        (R_BOT - TAPER * c, c),
        (R_TOP - TAPER, HEIGHT + 1),
        (0, HEIGHT + 1),
        align=None,
    )
    cavity = revolve(Plane.XZ * cavity_profile, Axis.Z, 360)
    return body - cavity
