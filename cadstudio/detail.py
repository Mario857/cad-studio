"""`./cad detail`: optional second step that gives a finished part a detailed surface or a new body, in Blender.

model.py stays the source of everything that must fit. A `detail.py` next to it says what Blender may change:

    LOOKS = ["woven", "bark"]                  # textures to offer (wall pieces), or one free name for a sculpted part
    def parts(m):                              # m = the loaded model.py; runs in the project environment
        return [dict(name="pot", solid=m.pot(), at=(-63, 0, 0), show=(0, 0, 5),
                     wall=dict(d=90, grow=10, h=100, sides=20, z=(2, 96.5), thick=2.6))]
    def sculpt(k): ...                         # only for pieces with sculpt=dict(box=((x,y,z),(x,y,z))); runs in Blender

Piece keys: `solid` the plain piece; `at` its place on the plate (as in build()); `show` its place in the picture, None =
hidden; `wall` or `sculpt` or neither (stays plain); `add`/`cut` exact solids joined to / taken from the result;
`loops` = rings the new look adds on purpose (a curled tail: 1).
Wall keys: `d` or `l`,`w`,`r` = outside size at z=0; `grow` = extra radius at height `h`; `sides` of a polygon; `z` = textured
band; `thick` = wall thickness; `depth` = scale of the texture (1).

The plain part and its files are never touched. The result is a mesh (3MF, no STEP): out/<name>-<look>.3mf.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
import trimesh

from .config import model_dir, out_dir, slug, work_dir
from .report import Check, Report

SCRIPT = Path(__file__).with_name("blender_detail.py")
COLOR = (0.55, 0.20, 0.10)
KEEP_MM = 0.05      # protected surface may move this much (rounding in the mesh, not a change)
KEEP_MM3 = 5.0      # same for volumes
SAMPLES = 6000
CRUMB_MM3 = 1.0     # flakes left by the mesh booleans, removed
PROBE_FIT = 0.98    # a probe is tested slightly thinner: the mesh of a round hole is a polygon


class DetailError(Exception):
    pass


def recipe_file(name: str) -> Path:
    return model_dir(name) / "detail.py"


def source_hash(name: str) -> str:
    folder = model_dir(name)
    return hashlib.sha256((folder / "model.py").read_bytes() + recipe_file(name).read_bytes()).hexdigest()[:16]


def stale_check(name: str) -> Check | None:
    """For `./cad check`: detailed print files do not follow a change of model.py by themselves."""
    folder = model_dir(name)
    if not recipe_file(name).exists():
        return None
    now = source_hash(name)
    looks = {p.name: json.loads(p.read_text()).get("source") for p in sorted((folder / "out").glob("detail-*.json"))}
    if old := [n[len("detail-"):-len(".json")] for n, source in looks.items() if source != now]:
        return Check("detail", "WARN", f"detailed version ({', '.join(old)}) belongs to an older model: ./cad detail {slug(name)}")
    return None


def load_recipe(name: str):
    path = recipe_file(name)
    if not path.exists():
        raise DetailError(f"no {path.name} next to model.py: write one first (see the detail skill)")
    spec = importlib.util.spec_from_file_location("detail_recipe", path)
    recipe = importlib.util.module_from_spec(spec)
    try:
        exec(compile(path.read_text(), str(path), "exec"), recipe.__dict__)
    except Exception as error:
        raise DetailError(f"{path.name}: {type(error).__name__}: {error}") from None
    if not getattr(recipe, "LOOKS", None) or not callable(getattr(recipe, "parts", None)):
        raise DetailError(f"{path.name} needs LOOKS = [...] and parts(m)")
    return recipe


def wall_spec(wall: dict) -> dict:
    """Fill in the defaults and the depth by which a polygon's faces lie inside its corners."""
    try:
        w = {"grow": 0.0, "sides": 0, "depth": 1.0, **wall}
        if "d" in w:
            w["l"] = w["w"] = w.pop("d")
            w["r"] = w["l"] / 2
        w["sag"] = (w["r"] + max(w["grow"], 0)) * (1 - math.cos(math.pi / w["sides"])) if w["sides"] else 0.0
        if not (0 <= w["r"] <= min(w["l"], w["w"]) / 2 and w["z"][1] - w["z"][0] > 4 and w["h"] > 0 and w["thick"] > 0):
            raise DetailError(f"impossible wall {wall}")
        return w
    except KeyError as missing:
        raise DetailError(f"wall needs d (or l, w, r), h, z and thick; missing {missing}") from None


