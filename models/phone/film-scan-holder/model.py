"""film-scan-holder: 2-part stage + mask that holds a 35 mm film strip flat for phone/camera scanning.

Function: digitise 35 mm (135) negatives and slides-in-strips with a phone or camera. The STAGE stands on a
  tablet/phone showing a white screen (the backlight) and lifts the film 20 mm above it so the pixel grid is out
  of focus. The film lies across an open slot and rests only on its perforated margins. The MASK (lid) goes
  on top: two chamfered ribs fence the film edges and key into grooves in the stage, a 36.6 x 24.6 window
  shows one frame, everything else (perforations, neighbouring frames) is masked.
  Load: mask ribs-up on the table, lay the strip between the ribs, put the stage on upside down, flip the pair.
  Advance: ease the mask up ~0.5 mm (the 1.2 mm ribs stay in their grooves), pull the strip, let go.
  Why print: passes (a) + (b) - a carrier fitted to the ISO 1007 film standard; bought camera-scanning holders
  cost about USD 50-90 (VALOI 360 35 mm holder 49.99, VALOI easy120 35 mm holder 89.99, looked up 2026-12-14)
  against well under 1 EUR of filament.
Environment: indoors, dry, room temperature (a screen at full brightness stays < 45 C); no load, no food.
Material: PLA-MATTE (docs/materials.md "indoor, light duty"); matte = least stray reflection. Print it in
  BLACK or another dark colour - a white or glossy part scatters light onto the film and flattens contrast.
Loads: none (mask weight ~10 g + two optional rubber bands, < 2 N).
Mechanism: gravity/rubber-band sandwich; mask located by rib-in-blind-groove (no snap, no thread).

Dimensions:
  film width 35.0 (ISO 1007, 135 film)                    MEASURED (standard)
  frame 36 x 24, frame pitch 38.0 (8 perforations)        MEASURED (standard)
  clear band between the perforation rows 25.4            MEASURED (standard: perforations 2.01-4.80 from edge)
  film thickness ~0.14                                    MEASURED (standard, non-critical: rib is 1.2 tall)
  channel between ribs 35.4 (film + FILM_CLEAR 0.4)       derived
  window 36.6 x 24.6 (frame + 0.3 border all round)       derived: stays inside the 25.4 band at nominal
  open slot under the film 25 wide (25.8 at the chamfered film face; image 24)  derived
  mask relief 25.4 wide x 0.4 deep over the image zone, full length: the mask presses on the
    perforated margins only, so neither part touches the image area               derived
  standoff above the screen 20                            design choice (non-mating)
  rib 1.6 x 1.2 (0.4 lead-in chamfer) in groove 2.1 x 1.6, RIB_CLEAR 0.25/side, 0.5 per end;
    groove mouth has the 0.4 bed chamfer (elephant foot)   printed-to-printed fit, both parts in this job
  stage 88 x 52 x 20, mask 88 x 56 x 2.4 (mask overhangs 2 mm per side as the finger grip)
  No guessed mating dimensions. Rubber bands (any ~60 mm office band) are optional and non-critical.

Assumptions:
  - Film is in cut strips or uncut rolls of standard 135 film; mounted 50 x 50 slides are NOT held.
  - Backlight is any flat white screen or LED panel at least 90 x 55 mm; camera/phone is held or on a stand above.
  - build() returns the two parts in PRINT layout (side by side), not in use positions: the stage prints
    upside down (film deck on the bed, walls up), the mask prints film side up (ribs on top). Zero supports.
    So META mates/assembly cannot be used; the seated fit was checked by boolean instead (0 mm3 overlap seated,
    first contact at 0.25 mm sideways and 0.5 mm lengthwise) and with --sweep (+-0.1 mm, no worse).
  - Dark filament is loaded; colour is not something the slicer profile can enforce.
  - WARN support ("needs support", supports off) is accepted: it is the roofs of the two rib grooves,
    2.1 mm wide bridges 1.6 mm above the bed (rule: bridges <= 15 mm), and the 41.8 deg V-notch flanks.
  - standing=False: the stage is 52 wide x 20 high and is held with one hand while the strip is pulled.

Risks:
  - Strongly curled film still bows in the unsupported 25 mm image zone -> soft corners. Seen as uneven grain
    sharpness corner to corner; cure: rubber bands in the notches, or flatten the strip under a book first.
  - Light or glossy filament -> flare and low contrast (seen at once as a grey veil in the scan).
  - Bare white screen around the 88 x 52 stage glares into the lens -> cover the rest of the screen with dark
    card, or show a white rectangle on black. The V-notch ends are open; no hood is included.
  - Worst-case play (film 0.2 + mask 0.25) can show a 0.1 mm sliver of perforation or crop 0.15 mm of image
    on one long side -> nudge the mask; if it persists, reduce RIB_CLEAR / FILM_CLEAR by 0.05.
  - Dragging film under band pressure scuffs the perforated margins -> always ease the mask up to advance.
  - Grooves print tight (elephant foot, sagging 2 mm roof) -> mask rocks or binds; scrape the groove once.
  - Dust on the deck transfers to the film margins; wipe before use.
  - The stage slides on glass when the strip is pulled: hold it. Band notches in the feet keep it from rocking.

Accept:
  1. With the mask ribs-up, a 35 mm strip drops between the ribs with visible but < 0.6 mm sideways play; in
     the closed holder it pulls through freely with the mask eased up about 0.5 mm.
  2. Mask seats flat (no rocking) with ribs in the grooves and cannot slide lengthwise more than 1.2 mm.
  3. One whole frame with a hairline border is visible in the window; no perforation shows; neighbours covered.
  4. Nothing but the perforated margins touches plastic: from the end through the V notch (stage side) and
     against the light under the mask relief (mask side).
  5. A photo of a frame over a white tablet screen at full brightness shows no pixel grid or moire at 100 %.
"""

