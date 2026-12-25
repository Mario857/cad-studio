from types import SimpleNamespace

import pytest
from build123d import Align, Box, Pos, Rot

from cadlib import bolt_hole
from cadstudio.probe import ProbeError, parse, probe_check, run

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
    assert run([part], dict(kind="hole", a=start, b=end, d=4.0))[0]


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
    assert not run([skin], dict(kind="free", a=(0, -1, 0), b=(0, 200, 0), d=6))[0]


def test_other_probes_do_not_silence_missing_hole_probe():
    probes = [dict(kind="solid", a=(0, 1, 30), b=(0, 7, 30), d=5)]
    assert probe_check(result(UPRIGHT, probes), "x = bolt_hole('M4', 9)").status == "WARN"
