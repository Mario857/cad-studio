from types import SimpleNamespace

import pytest
from build123d import Align, Box, Cylinder, Pos, Rot

from cadlib import bolt_hole, insert_hole, screw_probes, teardrop_hole, wall_screw
from cadstudio.probe import ProbeError, needs_probe, parse, probe_check, run, screw_count

UPRIGHT = Pos(0, 4, 0) * Box(60, 8, 60, align=(Align.CENTER, Align.CENTER, Align.MIN))  # wall plate, y 0..8
SCREW = dict(kind="hole", a=(0, -1, 30), b=(0, 9, 30), d=4.0, what="wall screw")


def result(shape, probes):
    return SimpleNamespace(parts=[], shape=shape, meta={"probes": probes})


def test_screw_hole_through_upright_plate_passes():
    part = UPRIGHT - Pos(0, 8, 30) * Rot(-90, 0, 0) * bolt_hole("M4", 9, head="csk")
    assert probe_check(result(part, [SCREW]), "").status == "OK"


def test_unrotated_cutter_is_caught():
    """bolt_hole points down: without Rot it drills inside the plate instead of through it."""
    part = UPRIGHT - Pos(0, 4, 30) * bolt_hole("M4", 9, head="csk")
    assert probe_check(result(part, [SCREW]), "").status == "FAIL"


def test_cutter_that_misses_the_part_is_caught():
    assert probe_check(result(UPRIGHT - Pos(0, 4, 0) * bolt_hole("M4", 9), [SCREW]), "").status == "FAIL"


def test_missing_plate_is_not_an_open_hole():
    ok, detail = run([Pos(0, 40, 0) * Box(10, 10, 10)], SCREW)
    assert not ok and "no material around" in detail


def test_free_and_solid():
    assert run([UPRIGHT], dict(kind="solid", a=(0, 1, 30), b=(0, 7, 30), d=5))[0]
    assert not run([UPRIGHT], dict(kind="free", a=(0, 1, 30), b=(0, 7, 30), d=5))[0]
    assert run([UPRIGHT], dict(kind="free", a=(0, 9, 30), b=(0, 50, 30), d=5))[0]


def test_holes_without_probes_warn_plain_parts_skip():
    assert probe_check(result(UPRIGHT, []), "part -= bolt_hole('M4', 9)").status == "WARN"
    assert probe_check(result(UPRIGHT, []), "SCREW_HOLE_DIA = 4.3").status == "WARN"
    assert probe_check(result(UPRIGHT, []), '"""tray for screws"""').status == "SKIP"


def test_bad_probes_are_reported():
    with pytest.raises(ProbeError):
        parse("hole:0,0>1:4")
    assert probe_check(result(UPRIGHT, [dict(kind="hole", a=(0, 0, 0), d=4)]), "").status == "FAIL"
    assert probe_check(result(UPRIGHT, [{**SCREW, "part": 3}]), "").status == "FAIL"


@pytest.mark.parametrize("position, rotation, inward", [
    ((0, 0, 20), (0, 0, 0), (0, 0, -1)), ((0, 0, -20), (180, 0, 0), (0, 0, 1)),
    ((0, 20, 0), (-90, 0, 0), (0, -1, 0)), ((0, -20, 0), (90, 0, 0), (0, 1, 0)),
    ((20, 0, 0), (0, 90, 0), (-1, 0, 0)), ((-20, 0, 0), (0, -90, 0), (1, 0, 0)),
])
def test_cutter_rotations_documented_in_claude_md(position, rotation, inward):
    part = Box(40, 40, 40) - Pos(*position) * Rot(*rotation) * bolt_hole("M4", 10, head="csk")
    start = tuple(p - i for p, i in zip(position, inward))
    end = tuple(p + 9 * i for p, i in zip(position, inward))
    assert run([part], dict(kind="blind", a=start, b=end, d=4.0))[0]


