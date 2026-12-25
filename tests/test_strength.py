from types import SimpleNamespace

import numpy as np
import pytest
import trimesh

from cadstudio.strength import Force, material_strength, strength_check, worst_section


def test_cantilever_matches_beam_theory():
    length, b, h, force = 100.0, 10.0, 5.0, 10.0
    mesh = trimesh.creation.box(extents=(length, b, h))
    mesh.apply_translation((length / 2, 0, 0))  # root at x=0, tip at x=L
    peak, axis, _ = worst_section(mesh, Force(np.array([length, 0.0, 0.0]), np.array([0.0, 0.0, -force]), None, False))
    expected = 6 * force * length / (b * h ** 2)
    assert abs(peak - expected) / expected < 0.25, (peak, expected)
    assert abs(axis[0]) > 0.99


def hook_mesh():
    """Upright 40x8x80 plate (y -8..0) with an arm 10 wide, 6 high, 50 long at z 40 (+Y)."""
    plate = trimesh.creation.box(extents=(40, 8, 80), transform=trimesh.transformations.translation_matrix((0, -4, 40)))
    arm = trimesh.creation.box(extents=(10, 51, 6), transform=trimesh.transformations.translation_matrix((0, 24.5, 40)))
    return trimesh.boolean.union([plate, arm]) if trimesh.boolean.engines_available else trimesh.util.concatenate([plate, arm])


def check_meta(mesh, rotation=None, source="", **meta):
    transform = np.eye(4) if rotation is None else rotation
    plan = SimpleNamespace(chosen=SimpleNamespace(transform=transform))
    return strength_check(mesh, dict(material="PLA", **meta), plan, *([source] if source else []))


def check(mesh, rotation=None, **load):
    return check_meta(mesh, rotation, loads=[], force=[load])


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


ROOT = ((0, 0.5, 40), (0, 1, 0))
ARM_Z = 10 * 6 ** 2 / 6  # section modulus of the hook arm


def block(extents, at):
    return trimesh.creation.box(extents=extents, transform=trimesh.transformations.translation_matrix(at))


@pytest.mark.parametrize("force", [
    dict(newtons=20, dir=(0, 0, 0)), dict(newtons=20, dir=(0, float("nan"), 1)),
    dict(newtons=20, root=((0, 0.5, 40), (0, 0, 0)))])
def test_direction_without_a_direction_is_rejected(force):
    result = check(hook_mesh(), at=(0, 45, 43), **force)
    assert result.status == "FAIL" and "not a direction" in result.summary


def test_loads_on_one_root_add_up_and_opposite_ones_do_not():
    down = dict(at=(0, 45, 43), newtons=10, dir=(0, 0, -1), root=ROOT)
    one = check(hook_mesh(), **down).facts["stress_mpa"]
    flipped = {**down, "root": ((0, 0.5, 40), (0, -1, 0))}
    assert abs(check_meta(hook_mesh(), force=[down, flipped]).facts["stress_mpa"] - 2 * one) < 0.03
    # Up and down are two cases of use: they neither double nor cancel.
    assert abs(check_meta(hook_mesh(), force=[down, {**down, "dir": (0, 0, 1)}]).facts["stress_mpa"] - one) < 0.03
    # Sideways bends about the other axis: the corner takes both.
    side = check(hook_mesh(), **{**down, "dir": (1, 0, 0)}).facts["stress_mpa"]
    both = check_meta(hook_mesh(), force=[down, {**down, "dir": (1, 0, 0)}]).facts["stress_mpa"]
    assert abs(both - one - side) < 0.03
    guess = {k: v for k, v in down.items() if k != "root"}
    assert check_meta(hook_mesh(), force=[guess, guess]).facts == check(hook_mesh(), **guess).facts


def test_separate_block_does_not_reinforce():
    alone, loaded = block((60, 10, 5), (30, 0, 0)), dict(at=(60, 0, 2.5), newtons=10, dir=(0, 0, -1))
    pair = trimesh.util.concatenate([alone, block((60, 40, 20), (30, 30, 0))])
    assert check(pair, **loaded).facts == check(alone, **loaded).facts
    root = dict(root=((0.5, 0, 0), (1, 0, 0)))
    assert check(pair, **loaded, **root).facts == check(alone, **loaded, **root).facts


def test_internal_void_still_weakens():
    void = block((58, 8, 3), (30, 0, 0))
    void.invert()
    hollow = trimesh.util.concatenate([block((60, 10, 5), (30, 0, 0)), void])
    pair = trimesh.util.concatenate([hollow, block((60, 40, 20), (30, 60, 0))])
    load = dict(at=(60, 0, 2.5), newtons=10, dir=(0, 0, -1), root=((5, 0, 2), (1, 0, 0)))
    expected = 10 * 55 * 2.5 / ((10 * 5 ** 3 - 8 * 3 ** 3) / 12)
    assert abs(check(pair, **load).facts["stress_mpa"] - expected) < 0.02


