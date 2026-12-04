"""aa-to-c-battery-adapter: sleeve that lets an AA cell (e.g. a rechargeable) run a C-cell device. Prints as a pair.

Function: a plain open-ended tube. The AA cell slides into the bore and the sleeve fills the C-cell bay so the
  cell stays centred on the device contacts. Both ends are open and the sleeve is SHORTER than the AA body, so
  the device spring/contacts press on the cell, never on plastic: even if a wide spring or leaf catches the
  sleeve rim it only pushes the loose sleeve along the cell to the + wall, where the cell still stands
  >= 4.2 mm (49.2 - 45.0) proud at the - end, so the contact lands on the cell.
  Symmetric end-for-end: no polarity, cannot be inserted the wrong way round.
Environment: indoors / camping lantern, torch, radio, toy; dry; can sit in a warm car or shed -> PETG
  (docs/materials.md "indoor, tougher, mild heat"; plain PLA would creep/soften in a hot car). No food contact.
Loads: none worth modelling. The contact spring (~5 N) acts on the cell, not on the sleeve; the sleeve only
  centres the cell radially. No force=/loads= declared for that reason.
Mechanism: loose slide fit, no retention (the device bay holds cell + sleeve together).

Dimensions:
  AA cell diameter 13.5-14.5, length 49.2-50.5 incl. nub (nub >= 1.0)   MEASURED (IEC 60086 R6; cadlib `aa-battery`)
  C cell diameter 24.9-26.2, length 48.6-50.0                           MEASURED (IEC 60086 R14 standard)
  Sleeve outer diameter 25.5 (middle of the C band)                     derived from MEASURED
  Bore 15.3 nominal = AA max 14.5 + 2 x 0.40 loose clearance            derived from MEASURED
    (modelled 15.5 via hole_d(): vertical holes print ~0.2 small). Loose on purpose: NiMH rechargeables
    sit at the top of the AA band and centring within 1 mm is plenty for a 5.5 mm nub.
  Sleeve length 45.0 (>= 3.2 shorter than the shortest AA body 48.2)    derived from MEASURED
  End chamfers 0.8 outer / 0.6 bore (lead-in + elephant-foot relief)    design choice, not mating
Every mating dimension above is an IEC standard value; nothing is guessed.

Assumptions:
  - The device bay follows the C standard (accepts cells up to 26.2 dia). Bays moulded for one specific brand of
    undersized cell could be tighter; OD is one parameter (SLEEVE_OD).
  - The AA nub (<= 5.5 dia) reaches the device's + contact. True for every bay that accepts a C nub (<= 7.5 dia),
    except bays whose + contact is recessed deeper than 1 mm behind a narrow guard.
  - AA is 0-1.9 mm longer than a C cell; the device spring absorbs it (long series stacks of 4+ get tight).

Risks:
  - Your device's bay was not checked: the standard says a C bay takes 26.2 dia, but a bay with a + contact
    recessed > 1 mm, or a twin-prong - contact that straddles a 14.5 cell, will not work. Found at Accept 3/4;
    cost of finding out is this one 17 g print.
  - Cell and sleeve are loose by design: the cell slides out when handled outside the device and the sleeve
    can rattle a few mm along the cell inside it (harmless). Swollen / out-of-spec cells (> 15 dia) will not
    enter: do not force them.
  - Lower capacity: an AA holds ~1/3 of a C cell and sags sooner under high current (big torches, motors):
    device works but runs short or dims early. Found in the first use.
  - Bore printed undersize (elephant foot, PETG strings) -> cell sticks; found at Accept 1 before it goes
    in a device. Fix: BORE_CLEAR +0.1. Trim any brim flash at the bore; the 0.8 end chamfer keeps outer brim
    remnants inside the 25.5 envelope.

Accept:
  1. A standard AA cell drops through the bore under its own weight (or a light push) from either end.
  2. With the cell centred, bare cell shows at both ends (cell pokes out >= 1 mm each side).
  3. Sleeve + cell drops into a C-cell bay without force and falls out when the device is tipped over.
  4. Device switches on and stays on (no flicker) when shaken firmly in all directions for 10 s.
  5. Calipers: outer diameter 25.3-25.8 mm, length 44.8-45.2 mm.
"""

from build123d import *

from cadlib import *

# Coordinates = in-use orientation, Z up, mm. Sleeve axis = Z (prints standing on one end, as modelled).
META = dict(
    material="PETG",           # mild heat (car / shed), tougher than PLA
    quality="standard",
    standing=False,            # lives inside a battery bay
    loads=[],                  # spring force acts on the cell, not the sleeve
    force=[],
    print_orientation=(0, 0, 0),  # on end: round bore and round OD stay round, zero supports
    supports="off",
    brim="auto",
    # build() returns the pair as two placed parts (C-cell devices almost always take 2 or more).
)

# Parameters
AA_D_MAX = obj("aa-battery")["d"]    # 14.5 MEASURED (IEC 60086 R6 max)
AA_BODY_MIN = 49.2 - 1.0             # MEASURED shortest AA (49.2) minus tallest-case nub allowance -> body 48.2
C_D_MIN = 24.9                       # MEASURED (IEC 60086 R14)
C_D_MAX = 26.2                       # MEASURED (IEC 60086 R14)

BORE_CLEAR = 0.40                    # = FIT["loose"]: radial clearance on a max-size AA
SLEEVE_OD = 25.5                     # inside the C band 24.9-26.2
SLEEVE_L = 45.0                      # shorter than AA body so the cell always protrudes
OUTER_CHAMFER = 0.8
BORE_CHAMFER = 0.6
PAIR_PITCH = SLEEVE_OD + 10.0        # centre distance of the two sleeves on the plate (10 mm apart)


def build() -> list[Part]:
    bore_d = hole_d(AA_D_MAX + 2 * BORE_CLEAR)
    assert C_D_MIN <= SLEEVE_OD <= C_D_MAX - 0.3, "sleeve OD must sit inside the C-cell band with print margin"
    assert SLEEVE_L <= AA_BODY_MIN - 2.0, "sleeve must be clearly shorter than the AA body"

    ro, ri = SLEEVE_OD / 2, bore_d / 2
    co, ci, h = OUTER_CHAMFER, BORE_CHAMFER, SLEEVE_L
    profile = Polygon(
        (ri + ci, 0), (ro - co, 0), (ro, co), (ro, h - co),
        (ro - co, h), (ri + ci, h), (ri, h - ci), (ri, ci),
        align=None,
    )
    sleeve = revolve(Plane.XZ * profile, Axis.Z, 360)
    return [Pos(-PAIR_PITCH / 2, 0, 0) * sleeve, Pos(PAIR_PITCH / 2, 0, 0) * sleeve]
