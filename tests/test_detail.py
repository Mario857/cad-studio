"""./cad detail: recipe handling and the checks run here; real Blender runs are opt-in (CAD_TEST_BLENDER=1)."""
import json
import os

import numpy as np
import pytest
import trimesh

import cadstudio.config as config
from cadstudio import detail as D

MODEL = '''"""cup: test part."""
from build123d import *
from cadlib import *
META = dict(material="PLA", supports="off", probes=[dict(kind="hole", a=(0, 0, -1), b=(0, 0, 4), d=6, what="drain")])
def cup():
    return (extrude(RectangleRounded(60, 40, 8), 40) - Pos(0, 0, 3) * extrude(RectangleRounded(54, 34, 5), 40)
            - Pos(0, 0, -1) * Cylinder(4, 10, align=ON_BED))
def build():
    return cup()
'''
WALL = '''LOOKS = ["woven"]
def parts(m):
    return [dict(name="cup", solid=m.cup(), wall=dict(l=60, w=40, r=8, h=40, z=(2, 37), thick=3))]
'''
SCULPT = '''LOOKS = ["egg"]
def parts(m):
    from build123d import Cylinder, Pos
    from cadlib import ON_BED
    return [dict(name="cup", solid=m.cup(), sculpt=dict(box=((-32, -32, 0), (32, 32, 52)), voxel=1.0), loops=-1,
                 cut=[Pos(0, 0, -1) * Cylinder(4, 10, align=ON_BED)])]
def sculpt(k):
    body = k.stand(k.ellipsoid((0, 0, 22), (30, 30, 28)), up_to=20)
    DIMPLE
    return k.hollow(body, wall=3)
'''


@pytest.fixture
def cup(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "MODELS_DIR", tmp_path)
    folder = tmp_path / "home" / "cup"
    folder.mkdir(parents=True)
    (folder / "model.py").write_text(MODEL)
    (folder / "detail.py").write_text(WALL)
    return folder


def test_wall_spec_round_and_polygon():
    wall = D.wall_spec(dict(d=90, grow=10, h=100, sides=20, z=(2, 96), thick=2.6))
    assert (wall["l"], wall["w"], wall["r"]) == (90, 90, 45)
    assert wall["sag"] == pytest.approx(55 * (1 - np.cos(np.pi / 20)))
    assert D.wall_spec(dict(l=60, w=40, r=8, h=40, z=(2, 37), thick=3))["sag"] == 0


@pytest.mark.parametrize("wall", [dict(d=90, h=100, thick=2), dict(l=60, w=40, r=25, h=40, z=(2, 37), thick=3),
                                  dict(d=90, h=100, z=(2, 4), thick=2)], ids=["no-band", "radius", "low-band"])
def test_impossible_wall_is_refused(wall):
    with pytest.raises(D.DetailError):
        D.wall_spec(wall)


def test_only_the_band_may_change():
    wall = D.wall_spec(dict(l=60, w=40, r=8, h=40, z=(2, 37), thick=3))
    corner = 22 + 8 * np.cos(np.pi / 4), 12 + 8 * np.sin(np.pi / 4)
    points = np.array([(30, 0, 20), (0, -20, 20), (*corner, 20), (30, 0, 39), (27, 0, 20), (0, 0, 3)], dtype=float)
    assert D.on_wall(points, wall).tolist() == [True, True, True, False, False, False]


def test_holes_check_finds_a_breakthrough():
    ring = trimesh.creation.annulus(5, 10, 10)
    disc = trimesh.creation.cylinder(10, 10)
    pieces = [dict(name="a", solid=disc)]
    assert D.holes_check(pieces, {"a": disc}).status == "OK"
    assert D.holes_check(pieces, {"a": ring}).status == "FAIL"
    assert D.holes_check([dict(name="a", solid=disc, loops=1)], {"a": ring}).status == "OK"


def test_sculpt_without_protection_fails():
    piece = dict(name="a", solid=trimesh.creation.box((1, 1, 1)), sculpt=dict(box=None), add=[], cut=[])
    assert D.keep_check([piece], {"a": piece["solid"]}, {}, None).status == "FAIL"


def test_missing_and_broken_recipes(cup):
    (cup / "detail.py").write_text("LOOKS = []\n")
    with pytest.raises(D.DetailError, match="needs LOOKS"):
        D.load_recipe("cup")
    (cup / "detail.py").unlink()
    with pytest.raises(D.DetailError, match="no detail.py"):
        D.load_recipe("cup")
    assert D.stale_check("cup") is None


def test_check_warns_when_the_model_moved_on(cup):
    (cup / "out").mkdir()
    (cup / "out" / "detail-woven.json").write_text(json.dumps({"source": D.source_hash("cup")}))
    assert D.stale_check("cup") is None
    (cup / "model.py").write_text(MODEL.replace("60, 40", "62, 40"))
    assert "woven" in D.stale_check("cup").summary


blender = pytest.mark.skipif(not os.environ.get("CAD_TEST_BLENDER"), reason="set CAD_TEST_BLENDER=1 to run Blender")


@blender
def test_texture_leaves_the_rest_alone(cup):
    report = D.detail("cup", do_slice=False)[0]
    checks = {c.name: c for c in report.checks}
    assert report.verdict == "PASS", report.terminal()
    assert checks["keep"].facts["cup"]["moved_mm"] < 0.01 and checks["keep"].facts["cup"]["added_cm3"] > 2
    assert checks["probe"].status == checks["holes"].status == "OK"
    assert (cup / "out" / "detail.png").exists() and not (cup / "out" / "cup.3mf").exists()


@blender
@pytest.mark.parametrize("dimple, verdict", [("", "PASS"), ("body = k.carve(body, k.ellipsoid((30, 0, 22), (2, 4, 4)))", "PASS"),
                                             ("LATE", "FAIL")], ids=["plain", "dimple", "breaks-through"])
def test_sculpt(cup, dimple, verdict):
    recipe = SCULPT.replace("DIMPLE", "pass" if dimple in ("", "LATE") else dimple)
    if dimple == "LATE":  # carved after hollowing: goes through the wall
        recipe = recipe.replace("return k.hollow(body, wall=3)",
                                "return k.carve(k.hollow(body, wall=3), k.ellipsoid((30, 0, 22), (8, 4, 4)))")
    (cup / "detail.py").write_text(recipe)
    report = D.detail("cup", do_slice=False, do_picture=False)[0]
    assert report.verdict == verdict, report.terminal()
    if verdict == "FAIL":
        assert "holes FAIL" in report.open_items()
