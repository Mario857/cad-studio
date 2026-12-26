"""The preview sheet: small, four views, and holes that are really open show as holes."""

import numpy as np
import trimesh
from build123d import Box, Cylinder, Pos, export_stl
from PIL import Image

from cadstudio import preview


def mesh_of(shape, tmp_path):
    export_stl(shape, str(tmp_path / "m.stl"))
    return trimesh.load_mesh(tmp_path / "m.stl")


def test_hole_and_faces_drawn_exactly(tmp_path):
    plate = Box(40, 40, 4) - Pos(10, 5, 0) * Cylinder(4, 10)
    picture = preview.draw(mesh_of(plate, tmp_path), 90, -90)  # from the top: X right, Y up
    scale, middle = preview.FILL * preview.PANEL / 40, preview.PANEL / 2
    white = (picture == 255).all(axis=2)
    assert white[int(middle - 5 * scale), int(middle + 10 * scale)]  # through the hole
    assert not white[int(middle + 5 * scale), int(middle - 10 * scale)]
    covered = (~white).sum() / scale**2
    assert abs(covered - (1600 - np.pi * 16)) < 25


def test_sheet_is_small_and_marks_print_pose(tmp_path, monkeypatch):
    drawn = []
    original = preview.draw
    monkeypatch.setattr(preview, "draw", lambda mesh, *view: drawn.append((mesh, view)) or original(mesh, *view))
    mesh = mesh_of(Box(30, 20, 50), tmp_path)
    target = tmp_path / "part" / "out" / "preview.png"
    target.parent.mkdir(parents=True)
    assert preview.render(mesh, mesh.copy(), target) == target
    assert max(Image.open(target).size) <= 900 and target.stat().st_size < 100_000
    assert len(drawn) == 4 and all(m is mesh for m, _ in drawn)
    turned = mesh.copy()
    turned.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    drawn.clear()
    preview.render(mesh, turned, target)
    assert [m is turned for m, _ in drawn] == [False, False, False, True]
