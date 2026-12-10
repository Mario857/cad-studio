"""bike-chain-keeper: dummy-hub roller that carries the chain when the rear wheel is out (thru-axle or QR).

Function: with the rear wheel removed (chain cleaning / lubing, transport, storage) the chain hangs slack,
  slaps the chainstay paint and cannot be pedalled through a cleaner. This grooved roller takes the place of
  the cassette so the chain stays tensioned by the derailleur and runs when you turn the cranks.
  - 12 mm thru-axle frame: slide the ROLLER alone onto the bike's own axle with its raised end boss
    towards the drive-side dropout (the boss, dia 20 like a hub end cap, keeps the dia 46 rim off the frame
    and hanger), thread the axle in finger-snug.
  - Open (quick-release) dropout: ROLLER on the HUB spindle (boss towards the hub flange), DROPOUT WASHER
    boss in the drive-side slot, pushed to the closed end of the slot, one M5 x 45 socket-head screw through
    everything (hold it with a hex key), KNOB (holds an M5 nut) outside the dropout. Clamps one side only.
  - Shift the derailleur until its upper pulley lines up with the groove (the groove centre sits ~12 mm
    inboard of the dropout face = about the 2nd-4th smallest sprocket), not blindly to the smallest one.
  Why print: passes (a) + (b) - a chain keeper is a bike-workshop tool not sold in hardware / household
  shops; bought ones (Park Tool DH-1, Pedro's, Feedback Sports) cost roughly 10-25 EUR (estimate, not looked
  up) against ~0.5 EUR of filament + one M5 screw and nut, and it is built only on axle / chain standards.
Environment: garage / outdoors for minutes at a time, chain oil, degreaser, water -> PETG (oil and
  solvent tolerant, tough; docs/materials.md "tougher, mild heat"). PLA would also work but crazes in degreaser.
Loads: derailleur cage spring only (no pedalling torque reaches the roller): about 2 x 15-25 N chain runs,
  resultant <= 50 N radial on the roller, static / slow rotation, low cycle count.
  Hand check (QR mode, 50 N at <= 13 mm from the dropout face, M = 0.65 Nm): the M5 steel screw alone
  (root 4.13 mm, Z = 6.9 mm3) sees ~94 MPa vs 640 MPa yield (8.8) -> SF ~7; the printed spindle alone
  (tube 11.9 / 5.5, Z = 158 mm3, across layers) would see ~4 MPa vs ~25 MPa PETG Z strength -> SF ~6.
  META force is left empty on purpose: the audit's beam estimate treats the 4-part print plate as one
  solid beam (it reported the gap between two parts as the weak section), so it is meaningless here.
Mechanism (docs/mechanisms.md): no printed thread (M5 < M8) -> through screw + nut trap in the knob.

Dimensions:
  thru-axle diameter 12.0              MEASURED (standard 12 x 142 / 12 x 148 rear thru-axle)
  QR rear axle / dropout slot 10.0     MEASURED (standard 10 mm rear axle; locating boss 9.5 also clears
                                       painted slots and 3/8 in = 9.5 mm axle frames)
  QR skewer / clamp screw M5           MEASURED (standard; cadlib m5-screw clear hole 5.5, m5-nut AF 8;
                                       nut pocket 4.8 deep takes DIN 934 (4.0) and ISO 4032 (4.7) nuts)
  chain outer width <= 7.3             MEASURED (standard 1/2 in chains: 8-speed 7.3 ... 12-speed 5.3);
                                       groove flat 8.0 takes all of them
  roller groove dia 38, flange dia 46  design choice (close to an 11T sprocket, not a mating dimension)
  roller width 19.2 + 2.0 end boss     design choice (derived: 8 flat + 2 x 4 flank + 2 x 1.6 rim; boss
                                       dia 20 x 2 = hub end-cap / locknut face size, washer dia 20 likewise)
  dropout washer boss height 2.5       design choice: must be shorter than the dropout is thick. Dropout
                                       thickness is not standardised; 2.5 is below any real dropout (>= 3 mm).
Assumptions: the bike has a derailleur drivetrain and either a 12 mm thru-axle or a 10 mm open rear dropout
  (not for 5 mm-slot front forks, track ends with chain tugs, or internal-gear hubs). Modelled in PRINT LAYOUT
  (all axes vertical, parts side by side); in use the axis is the wheel axle (horizontal). Extra hardware for
  QR mode: 1 x M5 x 45 socket-head screw (x 50 if the dropout is thicker than 9 mm) + 1 x M5 nut (the bike's
  own skewer nut is also M5 and works). Nothing keys the screw to the hub: hold it with the hex key.
Risks: (1) thru-axle mode: tightening the axle with no hub in the frame squeezes the stays - thread it in
  finger-snug only (the roller needs no clamping); you notice the dropouts moving in. (2) QR mode: the
  single-sided clamp is held by friction only (chain pull points along the slot opening) and can creep
  out if the knob is loose or the boss is not seated at the closed end - the roller sags, the chain rubs the
  stay. (3) The smooth roller does not index the chain: with the derailleur far from
  the groove (big sprocket, or the very smallest one, which lies outboard of the groove) the chain runs at an
  angle and climbs a flange - line the upper pulley up with the groove.
  (4) Printed bore on a steel axle: elephant foot / PETG stringing can make the bore tight - ream with the
  axle itself; visible on the first fit. (5) Not a drivetrain part: never ride or load the cranks with it.
Accept:
  - Roller slides onto the 12 mm thru-axle by hand and spins freely with a finger flick.
  - Roller spins freely on the hub spindle with the M5 screw hand-tight (about 0.6 mm end play).
  - Washer boss drops into the 10 mm dropout slot; with the knob hand-tight the unit does not move when
    pulled down with ~5 kg by hand.
  - With the derailleur's upper pulley lined up with the groove, 20 crank turns forward: chain stays in the
    groove and clears the chainstay; in thru-axle mode the rim does not touch the frame or hanger.
  - No cracks or whitening after wiping with chain degreaser.
"""

