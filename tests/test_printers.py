"""Printer selection, filament choice per printer, file names and plate placement."""

import json
import subprocess
from types import SimpleNamespace

import pytest
import trimesh

from cadstudio import calibrate, config, profiles, slicer

AZURE = "AzureFilm ABS PLUS @BBL H2C 0.4 nozzle"
needs_slicer = pytest.mark.skipif(config.slicer_install() is None, reason="needs Bambu Studio profiles")


@pytest.fixture(autouse=True)
def default_printer(monkeypatch):
    monkeypatch.delenv("CAD_PRINTER", raising=False)
    config.use_printer(None)
    yield
    config.use_printer(None)


@pytest.fixture
def fake_profiles(tmp_path, monkeypatch):
    """A profiles folder where the P1S shares the X1C preset and names say nothing about it."""
    machine = "Bambu Lab P1S 0.4 nozzle"

    def add(kind, name, **values):
        (tmp_path / kind).mkdir(exist_ok=True)
        (tmp_path / kind / f"{name}.json").write_text(json.dumps({"name": name, "instantiation": "true", **values}))

    add("filament", "Generic ABS", compatible_printers=[machine], filament_type=["ABS"])
    add("filament", "Bambu ABS @BBL P1S", compatible_printers=["Bambu Lab P1S 0.8 nozzle"], filament_type=["ABS"])
    add("filament", "Bambu ABS @BBL X1C", compatible_printers=["Bambu Lab X1 Carbon 0.4 nozzle", machine], filament_type=["ABS"])
    add("filament", "Generic PETG", compatible_printers=[machine], filament_type=["PETG"])
    add("filament", AZURE, compatible_printers=["Bambu Lab H2C 0.4 nozzle"], filament_type=["ABS"])
    add("process", "Mine @H2C", compatible_printers=["Bambu Lab H2C 0.4 nozzle"], wall_loops="5", outer_wall_speed=["1"])
    monkeypatch.setattr(profiles, "system_dir", lambda: tmp_path)
    monkeypatch.setattr(profiles, "user_index", lambda kind: {})
    return tmp_path


def test_default_is_the_h2c():
    cfg = config.settings()
    assert (cfg["printer"]["id"], cfg["printer"]["machine"]) == ("h2c", "Bambu Lab H2C 0.4 nozzle")
    assert (cfg["printer"]["bed_x_mm"], cfg["printer"]["bed_y_mm"], cfg["printer"]["bed_z_mm"]) == (300, 320, 320)
    assert cfg["qualities"]["strong"] == "0.20mm Standard @BBL H2C"
    assert cfg["materials"]["PETG"]["filament"] == "Bambu PETG HF @BBL H2C" and cfg["materials"]["PETG"]["density"] == 1.25
    assert {"slicer", "defaults", "quality_overrides", "audit", "cost"} <= set(cfg)


def test_switching_printers_after_settings_was_read(monkeypatch):
    config.settings()
    config.use_printer("a1-mini")
    assert config.printer_cfg()["bed_x_mm"] == 180 and config.audit_cfg()["fail_wall_mm"] == 0.6
    config.use_printer(None)
    monkeypatch.setenv("CAD_PRINTER", "p1s")
    assert config.printer_cfg()["id"] == "p1s"


def test_unknown_printer_lists_the_known_ones(monkeypatch):
    with pytest.raises(SystemExit, match="'ender'.*a1-mini.*h2c.*p1s"):
        config.use_printer("ender")
    monkeypatch.setenv("CAD_PRINTER", "ender")
    with pytest.raises(SystemExit, match="ender"):
        config.settings()


def test_filaments_file_wins_and_typos_are_refused(tmp_path, monkeypatch):
    assert config.settings()["materials"]["ABS"]["filament"] == AZURE
    monkeypatch.setattr(config, "FILAMENTS_FILE", tmp_path / "filaments.toml")
    for text in ('[h2c]\nABSS = "x"\n', '[h2x]\nABS = "x"\n'):
        (tmp_path / "filaments.toml").write_text(text)
        with pytest.raises(SystemExit, match="ABSS|h2x"):
            config._load.__wrapped__("h2c")


def test_family_preset_is_found_by_compatible_printers(fake_profiles):
    config.use_printer("p1s")
    assert profiles.resolve_material("ABS") == ("ABS", "Bambu ABS @BBL X1C")
    assert profiles.resolve_material("PETG") == ("PETG", "Generic PETG")
    with pytest.raises(profiles.PresetError, match="no TPU preset for Bambu Lab P1S"):
        profiles.resolve_material("TPU")


def test_named_preset_falls_back_on_another_printer(fake_profiles):
    meta = {"material": AZURE, "quality": "Mine @H2C"}
    assert profiles.resolve_material(AZURE) == (AZURE, AZURE) and profiles.replaced_presets(meta) == []
    config.use_printer("p1s")
    assert profiles.resolve_material(AZURE)[1] == "Bambu ABS @BBL X1C"
    assert profiles.resolve_quality("Mine @H2C")[1:] == ("0.20mm Standard @BBL X1C", {"wall_loops": "5"})
    notes = profiles.replaced_presets(meta)
    assert len(notes) == 2 and "ABS used" in notes[0] and "walls" in notes[1]


@needs_slicer
@pytest.mark.parametrize("printer", config.printers())
def test_configured_presets_exist_and_fit(printer):
    config.use_printer(printer)
    cfg = config.settings()
    machine = cfg["printer"]["machine"]
    profiles.flatten("machine", machine)
    for name in cfg["qualities"].values():
        assert profiles.compatible(profiles.flatten("process", name), machine), name
    for family, entry in cfg["materials"].items():
        if printer == "a1-mini" and entry.get("enclosure"):
            continue  # Bambu ships none
        name = profiles.resolve_material(family)[1]
        assert profiles.compatible(profiles.flatten("filament", name), machine), name