from build123d import *

from cadlib import *

# build() returns the parts in print layout (see Assumptions), so the orientation is fixed, not "auto".
META = dict(
    material="PLA-MATTE",
    quality="standard",
    standing=False,
    loads=[],
    force=[],
    print_orientation=(0, 0, 0),
    supports="off",
    unsupported="2.1 mm wide rib grooves",
    brim="auto",
)

# --- 135 film (ISO 1007) ---
FILM_W = 35.0          # MEASURED (standard)
FRAME_L = 36.0         # MEASURED (standard)
FRAME_W = 24.0         # MEASURED (standard)
PERF_BAND_W = 25.4     # MEASURED (standard): clear width between the two perforation rows
FILM_CLEAR = 0.4       # total sideways play of the film between the ribs

# --- stage (stands on the light source) ---
STAGE_L = 88.0
STAGE_W = 52.0
STAGE_H = 20.0         # film plane above the screen
DECK_T = 3.0
WALL_T = 2.0
SLOT_W = FRAME_W + 1.0     # open slot under the image area
NOTCH_D = 14.0         # depth of the V notch in the end walls (41.8 deg overhang when printed)
BAND_W = 4.0           # rubber-band notches in the wall feet
BAND_D = 1.2
BAND_X = 34.0

# --- mask (lid) ---
LID_L = 88.0
LID_W = 56.0
LID_T = 2.4
LID_CORNER_R = 2.0
WINDOW_L = FRAME_L + 0.6
WINDOW_W = FRAME_W + 0.6
RELIEF_W = PERF_BAND_W     # image zone of the mask never touches the film
RELIEF_D = 0.4
BAND_NOTCH_R = 2.5

# --- rib / groove key ---
RIB_W = 1.6
RIB_H = 1.2
RIB_L = 70.0
RIB_LEAD = 0.4         # lead-in chamfer on the film-side tip of each rib
RIB_CLEAR = 0.25       # per side, rib in groove
RIB_END_CLEAR = 0.5    # per end
GROOVE_D = 1.6

BED_CHAMFER = 0.4
PART_GAP = 8.0         # spacing between the two parts on the bed

CHANNEL_W = FILM_W + FILM_CLEAR
RIB_Y = CHANNEL_W / 2 + RIB_W / 2


def stage() -> Part:
    """Print orientation: film deck on the bed (z=0), walls up. Flip over to use."""
    body = Box(STAGE_L, STAGE_W, DECK_T, align=ON_BED)
    for s in (-1, 1):
        body += Pos(0, s * (STAGE_W - WALL_T) / 2, 0) * Box(STAGE_L, WALL_T, STAGE_H, align=ON_BED)
        body += Pos(s * (STAGE_L - WALL_T) / 2, 0, 0) * Box(WALL_T, STAGE_W, STAGE_H, align=ON_BED)
    # open slot under the image area, full length
    body -= Pos(0, 0, -1) * Box(STAGE_L + 2, SLOT_W, DECK_T + 1, align=ON_BED)
    # V notch through both end walls so the film bridges them without touching
    h = SLOT_W / 2
    vee = Polygon((-h, -1), (h, -1), (h, 0), (0, NOTCH_D), (-h, 0), align=None)
    body -= extrude(Plane.YZ * vee, amount=STAGE_L, both=True)
    for s in (-1, 1):
        # blind grooves in the film deck for the mask ribs
        body -= Pos(0, s * RIB_Y, -1) * Box(
            RIB_L + 2 * RIB_END_CLEAR, RIB_W + 2 * RIB_CLEAR, GROOVE_D + 1, align=ON_BED
        )
    body = chamfer(body.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    for s in (-1, 1):
        # rubber-band notches in the wall feet
        body -= Pos(s * BAND_X, 0, STAGE_H - BAND_D) * Box(BAND_W, STAGE_W + 2, BAND_D + 1, align=ON_BED)
    return body


def _rib(s: int) -> Part:
    """Rib on the mask, base at z=0; lead-in chamfer on the film-side (inner) top edge."""
    y_in, y_out = s * CHANNEL_W / 2, s * (CHANNEL_W / 2 + RIB_W)
    prof = Polygon(
        (y_in, 0), (y_out, 0), (y_out, RIB_H), (y_in + s * RIB_LEAD, RIB_H), (y_in, RIB_H - RIB_LEAD),
        align=None,
    )
    return extrude(Plane.YZ * prof, amount=RIB_L / 2, both=True)


def lid() -> Part:
    """Print orientation: camera face on the bed, film side (ribs) up. Flip over to use."""
    plate = Box(LID_L, LID_W, LID_T, align=ON_BED)
    plate = fillet(plate.edges().filter_by(Axis.Z), LID_CORNER_R)
    plate -= Pos(0, 0, -1) * Box(WINDOW_L, WINDOW_W, LID_T + 2, align=ON_BED)
    for sx in (-1, 1):
        for sy in (-1, 1):
            plate -= Pos(sx * BAND_X, sy * LID_W / 2, -1) * Cylinder(BAND_NOTCH_R, LID_T + 2, align=ON_BED)
    plate = chamfer(plate.edges().group_by(Axis.Z)[0], BED_CHAMFER)
    plate -= Pos(0, 0, LID_T - RELIEF_D) * Box(LID_L + 2, RELIEF_W, RELIEF_D + 1, align=ON_BED)
    for s in (-1, 1):
        plate += Pos(0, 0, LID_T) * _rib(s)
    return plate


def build() -> list:
    return [stage(), Pos(0, STAGE_W / 2 + LID_W / 2 + PART_GAP, 0) * lid()]
