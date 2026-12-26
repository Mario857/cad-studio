"""Mesh loading, bed poses, floating pieces, mid-air starts and the tolerance sweep."""
import pytest
import trimesh
from build123d import Align, Box, Cone, Cylinder, Pos, Sphere, export_stl, fillet

from cadstudio import gravity
from cadstudio.gravity import plan_print
from cadstudio.mesh_check import integrity, load_mesh
from cadstudio.sweep import sweep_check

UP = (Align.CENTER, Align.CENTER, Align.MIN)


def mesh_of(shape, tmp_path):
    path = tmp_path / "part.stl"
    export_stl(shape, str(path), tolerance=0.01, angular_tolerance=0.15)
    return load_mesh(path)


def plan(mesh, orientation=(0, 0, 0), supports="auto", brim="auto", unsupported=None):
    result, checks = plan_print(mesh, dict(print_orientation=orientation, supports=supports, brim=brim, unsupported=unsupported))
    return result, {c.name: c for c in checks}


def box(size, at):
    return trimesh.creation.box(size, trimesh.transformations.translation_matrix(at))


@pytest.mark.parametrize("shape", [
    Sphere(10),
    Sphere(10) & Pos(0, 0, 10) * Box(40, 40, 20),
    Cone(10, 0, 20),
    fillet(Box(20, 20, 20).edges(), 3),
], ids=["sphere", "dome", "cone", "fillet-all"])
def test_pole_triangles_do_not_open_the_mesh(shape, tmp_path):
    check = integrity(mesh_of(shape, tmp_path), True)
    assert check.status == "OK", check.summary


def test_real_hole_still_fails(tmp_path):
    mesh = mesh_of(Box(10, 10, 10), tmp_path)
    mesh.update_faces([False] + [True] * (len(mesh.faces) - 1))
    assert integrity(mesh, True).status == "FAIL"


def test_sliver_fails_and_is_named():
    check = integrity(trimesh.util.concatenate([box((20, 20, 20), (0, 0, 0)), box((.5, .5, .5), (20, 0, 0))]), True)
    assert check.status == "FAIL" and check.facts["slivers"] == 1 and "sliver" in check.summary


FLOATER = [box((60, 60, 5), (0, 0, 2.5)), box((30, 30, 5), (0, 0, 40))]


def test_floating_piece_fails_with_automatic_supports():
    result, checks = plan(trimesh.util.concatenate(FLOATER))
    assert result.supports and checks["support"].status == "FAIL", checks["support"].summary


def test_floating_piece_with_requested_supports_is_a_warning():
    assert plan(trimesh.util.concatenate(FLOATER), supports="on")[1]["support"].status == "WARN"


def test_sealed_cavity_does_not_float():
    void = box((10, 10, 10), (0, 0, 15))
    void.invert()
    check = plan(trimesh.util.concatenate([box((30, 30, 30), (0, 0, 15)), void]), supports="off")[1]["support"]
    assert "float" not in check.summary and check.status != "FAIL", check.summary


def test_auto_pose_keeps_all_parts_of_a_set_on_the_bed(tmp_path):
    # Upside down is cheaper in support area, but the short part would hang in the air.
    cap = Cylinder(4, 20, align=UP) + Pos(0, 0, 20) * Cylinder(20, 5, align=UP)
    parts = [cap, Pos(60, 0, 0) * Cylinder(10, 5, align=UP)]
    mesh = trimesh.util.concatenate([mesh_of(part, tmp_path) for part in parts])
    result, _ = plan(mesh, orientation="auto")
    assert result.chosen.floating == 0, result.chosen


def hanging_peg():
    post, arm = Box(15, 15, 40, align=UP), Pos(20, 0, 40) * Box(55, 15, 8, align=UP)
    return post + arm + Pos(40, 0, 25) * Cylinder(3, 15, align=UP)


def test_peg_starting_in_mid_air(tmp_path):
    mesh = mesh_of(hanging_peg(), tmp_path)
    starts = gravity.midair_starts(plan(mesh)[0].mesh)
    assert len(starts) == 1 and starts[0][2] == pytest.approx(25, abs=0.01)
    off = plan(mesh, supports="off")[1]["support"]
    assert off.status == "WARN" and "mid-air" in off.summary
    assert "mid-air" not in plan(mesh, supports="on")[1]["support"].summary


def test_holes_pockets_and_wall_bosses_are_not_mid_air_starts(tmp_path):
    from build123d import Rot

    part = Box(40, 20, 40, align=UP) - Pos(0, 0, 25) * Rot(90, 0, 0) * Cylinder(5, 30)
    part -= Pos(12, 0, 30) * Cylinder(3, 10, align=UP)
    part += Pos(0, -11, 10) * Rot(90, 0, 0) * Cylinder(4, 4)
    assert gravity.midair_starts(mesh_of(part, tmp_path)) == []