def to_mesh(shape, path: Path) -> trimesh.Trimesh:
    from build123d import export_stl

    from .mesh_check import load_mesh

    export_stl(shape, str(path), tolerance=0.01, angular_tolerance=0.1)
    return load_mesh(path)


def save(mesh: trimesh.Trimesh, path: Path) -> str:
    np.savez(path, vertices=np.asarray(mesh.vertices, dtype=np.float32), faces=np.asarray(mesh.faces, dtype=np.int32))
    return str(path)


def prepare(recipe, model, work: Path) -> list[dict]:
    pieces = []
    for given in recipe.parts(model):
        piece = {"at": (0, 0, 0), "add": [], "cut": [], **given}
        piece.setdefault("show", piece["at"])
        name = piece["name"]
        if piece.get("wall") and piece.get("sculpt"):
            raise DetailError(f"{name}: wall or sculpt, not both")
        if piece.get("sculpt") and not callable(getattr(recipe, "sculpt", None)):
            raise DetailError(f"{name}: sculpt needs a sculpt(k) function")
        if piece.get("wall"):
            piece["wall"] = wall_spec(piece["wall"])
        for key in ("solid", "add", "cut"):
            shapes = piece[key] if key != "solid" else [piece[key]]
            meshes = [to_mesh(shape, work / f"{name}-{key}{i}.stl") for i, shape in enumerate(shapes)]
            if bad := [i for i, mesh in enumerate(meshes) if not mesh.is_volume]:
                raise DetailError(f"{name}: {key} {bad[0]} is not a closed solid")
            files = [save(mesh, work / f"{name}-{key}{i}.npz") for i, mesh in enumerate(meshes)]
            piece[key], piece[f"{key}_files"] = (meshes, files) if key != "solid" else (meshes[0], files[0])
        pieces.append(piece)
    if not any(p.get("wall") or p.get("sculpt") for p in pieces):
        raise DetailError("parts(m) marks nothing with wall= or sculpt=")
    return pieces


def cleaned(path: Path) -> trimesh.Trimesh:
    """Blender's mesh without the paper-thin flakes a mesh boolean can leave."""
    data = np.load(path)
    mesh = trimesh.Trimesh(data["vertices"], data["faces"], process=True)
    a, b, c = mesh.faces.T
    mesh.update_faces((a != b) & (b != c) & (a != c))
    with np.errstate(divide="ignore", invalid="ignore"):  # a flat flake has no volume to divide by
        shells = mesh.split(only_watertight=False)
    sound = [s for s in shells if len(s.faces) > 50 or abs(float(s.volume)) > CRUMB_MM3]
    return mesh if len(sound) in (0, len(shells)) else trimesh.util.concatenate(sound)


def on_wall(points: np.ndarray, wall: dict) -> np.ndarray:
    """Which points lie on the textured band: allowed to change."""
    corner = np.abs(points[:, :2]) - (np.array((wall["l"], wall["w"])) / 2 - wall["r"])
    from_axis = np.hypot(*np.clip(corner, 0, None).T) + np.minimum(corner.max(axis=1), 0)
    gap = wall["r"] + wall["grow"] * points[:, 2] / wall["h"] - from_axis
    low, high = wall["z"]
    return (gap > -0.3) & (gap < wall["sag"] + 0.3) & (points[:, 2] > low - 0.1) & (points[:, 2] < high + 0.1)


class Ruler:
    """Exact common volumes (mm3) of meshes with other solids, measured by Blender in the same run."""

    def __init__(self, file: Path):
        self.file, self.jobs, self.values = file, {}, {}

    def ask(self, mesh, solids) -> None:
        self.jobs[str(mesh)] = [str(s) for s in solids]

    def read(self) -> None:
        answers = json.loads(self.file.read_text())
        self.values = {(mesh, s): v for (mesh, solids), row in zip(self.jobs.items(), answers) for s, v in zip(solids, row)}

    def shared(self, mesh, solid) -> float:
        return self.values[str(mesh), str(solid)]


