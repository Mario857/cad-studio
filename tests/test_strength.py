from types import SimpleNamespace

import numpy as np
import trimesh

from cadstudio.strength import material_strength, strength_check, worst_section


def test_cantilever_matches_beam_theory():
    length, b, h, force = 100.0, 10.0, 5.0, 10.0
    mesh = trimesh.creation.box(extents=(length, b, h))
    mesh.apply_translation((length / 2, 0, 0))  # root at x=0, tip at x=L
    peak, axis, _ = worst_section(mesh, np.array([length, 0.0, 0.0]), force, np.array([0.0, 0.0, -1.0]))
    expected = 6 * force * length / (b * h ** 2)
    assert abs(peak - expected) / expected < 0.25, (peak, expected)
    assert abs(axis[0]) > 0.99


def hook_mesh():
    """Upright 40x8x80 plate (y -8..0) with an arm 10 wide, 6 high, 50 long at z 40 (+Y)."""
    plate = trimesh.creation.box(extents=(40, 8, 80), transform=trimesh.transformations.translation_matrix((0, -4, 40)))
    arm = trimesh.creation.box(extents=(10, 51, 6), transform=trimesh.transformations.translation_matrix((0, 24.5, 40)))
    return trimesh.boolean.union([plate, arm]) if trimesh.boolean.engines_available else trimesh.util.concatenate([plate, arm])


def check(mesh, rotation=None, **load):
    transform = np.eye(4) if rotation is None else rotation
    plan = SimpleNamespace(chosen=SimpleNamespace(transform=transform))
    return strength_check(mesh, dict(material="PLA", loads=[], force=[load]), plan)


def test_declared_root_matches_hand_calculation():
    force, reach = 20.0, 45.0
    result = check(hook_mesh(), at=(0, reach, 43), newtons=force, dir=(0, 0, -1), root=((0, 0.5, 40), (0, 1, 0)))
    expected = 6 * force * (reach - 0.5) / (10 * 6 ** 2)
    assert abs(result.facts["stress_mpa"] - expected) / expected < 0.02, (result.summary, expected)


def test_weak_root_fails_and_layers_matter():
    load = dict(at=(0, 45, 43), newtons=50, dir=(0, 0, -1), root=((0, 0.5, 40), (0, 1, 0)))
    flat = check(hook_mesh(), **load)
    standing_on_arm = check(hook_mesh(), rotation=trimesh.transformations.rotation_matrix(np.pi / 2, (1, 0, 0)), **load)
    assert standing_on_arm.status == "FAIL"  # layers across the arm: half the strength
    assert standing_on_arm.facts["safety_factor"] < flat.facts["safety_factor"]


def test_root_in_thin_air_fails():
    result = check(hook_mesh(), at=(0, 45, 43), newtons=5, root=((0, 20, 70), (0, 1, 0)))
    assert result.status == "FAIL" and "no material" in result.summary


def test_guess_never_fails():
    assert check(hook_mesh(), at=(0, 45, 43), newtons=5000, dir=(0, 0, -1)).status == "WARN"


def test_user_presets_use_their_own_material():
    assert material_strength("AzureFilm ABS PLUS @BBL H2C 0.4 nozzle")[:2] == material_strength("ABS")[:2]
    assert material_strength("Hyperspeed PETG")[:2] == material_strength("PETG")[:2]
    assert "no strength data" in material_strength("Eryone PA12-GF @BBL H2C 0.4 nozzle")[2]