@pytest.mark.parametrize("size", ["M2.5", "M3", "M4", "M5", "M6"])
@pytest.mark.parametrize("head", ["csk", "socket"])
def test_head_probe_from_design_skill(size, head):
    """The `free` probe in the design skill accepts a head recess on the room side and rejects one on the wall side."""
    screw = float(size[1:])
    plate = Pos(0, 6, 0) * Box(40, 12, 40)  # wall at y=0, room at y=12
    probe = dict(kind="free", a=(0, 11.5, 0), b=(0, 72, 0), d=1.5 * screw)
    right = plate - Pos(0, 12, 0) * Rot(-90, 0, 0) * bolt_hole(size, 13, head=head)
    wrong = plate - Rot(90, 0, 0) * bolt_hole(size, 13, head=head)
    assert run([right], probe)[0]
    assert not run([wrong], probe)[0]


@pytest.mark.parametrize("size", ["W3.5", "W4", "W4.5", "W5"])
def test_wood_screw_head_sits_flush(size):
    d, head = float(size[1:]), 2 * float(size[1:])
    plate = Box(40, 40, 8) - Pos(0, 0, 4) * bolt_hole(size, 9, head="csk")
    assert run([plate], dict(kind="hole", a=(0, 0, 5), b=(0, 0, -5), d=d))[0]
    assert run([plate], dict(kind="free", a=(0, 0, 4), b=(0, 0, 5), d=head))[0]
    assert run([plate], dict(kind="free", a=(0, 0, 3.75), b=(0, 0, 4), d=head))[0]
    with pytest.raises(ValueError):
        bolt_hole(size, 9, head="socket")


def test_long_probe_does_not_hide_a_thin_blockage():
    skin = Pos(0, 0, 0) * Box(20, 0.3, 20)
    ok, detail = run([skin], dict(kind="free", a=(0, -1, 0), b=(0, 200, 0), d=6))
    assert not ok and "near (0.0, 0.0, 0.0)" in detail


def test_other_probes_do_not_silence_missing_hole_probe():
    probes = [dict(kind="solid", a=(0, 1, 30), b=(0, 7, 30), d=5)]
    assert probe_check(result(UPRIGHT, probes), "x = bolt_hole('M4', 9)").status == "WARN"


PLATE = Box(40, 40, 10)  # z -5..5
DOWN = dict(kind="hole", a=(0, 0, 6), b=(0, 0, -6), d=4.0)


@pytest.mark.parametrize("part, says", [
    (Pos(2.1, 0, 0) * Box(4.2, 40, 10) - Cylinder(2.25, 20), "-X"),              # half hole on an edge
    (Pos(12.1, 0, 0) * Box(20, 40, 10), "-X"),                                 # in air, plate alongside
    (Box(40, 40, 10) - Pos(0, 10, 0) * Box(4.4, 24, 20), "+Y"),                # groove open to one side
    (Box(40, 40, 10) - Pos(0, 10, 0) * Box(4.0, 24, 20), "+Y"),                # same, no clearance at all
    (Box(40, 40, 10) - Cylinder(5, 20), "no material around"),                 # hole far too wide
])
def test_hole_needs_a_wall_on_every_side(part, says):
    ok, detail = run([part], DOWN)
    assert not ok and says in detail, detail


def test_half_walls_at_different_depths_are_not_a_hole():
    half = dict(align=(Align.MIN, Align.CENTER, Align.CENTER))
    part = Pos(0, 0, 4) * Box(20, 40, 2, **half) + Pos(0, 0, -20) * Rot(0, 0, 180) * Box(20, 40, 2, **half)
    ok, detail = run([part - Cylinder(2.25, 60)], {**DOWN, "b": (0, 0, -30)})
    assert not ok, detail


@pytest.mark.parametrize("hole", [4.0, 4.5, 4.8])
@pytest.mark.parametrize("thick", [0.8, 1.2, 10])
def test_real_hole_with_clearance_in_thin_plate_passes(hole, thick):
    ok, detail = run([Box(40, 40, thick) - Cylinder(hole / 2, 20)], DOWN)
    assert ok, detail