def keep_check(pieces: list[dict], results: dict[str, trimesh.Trimesh], files: dict[str, Path], ruler: Ruler) -> Check:
    """Did everything that must fit survive? Exact solids for a sculpted piece, all but the wall for a textured one."""
    problems, notes, facts = [], [], {}
    for piece in pieces:
        name, plain, mesh = piece["name"], piece["solid"], results[piece["name"]]
        if piece.get("wall"):
            points, _ = trimesh.sample.sample_surface(plain, SAMPLES, seed=1)
            points = points[~on_wall(points, piece["wall"])]
            with np.errstate(divide="ignore", invalid="ignore"):  # needle triangles
                moved = float(np.abs(trimesh.proximity.closest_point(mesh, points)[1]).max()) if len(points) else 0.0
            lost = float(plain.volume - mesh.volume) / 1000
            facts[name] = {"moved_mm": round(moved, 4), "added_cm3": round(-lost, 1), "points": len(points)}
            if moved > KEEP_MM or lost > 0.05:
                problems.append(f"{name}: protected surface moved {moved:.2f} mm")
            else:
                notes.append(f"{name}: {len(points)} points off the textured wall unmoved (max {moved:.3f} mm), +{-lost:.0f} cm3")
        if not (piece["add"] or piece["cut"]):
            if piece.get("sculpt"):
                problems.append(f"{name}: sculpted without add/cut, so nothing that must fit is protected")
            continue
        missing = max((s.volume - ruler.shared(files[name], f) for s, f in zip(piece["add"], piece["add_files"])), default=0.0)
        blocked = max((ruler.shared(files[name], f) - sum(ruler.shared(a, f) for a in piece["add_files"])
                       for f in piece["cut_files"]), default=0.0)
        facts.setdefault(name, {}).update(missing_mm3=round(missing, 1), blocked_mm3=round(blocked, 1))
        if missing > KEEP_MM3:
            problems.append(f"{name}: {missing:.0f} mm3 of a working solid is missing")
        if blocked > KEEP_MM3:
            problems.append(f"{name}: {blocked:.0f} mm3 of material in an opening")
        if max(missing, blocked) <= KEEP_MM3:
            notes.append(f"{name}: {len(piece['add'])} working solid(s) complete, {len(piece['cut'])} opening(s) clear")
    return Check("keep", "FAIL" if problems else "OK", "; ".join(problems or notes), facts)


