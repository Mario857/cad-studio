"""Subtractions that remove nothing are reported, and build() selects the material before the model runs."""

import pytest
from build123d import Compound, Shape

from cadlib import fit
from cadstudio import __main__ as cli
from cadstudio import build as build_module
from cadstudio import calibrate, sweep
from cadstudio import config
from cadstudio.build import BuildError, build, material_in_source

HEAD = '"""t"""\nfrom build123d import *\nfrom cadlib import *\nMETA = dict(material="PLA")\n\ndef build():\n'
PLATE = "    part = Box(40, 20, 4, align=ON_BED)\n"


@pytest.fixture
def run(tmp_path, monkeypatch):
    """run(body) builds a throwaway model whose build() has that body; line 7 is the first line after PLATE."""
    monkeypatch.setattr(config, "MODELS_DIR", tmp_path)
    monkeypatch.setenv("CAD_CALIBRATION_FILE", str(tmp_path / "calibration.toml"))

    def go(body, head=HEAD + PLATE, tail="    return part\n"):
        folder = tmp_path / "misc" / "thing"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "model.py").write_text(head + "".join(f"    {line}\n" for line in body.splitlines()) + tail)
        return build("misc/thing")

    yield go
    fit.set_material(None)


def test_clean_model_has_no_notes(run):
    result = run("part -= Pos(0, 0, 4) * bolt_hole('M4', 5)\npart = part - Pos(10, 0, -1) * Cylinder(2, 9, align=ON_BED)")
    assert result.cut_notes == []


def test_clockwise_polygon_goes_the_other_way(run):
    result = run("part -= extrude(Plane.XY.offset(-1) * Polygon((0, 0), (0, 9), (5, 9), align=None), 6)")
    (note,) = result.cut_notes
    assert note.startswith("line 8 `part -= extrude(")
    assert "removes nothing" in note and "(-Z side)" in note
    assert "6 mm further +Z it would cut: extrude went the other way? (clockwise points flip it)" in note
    fixed = run("part -= extrude(Plane.XY.offset(-1) * Polygon((5, 9), (0, 9), (0, 0), align=None), 6)")
    assert fixed.cut_notes == [] and fixed.brep_volume_mm3 < result.brep_volume_mm3 - 80


def test_cutter_pointing_up_from_the_surface(run):
    (note,) = run("part -= at(0, 0, 4, rx=180) * bolt_hole('M4', 5, 'csk')").cut_notes
    assert "5 mm further -Z it would cut" in note and "extrude" not in note


def test_later_miss_explains_a_loop(run):
    """The first pass is off to the side as well; the reason is only visible on the next one."""
    (note,) = run("for x in (60, 0, 5):\n    part -= Pos(x, 0, 0) * extrude(Polygon((0, 0), (0, 5), (5, 5)), 4)").cut_notes
    assert "(3 of 3 cuts)" in note and "extrude went the other way?" in note


def test_loop_counts_the_passes_that_miss(run):
    (note,) = run("for x in (-10, 0, 10, 60):\n    part -= Pos(x, 0, 0) * Cylinder(1, 20)").cut_notes
    assert note.startswith("line 9 `part -= Pos(x, 0, 0) * Cylinder(1, 20)`: removes nothing (1 of 4 cuts)")


@pytest.mark.parametrize("cutters", ["[{}]", "({})", "(c for c in [{}])"])
def test_list_of_cutters_is_checked_one_by_one(run, cutters):
    items = "Pos(-10, 0, 0) * Cylinder(1, 20), Pos(60, 0, 0) * Cylinder(1, 20), Pos(9, 0, 0) * (Cylinder(3, 20) - Cylinder(2, 20))"
    result = run(f"part -= {cutters.format(items)}")
    (note,) = result.cut_notes
    assert "(1 of 3 cuts)" in note and "(+X side)" in note
    assert result.brep_volume_mm3 == pytest.approx(3200 - 3.14159 * 4 * (1 + 5), abs=0.1)


def test_operand_of_a_chain_is_named(run):
    (note,) = run("part = part - Cylinder(2, 20) - Pos(0, 0, 30) * Box(3, 3, 3) - Pos(9, 0) * Cylinder(2, 20)").cut_notes
    assert "Box(3, 3, 3)`" in note and "Pos(9, 0)" not in note


def test_optional_comment_silences(run):
    assert run("part -= Pos(60, 0, 0) * Box(1, 1, 1)  # cut: optional").cut_notes == []
    assert run("part -= Pos(60, 0, 0) * Box(\n    1, 1, 1,  # cut: optional\n)").cut_notes == []


