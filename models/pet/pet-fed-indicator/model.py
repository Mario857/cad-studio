"""pet-fed-indicator: print-in-place "FED?" board with AM / PM sliders (NO -> YES), one piece, no assembly.

Function: stops double feeding (or a skipped meal) in a household where several people feed the pet.
  Whoever feeds pushes that meal's slider from NO to YES; both go back to NO at the end of the day.
Environment: indoors, dry, room temperature, no food contact, no UV -> PLA (docs/materials.md "indoor" row).
  Mounted with double-sided foam tape on a wall / cupboard / fridge side, tracks horizontal.
Loads: finger push ~3 N along the track, a few cycles per day. No carried load -> no `force`/`loads`.
Mechanism: captured double-dovetail slider printed in place inside a through-slot. The slider foot is widest
  at z 1.8; the base closes in below it (back lip, 40 deg) and above it (front lip, 42 deg), so the slider
  cannot leave through the front or the back. Nothing to assemble, nothing to lose.

Dimensions (no external mating part; every size below is a free design choice or a repo rule):
  board 112 x 52 x 5, corner radius 3                 MEASURED (design choice, nothing mates with it)
  track slot 77 long; opening 11.6 at the back, 14.0 at z 1.8, 10.0 at the front  MEASURED (design choice)
  slider 28 long; foot 10.6 at the bed, 13.0 widest, grip 9.0 wide, 2.5 proud; travel 49  MEASURED (design)
  retention overlap: 1.4 total towards the back, 3.0 total towards the front  MEASURED (derived from the above)
  print-in-place gap 0.50 per side horizontal (0.37 normal to the sloped faces, ~0.55 = 2.7 layers vertical),
    0.9 at the bed layer                               MEASURED (design choice, above cadlib FIT["loose"] 0.40;
    internal printed-to-printed clearance, NOT yet validated by a print on this printer - see Risks 1)
  slider float: 0.55 up / 0.58 down (can stand 0.58 out of the back)  MEASURED (derived)
  as-printed end gap 1.0 between slider and slot end   MEASURED (design choice)
  lettering cap height 5.1, engraved 0.6               MEASURED (computed from label(size=7); rule >= 5 / 0.6)
  front lip land 1.0 (5 layers), overhangs 40-42 deg from vertical  MEASURED (design choice, rule <= 45 deg)
Assumptions: single colour (engraved text is read by shadow; rub a wax crayon / paint pen in for contrast).
  Mounted with tracks horizontal so gravity does not move the sliders. Foam mounting tape >= 1.0 mm thick
  on three lands: left label column (22 wide), top strip (12) and right margin (12); never across the slots.
  The tape thickness keeps the slider feet (which can stand 0.58 proud of the back) off the wall.
  Elephant-foot compensation is on in the process preset (Bambu default) and the plate is clean/level.
Risks: (1) sliders fuse to the base: most likely where the base front lip prints over the slider's sloped
  shoulder (0.37 normal gap under a 42 deg overhang, droop/seams), less likely at the bed (0.9 gap there).
  Found right after printing: they do not crack free with a firm thumb push along the track -> run a thin
  blade along the gap from the back, or reprint with GAP 0.6. (2) NO DETENT: only friction holds a slider,
  so a hard knock along the track could shift it and the board would then show the wrong state. Found with
  Accept (c). Keep it off slamming doors and portable bins; read the state by which end the slider is at.
  If (c) fails, log `tweak`: the next revision needs an end detent (flexure bump + notch). (3) tape thinner
  than 1 mm lets the slider foot rub the wall -> stiff once mounted; use thicker tape. (4) engraved
  single-colour text is marginal across a room -> fill with paint pen, or reprint with a colour change;
  slider position (left = NO, right = YES) stays unambiguous close up.
Accept: (a) both sliders crack free by thumb and travel the full 49 mm end to end without tools;
  (b) sliders cannot be pulled out of the front or pushed out of the back by hand;
  (c) board held vertical with tracks horizontal and rapped on the table edge-on: sliders stay at their end;
  (d) "FED? / NO / YES / AM / PM" readable at arm's length; (e) taped to the wall with 1 mm foam tape,
  sliders still move freely and a push at the YES end does not rock or peel the board.
"""

from build123d import *

from cadlib import *

# Coordinates = lying face-up on a table (also the print orientation), Z up, mm. X = slide direction.
META = dict(
    material="PLA",
    quality="standard",
    standing=False,                 # taped to a wall; lies flat when not mounted
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),    # print-in-place: must print exactly as modelled, back on the bed
    supports="off",                 # supports inside the gap would weld the sliders
    brim="off",                     # a brim would bridge the gap and weld the sliders
    assembly=True,                  # base + 2 captured sliders in their as-printed / in-use positions
    mates=[dict(a=0, b=1, clearance=(0.2, 0.6)), dict(a=0, b=2, clearance=(0.2, 0.6))],
)

