"""Load a model's `build()` and export STEP + STL in its in-use orientation."""

from __future__ import annotations

import ast
import importlib.util
import sys
import traceback
from dataclasses import dataclass, field
from pathlib import Path

from .config import REPO, model_dir, out_dir, settings, slug

META_DEFAULTS = {
    "material": None,
    "quality": None,
    "standing": False,
    "loads": [],
    "force": [],
    "print_orientation": "auto",
    "supports": "auto",  # auto | on (everywhere) | plate (only from the bed) | off (needs `unsupported` if the check objects)
    "unsupported": None,  # why the areas that the check wants supported print without
    "brim": "auto",
    "copies": 1,
    "mates": [],
    "probes": [],  # functional probes, see probe.py
    "assembly": False,
    "loose_set": False,  # True: the parts of build() are independent, there is nothing to assemble
    "status": None,  # draft | proto | validated (a PRINTLOG.md ending in `ok` implies validated)
}


MAX_MESSAGE = 300


class BuildError(Exception):
    pass


@dataclass
class BuildResult:
    name: str
    meta: dict
    stl: Path
    step: Path
    brep_valid: bool
    brep_volume_mm3: float
    notes: list[str] = field(default_factory=list)
    parts: list = field(default_factory=list)  # individual parts when build() returned a list
    pieces: list = field(default_factory=list)  # parts, or the solids of a single shape made of several
    shape: object = None  # the whole build() result as one shape
    cut_notes: list[str] = field(default_factory=list)  # subtractions that removed nothing, see cuts.py


def load_module(name: str, cut_log=None):
    """Execute model.py with its material selected, so sizes computed at the top of the file use its offsets."""
    path = model_dir(name) / "model.py"
    if not path.exists():
        raise BuildError(f"no such model: {name} (looked for models/*/{name}/model.py; run ./cad new {name} --category <dir>)")
    if str(REPO) not in sys.path:
        sys.path.insert(0, str(REPO))
    return with_material(path.read_text(), lambda: execute(name, path), cut_log), path


def with_material(source: str, run, cut_log=None):
    """`run()` (executes the model, returns its module) with the model's material selected beforehand, so module-level
    sizes use its offsets. The one place that selects a material: build, probe and sweep all come through here."""
    from cadlib.fit import offsets, set_material

    guess = material_key(material_in_source(source))
    set_material(guess)
    module = run()
    actual = material_key(getattr(module, "META", {}).get("material"))
    set_material(actual)
    if offsets(actual) != offsets(guess):  # META's material was computed: run again with the right offsets
        if cut_log:
            cut_log.clear()
        module = run()
    return module


def execute(name: str, path: Path):
    """Run model.py from its text: the import system's cache can serve the previous version after a quick edit."""
    spec = importlib.util.spec_from_file_location(f"models.{slug(name).replace('-', '_')}", path)
    module = importlib.util.module_from_spec(spec)
    try:
        exec(compile(path.read_text(), str(path), "exec"), module.__dict__)
    except Exception as error:
        raise BuildError(short_traceback(error, path)) from None
    return module


def material_in_source(source: str) -> str | None:
    """META's `material` when it is written as plain text (`{...}` or `dict(...)`), without running the model."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return None
    for node in tree.body:
        if not (isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "META" for t in node.targets)):
            continue
        meta = node.value
        if isinstance(meta, ast.Dict):
            pairs = [(getattr(k, "value", None), v) for k, v in zip(meta.keys, meta.values)]
        else:
            pairs = [(k.arg, k.value) for k in getattr(meta, "keywords", [])]
        return next((v.value for k, v in pairs if k == "material" and isinstance(v, ast.Constant)), None)
    return None


def material_key(material: str | None) -> str:
    """Table of config/calibration.toml that holds the material's offsets: `<printer>/<family>` as `./cad calibration`
    writes it, else the bare family. An unknown material is reported later by resolve_meta."""
    from .calibrate import offset_key
    from .profiles import PresetError, resolve_material

    try:
        family = resolve_material(material or settings()["defaults"]["material"])[0]
    except PresetError:
        return str(material)
    return offset_key(family)


def short_traceback(error: Exception, model_path: Path) -> str:
    """Only frames from the model and cadlib — keeps error output small."""
    frames = [
        frame for frame in traceback.extract_tb(error.__traceback__)
        if frame.filename == str(model_path) or "/cadlib/" in frame.filename
    ]
    lines = [f"  {Path(f.filename).name}:{f.lineno} {f.line}" for f in frames[-4:]]
    message = (str(error).strip().splitlines() or [""])[0][:MAX_MESSAGE]
    return "\n".join([f"{type(error).__name__}: {message}", *lines])


def resolve_meta(module) -> dict:
    from .profiles import PresetError, resolve_material, resolve_quality

    meta = {**META_DEFAULTS, **getattr(module, "META", {})}
    defaults = settings()["defaults"]
    try:
        meta["material"], _ = resolve_material(meta["material"] or defaults["material"])
        meta["quality"], _, _ = resolve_quality(meta["quality"] or defaults["quality"])
    except PresetError as error:
        raise BuildError(str(error)) from None
    return meta


def build(name: str) -> BuildResult:
    from build123d import Compound, Shape, export_step, export_stl

    from .cuts import watch

    with watch(model_dir(name) / "model.py") as cut_log:
        module, path = load_module(name, cut_log)
        meta = resolve_meta(module)
        if not hasattr(module, "build"):
            raise BuildError(f"{path.name} must define build()")
        try:
            shape = module.build()
        except Exception as error:
            raise BuildError(short_traceback(error, path)) from None

    parts = list(shape) if isinstance(shape, (list, tuple)) else []
    if parts:
        shape = Compound(children=list(shape))
    if hasattr(shape, "part") and not isinstance(shape, Shape):
        shape = shape.part  # BuildPart context
    if not isinstance(shape, Shape):
        raise BuildError(f"build() returned {type(shape).__name__}, expected a build123d Part/Solid/Compound")

    notes = []
    volume = float(shape.volume)
    if volume <= 0:
        raise BuildError("build() returned an empty shape (volume 0) — check boolean operations")
    valid = bool(shape.is_valid)
    if not valid:
        notes.append("B-rep reports invalid geometry (usually a failed boolean or fillet)")

    target = out_dir(name)
    step = target / f"{slug(name)}.step"
    stl = target / f"{slug(name)}.stl"
    export_step(shape, str(step))
    export_stl(shape, str(stl), tolerance=0.01, angular_tolerance=0.15)
    pieces = parts
    if not pieces:
        solids = list(shape.solids())
        pieces = solids if len(solids) > 1 else []
    return BuildResult(name, meta, stl, step, valid, volume, notes, parts, pieces, shape, cut_log.notes())