def leaning(top_y):
    """A 20 mm cube carrying a big slab whose centre is shifted by `top_y`."""
    return Box(20, 20, 20, align=UP) + Pos(0, top_y, 20) * Box(20, 60, 60, align=UP)


def test_auto_pose_avoids_a_tipping_pose():
    tipping = gravity.Orientation("tip", None, 0, 0, 25, 200, 3, True)
    stable = gravity.Orientation("flat", None, 30, 40, 25, 30, 40, True)
    assert gravity.score(stable) < gravity.score(tipping)
    touching = gravity.Orientation("point", None, 0, 0, 0, 100, 20, True)
    assert gravity.score(stable) < gravity.score(touching)


def test_pose_that_falls_over_fails(tmp_path):
    check = plan(mesh_of(leaning(14), tmp_path), supports="off", brim="off", unsupported="test")[1]["support"]
    assert check.status == "FAIL" and "falls over" in check.summary


def test_supports_can_hold_a_tipping_pose(tmp_path):
    check = plan(mesh_of(leaning(14), tmp_path), supports="on")[1]["support"]
    assert check.status == "WARN" and "held only by supports" in check.summary


def test_part_on_its_tip_fails_even_with_a_brim(tmp_path):
    check = plan(mesh_of(Cone(0, 10, 20), tmp_path), supports="off", brim="on")[1]["support"]
    assert check.status == "FAIL" and "point/edge" in check.summary


def test_thin_plate_on_edge_only_warns(tmp_path):
    check = plan(mesh_of(Box(60, 6, 80, align=UP), tmp_path), brim="off")[1]["support"]
    assert check.status == "WARN" and "tips at 4 deg" in check.summary


def test_build_volume_message_names_the_selected_printer(tmp_path, monkeypatch):
    monkeypatch.setattr(gravity, "printer_cfg", lambda: dict(machine="Tiny One", bed_x_mm=50, bed_y_mm=50, bed_z_mm=50))
    orient = plan(mesh_of(Box(60, 60, 60), tmp_path))[1]["orient"]
    assert orient.status == "FAIL" and "Tiny One" in orient.summary and "H2C" not in orient.summary


SWEPT = '''from build123d import *
from cadlib import *
import cadlib.fit

META = dict(material="PETG", quality="standard"{meta})
GAP = 0.25


def build():
    {check}
    return [Box(20, 20, 10, align=ON_BED), Pos(20 + GAP, 0, 0) * Box(20, 20, 10, align=ON_BED)]
'''


def swept(models_dir, name, meta="", check="pass"):
    folder = models_dir / "ref" / name
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "model.py").write_text(SWEPT.format(meta=meta, check=check))
    return sweep_check(name)


def test_sweep_reports_a_fit_that_breaks(models_dir):
    result = swept(models_dir, "sweep-fuse")
    assert result.status == "WARN" and "GAP=0.15: fit WARN" in result.summary, result.summary


def test_sweep_uses_the_model_material(models_dir):
    from cadlib.fit import set_material

    set_material(None)
    result = swept(models_dir, "sweep-material", check='assert cadlib.fit._material == "PETG"')
    assert "build error" not in result.summary, result.summary


def bridge():
    return Box(45, 40, 25, align=UP) - Box(35, 40, 20, align=UP)  # its underside hangs over the bed


def test_supports_off_is_overruled_unless_a_reason_is_given(tmp_path):
    mesh = mesh_of(bridge(), tmp_path)
    result, checks = plan(mesh, supports="off")
    assert result.supports and result.plate_only and "overruled" in checks["support"].summary and "inside" not in checks
    result, checks = plan(mesh, supports="off", unsupported="35 mm bridge test")
    assert not result.supports and "35 mm bridge test" in checks["support"].summary


def test_supports_do_not_silently_fill_the_inside(tmp_path):
    hollow = mesh_of(Box(45, 40, 25, align=UP) - Pos(0, 0, 3) * Box(35, 30, 17, align=UP), tmp_path)
    result, checks = plan(hollow, supports="off")
    assert result.plate_only and checks["inside"].status == "WARN"  # blocks "ready": somebody has to decide
    assert plan(hollow, supports="plate")[0].plate_only and "inside" not in plan(hollow, supports="plate")[1]
    assert not plan(hollow, supports="on")[0].plate_only


def test_part_without_overhangs_needs_no_supports():
    for wanted in ("auto", "plate", "off"):
        assert not plan(box((30, 30, 30), (0, 0, 15)), supports=wanted)[0].supports