def tunnels(mesh: trimesh.Trimesh) -> int:
    """How many holes go right through (a bank with a coin slot and a belly hole: 1; a nostril that breaks in adds 1)."""
    shells = mesh.split(only_watertight=False)
    return sum(1 - int(shell.euler_number) // 2 for shell in shells)


def holes_check(pieces: list[dict], results: dict[str, trimesh.Trimesh]) -> Check:
    """A detail cut deeper than the wall is an opening nobody asked for. All other checks would let it pass."""
    count = {p["name"]: (tunnels(p["solid"]) + p.get("loops", 0), tunnels(results[p["name"]])) for p in pieces}
    if changed := [f"{name}: {before} expected, {after} found" for name, (before, after) in count.items() if before != after]:
        return Check("holes", "FAIL", "number of holes through the part changed (" + "; ".join(changed) + "): a detail breaks "
                     "through a wall, or an opening closed", {"tunnels": count})
    return Check("holes", "OK", f"no unplanned openings ({sum(b for b, _ in count.values())} holes through, as expected)")


def probe_solid(probe: dict, at) -> trimesh.Trimesh:
    """The probe's cylinder in the coordinates of a piece that stands at `at`."""
    ends = np.array([probe["a"], probe["b"]], dtype=float) - np.array(at, dtype=float)
    # ends pulled in a little: a floor or face exactly at a or b is not in the way
    ends += np.array([1, -1])[:, None] * 0.02 * (ends[1] - ends[0]) / np.linalg.norm(ends[1] - ends[0])
    return trimesh.creation.cylinder(radius=float(probe["d"]) / 2 * PROBE_FIT, segment=ends, sections=48)


def probe_check(probes: list[dict], pieces: list[dict], files: dict[str, Path], ruler: Ruler, work: Path) -> Check:
    """The model's own probes again, on the detailed mesh: holes and paths empty, roots solid."""
    from .probe import label_of

    if not probes:
        return Check("probe", "SKIP", "no probes in META or detail.py: only the keep line protects the function")
    failed = []
    for i, probe in enumerate(probes):
        whole = float(probe_solid(probe, (0, 0, 0)).volume)
        filled = sum(ruler.shared(files[p["name"]], work / f"probe{i}-{p['name']}.npz") for p in pieces) / whole
        if (filled < 0.99) if probe["kind"] == "solid" else (filled > 0.01):
            failed.append(f"{label_of(probe)}: {filled:.0%} filled")
    if failed:
        return Check("probe", "FAIL", f"{len(failed)} of {len(probes)} fail on the detailed mesh: " + "; ".join(failed[:3]))
    return Check("probe", "OK", f"{len(probes)} probes pass on the detailed mesh")


def same_orientation(plain: trimesh.Trimesh, meta: dict) -> dict:
    """Print it the way the plain part prints; a search over 100 000 triangles would be slow and could turn it."""
    from .gravity import plan_print

    if meta["print_orientation"] != "auto":
        return meta
    plan, _ = plan_print(plain, meta)
    angles = trimesh.transformations.euler_from_matrix(plan.chosen.transform, "sxyz")
    return {**meta, "print_orientation": tuple(round(math.degrees(a), 3) + 0.0 for a in angles)}


def plain_cost(name: str) -> str:
    try:
        checks = json.loads((model_dir(name) / "out" / "report.json").read_text())["checks"]
        return next(c["summary"].split(" (")[0] for c in checks if c["name"] == "slice" and c["facts"].get("grams"))
    except (OSError, ValueError, KeyError, StopIteration):
        return ""


def plate(pieces: list[dict], results: dict[str, trimesh.Trimesh]) -> trimesh.Trimesh:
    return trimesh.util.concatenate([results[p["name"]].copy().apply_translation(p["at"]) for p in pieces])


def audit(name: str, look: str, pieces: list[dict], results: dict, meta: dict, function: list[Check], do_slice: bool,
          notes: list[str]) -> Report:
    from .gravity import plan_print, use_stability
    from .mesh_check import integrity, wall_thickness
    from .profiles import density
    from .config import audit_cfg

    report = Report(f"{slug(name)} / {look}")
    mesh = plate(pieces, results)
    report.add(integrity(mesh, True, declared=len(pieces)))
    if report.checks[-1].status == "FAIL":
        return report
    report.checks += function
    report.add(wall_thickness(mesh))
    grams = mesh.volume / 1000 * density(meta["material"]) * audit_cfg()["fill_fraction"]
    plan, checks = plan_print(mesh, meta)
    report.checks += [c for c in checks if c.name != "orient" or c.status != "OK"]
    blocked = report.verdict == "FAIL"
    if do_slice and not blocked:
        from .slicer import slice_model

        sliced = slice_model(f"{slug(name)}-{look}", meta, plan, work_dir(name), out_dir(name))
        if plain := plain_cost(name):
            sliced.summary += f"; plain version {plain}"
        grams = sliced.facts.get("grams") or grams
        report.add(sliced)
    else:
        report.add(Check("slice", "SKIP", "fix FAILs first" if blocked else "--no-slice"))
    if meta["standing"]:
        report.add(use_stability(mesh, meta, grams))
    if notes:
        report.add(Check("note", "OK", "; ".join(notes)))
    return report


def detail(name: str, looks: list[str] | None = None, do_slice: bool = True, do_picture: bool = True) -> list[Report]:
    from .build import load_module, resolve_meta
    from .config import print_file
    from .probe import validate
    from .render import run_blender

    recipe = load_recipe(name)
    looks = looks or list(recipe.LOOKS)
    for look in looks:
        if not look.replace("-", "").isalnum() or look.lower() != look:
            raise DetailError(f"look {look!r}: lowercase letters, digits and dashes only")
    model, _ = load_module(name)
    work = work_dir(name) / "detail"
    work.mkdir(parents=True, exist_ok=True)
    pieces = prepare(recipe, model, work)
    meta = resolve_meta(model)
    if extra := getattr(recipe, "META", None):
        meta = {**meta, **extra}
    probes = [*meta["probes"], *getattr(recipe, "PROBES", [])]
    for i, probe in enumerate(probes):
        validate(probe, len(pieces))
        for piece in pieces:
            save(probe_solid(probe, piece["at"]), work / f"probe{i}-{piece['name']}.npz")

    build, made = [], {}
    for look in looks:
        (out_dir(name) / print_file(f"{slug(name)}-{look}")).unlink(missing_ok=True)  # never leave an older plate behind
        for piece in pieces:
            if not (piece.get("wall") or piece.get("sculpt")):
                continue
            target = made[look, piece["name"]] = work / f"{look}-{piece['name']}.npz"
            target.unlink(missing_ok=True)
            build.append({"piece": piece["name"], "look": look, "solid": piece["solid_files"], "wall": piece.get("wall"),
                          "sculpt": piece.get("sculpt"), "cut": piece["cut_files"], "add": piece["add_files"],
                          "out": str(target)})
    files_of = {look: {p["name"]: str(made.get((look, p["name"]), p["solid_files"])) for p in pieces} for look in looks}
    ruler = Ruler(work / "measured.json")
    ruler.file.unlink(missing_ok=True)
    tests = {p["name"]: [*p["add_files"], *p["cut_files"], *(str(work / f"probe{i}-{p['name']}.npz") for i in range(len(probes)))]
             for p in pieces}
    for task in build:  # first the built meshes, in this order: Blender measures each one right after making it
        ruler.ask(task["out"], tests[task["piece"]])
        task["measure"] = tests[task["piece"]]
    others = []
    for piece in pieces:
        if piece["solid_files"] in files_of[looks[0]].values() and tests[piece["name"]]:
            others.append((piece["solid_files"], tests[piece["name"]]))
        others += [(solid, piece["cut_files"]) for solid in piece["add_files"]]
    for solid, solids in others:
        ruler.ask(solid, solids)
    job = {"recipe": str(recipe_file(name)), "build": build, "measure": others, "measured": str(ruler.file)}
    outputs = [task["out"] for task in build] + [str(ruler.file)]
    if do_picture:
        shown = [p for p in pieces if p["show"] is not None]
        files = lambda look: [(str(made.get((look, p["name"]), p["solid_files"])), list(p["show"])) for p in shown]
        image = out_dir(name) / "detail.png"
        image.unlink(missing_ok=True)
        job["picture"] = {"groups": [files(None), *(files(look) for look in looks)], "out": str(image), "samples": 32 if do_slice else 12, "width": 1600 if do_slice else 900,
                          "color": getattr(recipe, "COLOR", COLOR), "turn": getattr(recipe, "TURN", 0)}
        outputs.append(str(image))
    said = run_blender(job, work, SCRIPT, outputs)
    notes = list(dict.fromkeys(line.split("@@NOTE@@", 1)[1].strip() for line in said.splitlines() if "@@NOTE@@" in line))

    ruler.read()

    plain = {p["name"]: p["solid"] for p in pieces}
    meta = same_orientation(plate(pieces, plain), meta)
    reports = []
    for look in looks:
        results = {p["name"]: cleaned(made[look, p["name"]]) if (look, p["name"]) in made else p["solid"] for p in pieces}
        function = [keep_check(pieces, results, files_of[look], ruler), holes_check(pieces, results),
                    probe_check(probes, pieces, files_of[look], ruler, work)]
        report = audit(name, look, pieces, results, meta, function, do_slice, notes)
        report.source = source_hash(name)
        printed = out_dir(name) / print_file(f"{slug(name)}-{look}")
        if printed.exists():
            report.files["print"] = str(printed)
        if do_picture:
            report.files["picture"] = str(out_dir(name) / "detail.png")
        out = out_dir(name)
        (out / f"detail-{look}.md").write_text(report.markdown())
        (out / f"detail-{look}.json").write_text(json.dumps(
            {"look": look, "verdict": report.verdict, "ready": not report.open_items(), "source": report.source}, indent=1))
        reports.append(report)
    return reports
