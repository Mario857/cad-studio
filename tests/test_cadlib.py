"""cadlib cutters: measured offsets reach every hole helper, and screws point the way they are driven."""

import pytest
from build123d import Align, Box, Pos

from cadlib import insert_hole, nut_trap, screw_probes, slot, teardrop_hole, wall_screw
from cadlib import fit
from cadlib.fasteners import INTO
from cadstudio import probe

DIRECTIONS = {"+X": (1, 0, 0), "-X": (-1, 0, 0), "+Y": (0, 1, 0), "-Y": (0, -1, 0), "+Z": (0, 0, 1), "-Z": (0, 0, -1)}
SURFACE = (12.0, -7.0, 20.0)
CUTTERS = {
    "teardrop": (lambda: teardrop_hole(5, 10), "X", 5.2),
    "slot": (lambda: slot(20, 5, 3), "Y", 5.2),
    "nut_trap": (lambda: nut_trap("M4"), "Y", 7.3),
    "insert_hole": (lambda: insert_hole("M4"), "X", 5.6 + 0.8),
}


@pytest.fixture
def calibration(tmp_path, monkeypatch):
    path = tmp_path / "calibration.toml"
    monkeypatch.setenv("CAD_CALIBRATION_FILE", str(path))
    yield path
    fit.set_material(None)


@pytest.mark.parametrize("name", CUTTERS)
def test_measured_offset_reaches_cutter(name, calibration):
    make, axis, width = CUTTERS[name]
    fit.set_material("PLA")
    assert getattr(make().bounding_box().size, axis) == pytest.approx(width, abs=1e-3)  # no file: as ever
    calibration.write_text("[PLA]\nhole_offset = 0.3\n")
    assert getattr(make().bounding_box().size, axis) == pytest.approx(width + 0.3, abs=1e-3)


def plate(into, thickness):
    """80 x 80 plate of `thickness` whose room-side face contains SURFACE."""
    direction = DIRECTIONS[into]
    size = [thickness if d else 80 for d in direction]
    centre = [p + d * thickness / 2 for p, d in zip(SURFACE, direction)]
    return Pos(*centre) * Box(*size, align=(Align.CENTER,) * 3)


@pytest.mark.parametrize("size, head", [("M4", "csk"), ("M3", "socket"), ("W4.5", "csk")])
@pytest.mark.parametrize("into", DIRECTIONS)
def test_wall_screw_every_direction(into, size, head):
    thickness = 6
    probes = screw_probes(size, SURFACE, into, thickness, what="top")
    solid = plate(into, thickness)
    part = solid - wall_screw(size, SURFACE, into, thickness, head)
    assert [p["kind"] for p in probes] == ["hole", "free", "free"]
    for p in probes:
        ok, detail = probe.run([part], p)
        assert ok, f"{p}: {detail}"
    assert not probe.run([solid], probes[0])[0]
    # turned round (head on the wall side), the head probe must notice
    opposite = ("-" if into[0] == "+" else "+") + into[1]
    far = tuple(p + d * thickness for p, d in zip(SURFACE, DIRECTIONS[into]))
    wrong = solid - wall_screw(size, far, opposite, thickness, head)
    assert probe.run([wrong], probes[0])[0] and not probe.run([wrong], probes[1])[0]


def test_screw_probe_values():
    hole, head, driver = screw_probes("W4.5", (10, 0, 30), "-Y", 5, what="left")
    assert hole == dict(kind="hole", a=(10, 1, 30), b=(10, -6, 30), d=4.5, what="left")
    assert head == dict(kind="free", a=(10, -0.5, 30), b=(10, 0, 30), d=6.75, what="left head")
    assert driver == dict(kind="free", a=(10, 0, 30), b=(10, 60, 30), d=12.0, what="left driver")


def test_wall_screw_rejects_bad_input():
    assert set(INTO) == set(DIRECTIONS)
    with pytest.raises(ValueError, match="direction the screw is driven"):
        wall_screw("M4", (0, 0, 0), "down", 4)
    with pytest.raises(ValueError, match="unknown fastener"):
        screw_probes("M99", (0, 0, 0), "-Z", 4)