# Parameters -----------------------------------------------------------------
BOARD_L = 112.0          # X
BOARD_W = 52.0           # Y
BOARD_T = 5.0            # Z
CORNER_R = 3.0
BED_CHAMFER = 0.4        # elephant-foot relief on every bed edge (base outline, slot lips, slider ends)

LABEL_COL = 22.0         # left column carrying FED? / AM / PM (tape land 1)
RIGHT_MARGIN = 12.0      # tape land 3 (the top strip above the AM track is tape land 2)
TRACK_X0 = -BOARD_L / 2 + LABEL_COL + 1.0   # slot start (x)
TRACK_LEN = BOARD_L - LABEL_COL - 1.0 - RIGHT_MARGIN   # 77
TRACK_Y = (7.0, -13.0)   # slot centre lines: AM, PM
SLOT_W_MAX = 14.0        # slot width at BACK_Z1 (widest)
BACK_LIP_X = 1.2         # per side: slot narrows by this towards the bed (retains the slider at the back)
BACK_Z1 = 1.8            # back taper runs z BED_CHAMFER..BACK_Z1 (40.6 deg from vertical)
SLOT_W_FRONT = 10.0      # slot width at the face (retains the slider at the front)
FRONT_Z1 = 4.0           # front taper runs z BACK_Z1..FRONT_Z1 (42.3 deg), 1.0 vertical land above

GAP = 0.50               # print-in-place clearance per side, horizontal (cadlib FIT["loose"] is 0.40)
END_GAP = 1.0            # as-printed distance slider end -> slot end (must not fuse)
SLIDER_L = 28.0
GRIP_H = 2.5             # slider grip height above the board face
GRIP_CHAMFER = 0.8

TEXT_SIZE = 7.0          # -> 5.1 mm cap height
TEXT_DEPTH = 0.6
TEXT_Y_SHIFT = -0.85     # label() glyphs sit 0.85 above their origin; shift to centre them
HEADER_Y = 20.0          # centre line of the FED? / NO / YES row


def _profile(inset, z_top, flare=0.0, z_bottom=0.0):
    """Double-dovetail cross-section in (y, z), widest at BACK_Z1. inset shrinks it per side (slider);
    flare widens the first BED_CHAMFER of height at the bed (slot cutter = chamfered base lips)."""
    h_bed = SLOT_W_MAX / 2 - BACK_LIP_X - inset
    h_max = SLOT_W_MAX / 2 - inset
    h_front = SLOT_W_FRONT / 2 - inset
    right = [(h_bed + flare, z_bottom)]
    if z_bottom < 0:
        right.append((h_bed + flare, 0.0))
    right += [(h_bed, BED_CHAMFER), (h_max, BACK_Z1), (h_front, FRONT_Z1), (h_front, z_top)]
    left = [(-y, z) for y, z in reversed(right)]
    return Polygon(*right, *left, align=None)


def _slot_cutter():
    prof = _profile(0.0, BOARD_T + 0.5, flare=BED_CHAMFER, z_bottom=-0.5)
    return extrude(Plane.YZ * prof, TRACK_LEN)


def _slider():
    prof = _profile(GAP, BOARD_T + GRIP_H)
    body = extrude(Plane.YZ * prof, SLIDER_L)
    body = chamfer(body.edges().group_by(Axis.Z)[0].filter_by(Axis.Y), BED_CHAMFER)   # bed edges at both ends
    body = chamfer(body.edges().group_by(Axis.Z)[-1], GRIP_CHAMFER)
    return body


def _engrave(text, x, y):
    return Pos(x, y + TEXT_Y_SHIFT, BOARD_T - TEXT_DEPTH) * label(text, size=TEXT_SIZE, depth=TEXT_DEPTH + 0.2)


def build():
    base = rounded_box(BOARD_L, BOARD_W, BOARD_T, radius=CORNER_R, bottom_chamfer=BED_CHAMFER)
    for y in TRACK_Y:
        base -= Pos(TRACK_X0, y, 0) * _slot_cutter()

    label_x = -BOARD_L / 2 + LABEL_COL / 2
    no_x = TRACK_X0 + SLIDER_L / 2 + END_GAP / 2
    yes_x = TRACK_X0 + TRACK_LEN - SLIDER_L / 2 - END_GAP / 2
    base -= _engrave("FED?", label_x, HEADER_Y)
    base -= _engrave("NO", no_x, HEADER_Y)
    base -= _engrave("YES", yes_x, HEADER_Y)
    base -= _engrave("AM", label_x, TRACK_Y[0])
    base -= _engrave("PM", label_x, TRACK_Y[1])

    # sliders printed at the NO end, END_GAP clear of the slot end
    sliders = [Pos(TRACK_X0 + END_GAP, y, 0) * _slider() for y in TRACK_Y]
    return [base, *sliders]