@pytest.mark.parametrize("turn", [0, 37, 90, 180, 250])
@pytest.mark.parametrize("sign", [1, -1])
def test_l_section_matches_hand_calculation(turn, sign):
    """L 20x20x4, 100 long, 10 N down at the tip. By hand (parallel axes, both legs from the outer corner):
    A = 144, c = 6.44 on both axes, Ixx = Iyy = 5028 mm4, Ixy = -2844 mm4 (principal axes at 45 deg)."""
    corners = [(0, 0), (20, 0), (20, 4), (4, 4), (4, 20), (0, 20)]
    fan = [(0, i, i + 1) for i in range(1, 5)]
    sides = [t for i in range(6) for j in [(i + 1) % 6] for t in ((i, i + 6, j), (j, i + 6, j + 6))]
    mesh = trimesh.Trimesh([(x, *c) for x in (0, 100) for c in corners],
                           [t[::-1] for t in fan] + [tuple(v + 6 for v in t) for t in fan] + sides)
    mesh.fix_normals()
    assert abs(mesh.volume - 14400) < 1e-6
    moment = 10 * 99.0
    c = (80 * 10 + 64 * 2) / 144
    ixx = (20 * 4 ** 3 + 4 * 16 ** 3) / 12 + 80 * (2 - c) ** 2 + 64 * (12 - c) ** 2
    ixy = 80 * (10 - c) * (2 - c) + 64 * (2 - c) * (12 - c)
    expected = max(abs(moment * (ixx * (z - c) - ixy * (y - c)) / (ixx ** 2 - ixy ** 2)) for y, z in corners)
    spin = trimesh.transformations.rotation_matrix(np.radians(turn), (0.3, 1, 0.5))
    mesh.apply_transform(spin)

    def turned(v):
        return tuple(spin[:3, :3] @ np.array(v, dtype=float))

    result = check(mesh, at=turned((100, c, c)), newtons=10, dir=turned((0, 0, -sign)),
                   root=(turned((1, 2, 2)), turned((1, 0, 0))))
    assert abs(result.facts["stress_mpa"] - expected) < 0.02, (result.summary, expected)
    assert expected > 1.05 * moment * (20 - c) / ixx  # the simple M*c/I formula is too low here


def grams_for(factor, reach=44.5, strength=45.0):
    return strength / factor * ARM_Z / reach / 9.81 * 1000


def test_permanent_load_needs_more_margin_against_creep():
    xy = material_strength("PLA")[0]
    load = dict(at=(0, 45, 43), root=ROOT)
    hung = check_meta(hook_mesh(), loads=[dict(**load, grams=grams_for(4, strength=xy))])
    assert hung.status == "WARN" and "creep" in hung.summary
    assert check_meta(hook_mesh(), loads=[dict(**load, grams=grams_for(5.2, strength=xy))]).status == "OK"
    newtons = grams_for(4, strength=xy) * 9.81 / 1000
    assert check_meta(hook_mesh(), force=[dict(**load, newtons=newtons)]).status == "OK"  # short pull: 3 is enough
    # A small permanent load under a pull that breaks the arm: the break is what gets reported.
    both = check_meta(hook_mesh(), loads=[dict(**load, grams=grams_for(3, strength=xy))], force=[dict(**load, newtons=2 * newtons)])
    assert both.status == "FAIL" and "2 loads together" in both.summary


def test_undeclared_loads_ask_for_an_answer():
    asked = check_meta(hook_mesh(), loads=[], force=[])
    assert asked.status == "WARN" and "Loads:" in asked.summary and "root=" in asked.summary
    answered = check_meta(hook_mesh(), source='"""hook\n\nLoads: none, decoration.\n"""\nMETA = {}')
    assert answered.status == "SKIP" and "declare" not in answered.summary
    code_only = check_meta(hook_mesh(), source='"""hook"""\n# x\nLoads: int = 3')
    assert code_only.status == "WARN" and "nobody said" in code_only.summary


@pytest.mark.parametrize("line, status", [
    ("Loads: none (hand gauge).", "SKIP"), ("Loads: None", "SKIP"), ("Loads: no external load.", "SKIP"),
    ("No loads: it is a label.", "SKIP"), ("Loads: nothing, decorative", "SKIP"), ("  Loads: unloaded", "SKIP"),
    ("Loads: 2 kg coat on the hook, permanent", "WARN"),  # stated but never checked
    ("Loads: nominal 5 kg", "WARN"), ("Loads: north arm carries 1 kg", "WARN"), ("Loads:", "WARN"), ("Risks: none", "WARN"),
])
def test_only_an_unloaded_part_may_skip_strength(line, status):
    """Without META force/loads the strength of the part is unknown: ready to print only if it carries nothing."""
    from cadstudio.report import Report

    check = check_meta(hook_mesh(), source=f'"""hook\n\n{line}\n"""\nMETA = {{}}')
    assert check.status == status
    assert ("strength" in Report("x", [check]).open_items()) is (status == "WARN")