from build123d import *

from cadlib import *

# Modelled in print layout (see docstring): every part stands on z=0 with its axis vertical.
META = dict(
    material="PETG",
    quality="standard",
    standing=False,
    loads=[],
    force=[],                     # see docstring "Hand check": plate layout breaks the beam estimate
    print_orientation=(0, 0, 0),  # as modelled: all bores vertical, flanges on the bed, zero supports
    supports="off",
    brim="auto",
)

# --- Standards (MEASURED) ---
AXLE_D = 12.0                                   # rear thru-axle
SLOT_W = 10.0                                   # open rear dropout slot / QR axle
SCREW_HOLE_D = obj("m5-screw")["clear_hole"]    # 5.5
CHAIN_W_MAX = 7.3                               # 8-speed chain, the widest derailleur chain

# --- Fits ---
BORE_CLEAR = 0.5        # roller bore over the steel thru-axle (diametral)
SPINDLE_CLEAR = 0.6     # roller bore over the printed spindle (diametral)
BOSS_CLEAR = 0.5        # washer boss in the dropout slot (diametral; locates only)
END_GAP = 0.6           # roller end play between hub flange and washer

# --- Roller ---
GROOVE_FLAT = 8.0       # > CHAIN_W_MAX
ROOT_D = 38.0
FLANGE_D = 46.0
RIM_T = 1.6
FLANK = (FLANGE_D - ROOT_D) / 2                 # 45 deg flanks: axial run = radial depth
ROLLER_W = GROOVE_FLAT + 2 * FLANK + 2 * RIM_T  # 19.2
END_BOSS_D = 20.0       # hub end-cap size: the only face that may touch the dropout in thru-axle mode
END_BOSS_H = 2.0