@pytest.mark.parametrize("tilt", [15, 30, 45])
def test_hole_across_a_slanted_thin_plate_passes(tilt):
    part = Rot(tilt, 0, 0) * Box(40, 40, 3) - Cylinder(2.25, 60)
    ok, detail = run([part], {**DOWN, "a": (0, 0, 15), "b": (0, 0, -15)})
    assert ok, detail


@pytest.mark.parametrize("d", [1.6, 3, 5, 8, 12, 20])
@pytest.mark.parametrize("along", ["X", "Y"])
def test_teardrop_and_saw_kerf_are_holes(d, along):
    block = Box(60, 60, 60) - teardrop_hole(1.1 * d, 80, along=along)
    a, b = ((-31, 0, 0), (31, 0, 0)) if along == "X" else ((0, -31, 0), (0, 31, 0))
    assert run([block], dict(kind="hole", a=a, b=b, d=d))[0]
    kerf = block - Pos(0, 0, -20) * (Box(80, d / 3, 40) if along == "X" else Box(d / 3, 80, 40))
    assert run([kerf], dict(kind="hole", a=a, b=b, d=d))[0]


def test_both_ends_must_be_outside():
    blind = PLATE - Pos(0, 0, 5) * bolt_hole("M4", 8, head=None)  # floor 2 mm
    ok, detail = run([blind], {**DOWN, "b": (0, 0, -2)})
    assert not ok and "ends inside" in detail and "(0.0, 0.0, -2.0)" in detail
    ok, detail = run([PLATE - Cylinder(2.25, 20)], {**DOWN, "a": (0, 0, 0)})
    assert not ok and "starts inside" in detail


def test_blind_hole_has_a_floor_or_shoulder():
    insert = Pos(0, 0, 5) * insert_hole("M4")
    probe = dict(kind="blind", a=(0, 0, 6), b=(0, 0, 0.5), d=5.0)
    assert run([PLATE - insert], probe)[0]
    assert run([PLATE - insert - Cylinder(1.8, 20)], probe)[0]  # shoulder: a screw goes on, the insert does not
    ok, detail = run([PLATE - Cylinder(2.8, 20)], {**probe, "b": (0, 0, -5)})
    assert not ok and "goes through" in detail
    assert not run([PLATE], probe)[0]


def test_slot_is_closed_at_both_ends():
    probe = {**DOWN, "kind": "slot"}
    slot = Box(4.4, 12, 20)
    assert run([PLATE - slot], probe)[0]
    assert run([PLATE - Pos(0, 4, 0) * slot], probe)[0]
    ok, detail = run([PLATE - slot], DOWN)
    assert not ok and "kind=slot" in detail
    assert not run([PLATE - Pos(0, 10, 0) * Box(4.4, 24, 20)], probe)[0]  # groove
    assert not run([PLATE - Box(16, 16, 20)], probe)[0]


@pytest.mark.parametrize("source, needed", [
    ("M4_SCREW_D = 4.5", True), ("SCREW_D: float = 4.5", True), ("BOLT_D : float = 4.5", True),
    ("# M5 bolt, nut on the far bolt end\npart -= teardrop_hole(5.3, 20)", True),
    ("# two wall screws, M4 screws\nHOLE_D = 4.5", True), ("# two wall screws, M4 screws\nHOLE_D: float = 4.5", True),
    ("HOLE_D = 6.0", False), ("part -= teardrop_hole(WATER_HOLE_D, 5)  # screw screw", False),
    ("# screw, screws\nHOLE_D = 5.0  # drain", False), ("SCREWS_NOTE", False),
])
def test_which_sources_need_a_hole_probe(source, needed):
    assert needs_probe(source) is needed


def test_fewer_probes_than_screws_is_reported():
    source = "XS = (-9, 9)\nfor x in XS:\n    for z in (1, 2):\n        p -= Pos(x, 0, z) * bolt_hole('M4', 9)\n"
    assert screw_count(source) == 4
    assert screw_count(source.replace("XS:", "range(n):")) == 2  # unknown loop: counts once
    assert screw_count("for s in (1, 2):\n  if s:\n    bolt_hole('M4', 9)") == 1
    part = UPRIGHT - Pos(0, 8, 30) * Rot(-90, 0, 0) * bolt_hole("M4", 9, head="csk")
    check = probe_check(result(part, [SCREW]), source)
    assert check.status == "WARN" and "1 of at least 4" in check.summary
    assert probe_check(result(part, [SCREW]), "p -= bolt_hole('M4', 9)").status == "OK"