def test_build123d_restored(run):
    before = Shape.__sub__, Compound.__sub__
    run("part -= Cylinder(2, 20)")
    assert (Shape.__sub__, Compound.__sub__) == before
    with pytest.raises(BuildError) as error:
        run("part -= Cylinder(2, 20)\nraise RuntimeError('x' * 5000 + chr(10) + 'more')")
    assert (Shape.__sub__, Compound.__sub__) == before
    assert len(str(error.value)) < 450 and "\n  model.py:9 raise RuntimeError" in str(error.value)


def test_output_files_use_the_slug(run):
    result = run("part -= Cylinder(2, 20)")  # built as misc/thing
    assert result.stl.name == "thing.stl" and result.step.exists() and result.stl.parent.name == "out"


SIZED = '"""t"""\nfrom cadlib import *\nfrom build123d import *\nD = hole_d(5)\nX = {}\nMETA = {}\n\ndef build():\n'


@pytest.mark.parametrize("name, meta, executions", [
    ("literal", 'dict(copies=1, material="PETG")', 1),
    ("dict literal", '{"material": "PETG"}', 1),
    ("computed", "dict(material=X)", 2),
])
def test_module_level_sizes_use_the_measured_offset(run, tmp_path, monkeypatch, name, meta, executions):
    (tmp_path / "calibration.toml").write_text('[PETG]\nhole_offset = 0.3\n')
    fit.set_material(None)
    seen = []
    original = build_module.execute
    monkeypatch.setattr(build_module, "execute", lambda *a: seen.append(1) or original(*a))
    result = run("return Cylinder(D / 2, 4)", head=SIZED.format('"PETG"', meta), tail="")
    assert result.shape.bounding_box().size.X == pytest.approx(5.5, abs=1e-3)
    assert len(seen) == executions
    (tmp_path / "calibration.toml").unlink()
    result = run("return Cylinder(D / 2, 4)", head=SIZED.format('"PETG"', meta), tail="")
    assert result.shape.bounding_box().size.X == pytest.approx(5.2, abs=1e-3)
    assert len(seen) == executions + 1  # nothing measured: never run twice


def width(result) -> float:
    return result.shape.bounding_box().size.X


def test_recorded_offset_reaches_build_and_sweep(run, tmp_path, monkeypatch):
    """./cad calibration writes `<printer>/<material>`; build and sweep used to look up `<material>` and found nothing."""
    petg = ("return Cylinder(D / 2, 4)", SIZED.format('"PETG"', 'dict(material="PETG")'), "")
    assert width(run(*petg)) == pytest.approx(5.2, abs=1e-3)
    monkeypatch.setattr("sys.argv", ["cad", "calibration", "PETG", "--hole-offset", "0.3"])
    assert cli.main() == 0
    assert list(calibrate.load_calibration(tmp_path / "calibration.toml")) == ["h2c/PETG"]
    assert width(run(*petg)) == pytest.approx(5.5, abs=1e-3)
    assert fit.hole_d(5.0) == pytest.approx(5.5)  # what ./cad probe and build() of this model see
    fit.set_material(None)  # the sweep selects the material itself, before the model runs (D is a module-level size)
    _mesh, variant = sweep.build_variant("misc/thing", tmp_path / "misc" / "thing" / "model.py", {})
    assert width(variant) == pytest.approx(5.5, abs=1e-3)
    assert width(run("return Cylinder(D / 2, 4)", SIZED.format('"PLA"', 'dict(material="PLA")'), "")) == pytest.approx(5.2, abs=1e-3)
    config.use_printer("p1s")  # another printer: nothing measured there
    try:
        assert width(run(*petg)) == pytest.approx(5.2, abs=1e-3)
    finally:
        config.use_printer(None)


def test_material_table_is_the_fallback_for_every_printer(run, tmp_path):
    (tmp_path / "calibration.toml").write_text('[PETG]\nhole_offset = 0.1\n\n["p1s/PETG"]\nhole_offset = 0.4\n')
    petg = ("return Cylinder(D / 2, 4)", SIZED.format('"PETG"', 'dict(material="PETG")'), "")
    assert width(run(*petg)) == pytest.approx(5.3, abs=1e-3)  # h2c has no table of its own
    config.use_printer("p1s")
    try:
        assert width(run(*petg)) == pytest.approx(5.6, abs=1e-3)
        _mesh, variant = sweep.build_variant("misc/thing", tmp_path / "misc" / "thing" / "model.py", {})
        assert width(variant) == pytest.approx(5.6, abs=1e-3)
    finally:
        config.use_printer(None)


def test_material_in_source():
    assert material_in_source('META = dict(material="PC")') == "PC"
    assert material_in_source("META = dict(copies=2)") is None
    assert material_in_source("def (") is None