# --- Hub (QR mode) ---
HUB_FLANGE_D = 22.0
HUB_FLANGE_T = 3.0
SPINDLE_D = AXLE_D + BORE_CLEAR - SPINDLE_CLEAR  # 11.9
SPINDLE_L = ROLLER_W + END_BOSS_H + END_GAP
ROOT_C = 0.3            # relief chamfer at the spindle root (smaller than the roller bore chamfer)

# --- Dropout washer ---
WASHER_D = 20.0         # hub locknut face size
WASHER_T = 2.0
BOSS_D = SLOT_W - BOSS_CLEAR                    # 9.5
BOSS_H = 2.5

# --- Knob ---
KNOB_D = 24.0
KNOB_H = 9.0
NUT_DEPTH = 4.8         # M5 nut (DIN 934 4.0 / ISO 4032 4.7) sits flush; floor below it = 4.2
FLUTES = 6
FLUTE_R = 3.0

EDGE_C = 0.4            # bed-edge chamfer (elephant foot)
GAP = 4.0               # spacing between parts on the plate


def turned(*pts) -> Part:
    """Revolve a closed (radius, z) profile about Z."""
    return revolve(Plane.XZ * Polygon(*pts, align=None), Axis.Z, 360)


def roller() -> Part:
    rb, rr, rf, w, c = (AXLE_D + BORE_CLEAR) / 2, ROOT_D / 2, FLANGE_D / 2, ROLLER_W, EDGE_C
    re, top = END_BOSS_D / 2, ROLLER_W + END_BOSS_H
    return turned(
        (rb + c, 0), (rf - c, 0), (rf, c), (rf, RIM_T),
        (rr, RIM_T + FLANK), (rr, w - RIM_T - FLANK),
        (rf, w - RIM_T), (rf, w - c), (rf - c, w),
        (re, w), (re, top - c), (re - c, top),
        (rb + c, top), (rb, top - c), (rb, c),
    )


def hub() -> Part:
    rh, rf, rs, c = SCREW_HOLE_D / 2, HUB_FLANGE_D / 2, SPINDLE_D / 2, EDGE_C
    top = HUB_FLANGE_T + SPINDLE_L
    return turned(
        (rh + c, 0), (rf - c, 0), (rf, c), (rf, HUB_FLANGE_T),
        (rs + ROOT_C, HUB_FLANGE_T), (rs, HUB_FLANGE_T + ROOT_C),
        (rs, top - c), (rs - c, top), (rh, top), (rh, c),
    )


def dropout_washer() -> Part:
    rh, rw, rb, c = SCREW_HOLE_D / 2, WASHER_D / 2, BOSS_D / 2, EDGE_C
    top = WASHER_T + BOSS_H
    return turned(
        (rh + c, 0), (rw - c, 0), (rw, c), (rw, WASHER_T),
        (rb, WASHER_T), (rb, top - ROOT_C), (rb - ROOT_C, top), (rh, top), (rh, c),
    )


def knob() -> Part:
    rh, rk, c = SCREW_HOLE_D / 2, KNOB_D / 2, EDGE_C
    body = turned(
        (rh + c, 0), (rk - c, 0), (rk, c), (rk, KNOB_H - 1.0), (rk - 1.0, KNOB_H),
        (rh, KNOB_H), (rh, c),
    )
    for loc in PolarLocations(rk + FLUTE_R / 2, FLUTES):
        body -= loc * Cylinder(FLUTE_R, KNOB_H, align=ON_BED)
    body -= Pos(0, 0, KNOB_H) * nut_trap("M5", NUT_DEPTH)
    return body


def build() -> list:
    x_hub = FLANGE_D / 2 + GAP + HUB_FLANGE_D / 2                 # 36
    x_washer = x_hub + HUB_FLANGE_D / 2 + GAP + WASHER_D / 2
    x_knob = x_washer + WASHER_D / 2 + GAP + KNOB_D / 2
    return [
        roller(),
        Pos(x_hub, 0, 0) * hub(),
        Pos(x_washer, 0, 0) * dropout_washer(),
        Pos(x_knob, 0, 0) * knob(),
    ]