WALL_SCREWS = """from cadlib import *
TOP = ("W4", (0, 8, 50), "-Y", 8)
LOW = ("W4", (0, 8, 10), "-Y", 8)
{meta}
def build():
    part = Box(60, 8, 60)
{cuts}
    return part
"""


def test_wall_screw_needs_a_probe():
    source = WALL_SCREWS.format(meta="META = dict()", cuts="    part -= wall_screw(*TOP)")
    assert needs_probe(source) and needs_probe("part -= wall_screw(*S)")
    check = probe_check(result(UPRIGHT, []), source)
    assert check.status == "WARN" and check.facts == {"missing": True}  # was SKIP: the documented screw was not seen
    assert probe_check(result(UPRIGHT, []), "part = Box(1, 2, 3)").status == "SKIP"


@pytest.mark.parametrize("cuts, count", [
    ("    part -= wall_screw(*TOP)", 1),
    ("    part -= wall_screw(*TOP) + wall_screw(*LOW)", 2),  # two screws, not the larger of two ones
    ("    part -= wall_screw(*TOP)\n    part = part - wall_screw(*LOW)", 2),
    ("    part -= wall_screw(*TOP)\n    other = other - wall_screw(*TOP)", 1),  # the same screw again
    ("    for s in (TOP, LOW):\n        part -= wall_screw(*s)", 2),
    ("    for s in SCREWS:\n        part -= wall_screw(*s)", 1),  # unknown list: lower bound
    ("    if WALL:\n        for s in (TOP, LOW):\n            part -= wall_screw(*s)", 2),
    ("    for s in (TOP, LOW):\n        if s:\n            part -= wall_screw(*s)", 1),
    ("    part -= wall_screw(*TOP) + wall_screw(*LOW)\n    part -= Pos(0, 0, 9) * bolt_hole('M5', 9)", 3),
    ("    part -= Pos(0, 0, 9) * bolt_hole('M5', 9)\n    part -= Pos(0, 0, 9) * bolt_hole('M8', 3)", 1),  # stepped hole
])
def test_every_wall_screw_is_a_screw(cuts, count):
    assert screw_count(WALL_SCREWS.format(meta="META = dict()", cuts=cuts)) == count


def test_two_wall_screws_need_two_hole_probes():
    source = WALL_SCREWS.format(meta="META = dict()", cuts="    part -= wall_screw(*TOP) + wall_screw(*LOW)")
    top, low = ("W4", (0, 0, 50), "+Y", 8), ("W4", (0, 0, 10), "+Y", 8)
    part = UPRIGHT - wall_screw(*top) - wall_screw(*low)
    one = probe_check(result(part, screw_probes(*top)), source)
    assert one.status == "WARN" and "1 of at least 2" in one.summary
    assert probe_check(result(part, screw_probes(*top) + screw_probes(*low)), source).status == "OK"


def test_one_probe_through_two_ears_counts_twice():
    ears = Pos(0, 0, 12) * Box(20, 20, 5) + Pos(0, 0, -12) * Box(20, 20, 5) - Cylinder(2.25, 60)
    source = "for z in (-12, 12):\n    p -= Pos(0, 0, z) * bolt_hole('M4', 9)"
    probe = {**DOWN, "a": (0, 0, 20), "b": (0, 0, -20)}
    assert probe_check(result(ears, [probe]), source).status == "OK"


def test_blind_accepts_a_wide_pocket_with_a_thin_floor():
    pocket = Box(50, 50, 12) - Pos(0, 0, 3) * Box(35, 35, 10)  # 4 mm floor would be easy; this leaves 4 - 2
    pocket -= Pos(0, 0, -5) * Box(35, 35, 2.0001)
    assert run([pocket], dict(kind="blind", a=(0, 0, 7), b=(0, 0, -1.9), d=30))[0]