def test_enclosure_check():
    assert slicer.enclosure_check("ABS") is None
    config.use_printer("a1")
    assert slicer.enclosure_check("ABS").status == "WARN" and slicer.enclosure_check(AZURE).status == "WARN"
    assert slicer.enclosure_check("PETG") is None


def test_print_file_names():
    assert config.print_file("home/wall-hook") == "wall-hook.3mf"
    config.use_printer("p1s")
    assert config.print_file("wall-hook") == "wall-hook.p1s.3mf"


def plan_for(*size, offset=(0, 0), brim=False):
    mesh = trimesh.creation.box(size)
    mesh.apply_translation([*offset, size[2] / 2])
    return SimpleNamespace(mesh=mesh, supports=False, brim=brim)


def test_plate_that_fits_is_centred_and_not_arranged():
    mesh, arrange = slicer.place(plan_for(200, 300, 2, offset=(40, 13)), copies=1)
    assert arrange == slicer.KEEP_PLACE and mesh.bounds.tolist() == [[75, 10, 0], [275, 310, 2]]
    assert slicer.place(plan_for(310, 200, 2), copies=1)[1] == slicer.ARRANGE  # fits only when turned
    assert slicer.place(plan_for(300, 200, 2, brim=True), copies=1)[1] == slicer.ARRANGE
    assert slicer.place(plan_for(20, 20, 2), copies=2)[1] == slicer.ARRANGE


META = {"material": "PLA", "quality": "standard", "copies": 1}


def test_missing_slicer_fails_and_removes_the_old_plate(tmp_path, monkeypatch):
    monkeypatch.setattr(slicer, "ensure_installed", lambda: None)
    (tmp_path / "hook.3mf").write_text("old")
    check = slicer.slice_model("home/hook", META, plan_for(10, 10, 2), tmp_path, tmp_path)
    assert check.status == "FAIL" and not (tmp_path / "hook.3mf").exists()


def test_failed_slice_with_category_name_outside_the_repo(tmp_path, monkeypatch):
    """`home/hook` used to crash on the STL path, a log outside the repo on relative_to()."""
    monkeypatch.setattr(slicer, "ensure_installed", lambda: SimpleNamespace(binary="bambu", profiles=tmp_path))
    monkeypatch.setattr(slicer, "build_presets", lambda *_: ("m", "p", "f", "label"))
    monkeypatch.setattr(slicer, "CACHE_DIR", tmp_path)
    monkeypatch.setattr(slicer.subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a, 1, "", "error: boom"))
    check = slicer.slice_model("home/hook", META, plan_for(10, 10, 2), tmp_path, tmp_path)
    assert check.status == "FAIL" and "boom" in check.summary


def test_short_plate_is_not_published(tmp_path, monkeypatch):
    """Fewer objects than copies: FAIL, and no .3mf in out/ that looks like the full order."""
    work, out = tmp_path / "work", tmp_path / "out"
    work.mkdir(), out.mkdir()
    monkeypatch.setattr(slicer, "ensure_installed", lambda: SimpleNamespace(binary="bambu", profiles=tmp_path))
    monkeypatch.setattr(slicer, "build_presets", lambda *_: ("m", "p", "f", "label"))
    monkeypatch.setattr(slicer, "CACHE_DIR", tmp_path)
    holds = []

    def fake_slicer(command, **_):
        (work / "hook.3mf").write_text("plate")
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(slicer.subprocess, "run", fake_slicer)
    monkeypatch.setattr(slicer, "parse_slice_info", lambda _path: {"seconds": 600, "grams": 5.0, "warnings": [], "objects": holds[0]})
    holds[:] = [2]
    check = slicer.slice_model("home/hook", {**META, "copies": 3}, plan_for(10, 10, 2), work, out)
    assert check.status == "FAIL" and "3 copies" in check.summary and not (out / "hook.3mf").exists()
    holds[:] = [3]
    check = slicer.slice_model("home/hook", {**META, "copies": 3}, plan_for(10, 10, 2), work, out)
    assert check.status == "OK" and (out / "hook.3mf").read_text() == "plate"


def test_calibration_is_per_printer_with_fallback(tmp_path, monkeypatch):
    path = tmp_path / "calibration.toml"
    monkeypatch.setenv("CAD_CALIBRATION_FILE", str(path))
    data = calibrate.record({"PLA": {"hole_offset": 0.1}}, "p1s/PLA", hole=0.05)
    calibrate.write_calibration(data, path)
    assert data["PLA"]["hole_offset"] == 0.1 and data["p1s/PLA"]["hole_offset"] == 0.15
    from cadlib import fit

    assert calibrate.offset_key("PLA") == "PLA"  # h2c has no table of its own
    config.use_printer("p1s")
    fit.set_material(calibrate.offset_key("PLA"))
    try:
        assert fit.hole_d(5.0) == pytest.approx(5.35)
    finally:
        fit.set_material(None)


def test_profile_sync_keeps_presets_of_every_configured_printer():
    models = profiles.printer_models()
    assert all(f"Bambu Lab {m} nozzle".startswith(models) for m in ("H2C 0.6", "X1 Carbon 0.4", "A1 mini 0.4"))
    assert not "Bambu Lab H2D 0.4 nozzle".startswith(models)
