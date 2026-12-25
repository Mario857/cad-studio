"""Tolerance sweep: rebuild with CLEAR/GAP/TOL parameters perturbed by +-0.1 mm; mesh, wall and fit checks per variant.

Variants are built in memory from a patched copy of model.py (so derived module constants follow); nothing is
written to out/.
"""

from __future__ import annotations

import ast
import importlib.util
import tempfile
from pathlib import Path

from .report import RANK, Check

DELTA_MM = 0.1
KEYWORDS = ("CLEAR", "GAP", "TOL")
MAX_PARAMS = 6


def literal_floats(tree: ast.Module) -> dict[str, float]:
    found = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            try:
                value = ast.literal_eval(node.value)
            except ValueError:
                continue
            if name.isupper() and isinstance(value, float) and any(k in name for k in KEYWORDS):
                found[name] = value
    return found


def build_variant(name: str, path: Path, overrides: dict[str, float]):
    """Exec the model with literal overrides; return (mesh, BuildResult without files)."""
    from build123d import Compound, Shape, export_stl

    from .build import BuildError, BuildResult, resolve_meta, short_traceback, with_material
    from .mesh_check import load_mesh

    source = path.read_text()
    patched = ast.parse(source)
    for node in patched.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and getattr(node.targets[0], "id", None) in overrides:
            node.value = ast.Constant(overrides[node.targets[0].id])
    ast.fix_missing_locations(patched)
    spec = importlib.util.spec_from_file_location(f"sweep_{name.split('/')[-1].replace('-', '_')}", path)
    code = compile(patched, str(path), "exec")

    def execute():
        module = importlib.util.module_from_spec(spec)
        exec(code, module.__dict__)
        return module

    try:
        module = with_material(source, execute)  # material first: the same calibrated clearances as the real build
        meta = resolve_meta(module)
        shape = module.build()
    except BuildError:
        raise
    except Exception as error:
        raise BuildError(short_traceback(error, path)) from None
    parts = list(shape) if isinstance(shape, (list, tuple)) else []
    if parts:
        shape = Compound(children=list(shape))
    if hasattr(shape, "part") and not isinstance(shape, Shape):
        shape = shape.part
    if not isinstance(shape, Shape) or float(shape.volume) <= 0:
        raise BuildError("build() returned no solid")
    with tempfile.TemporaryDirectory() as tmp:
        stl = Path(tmp) / "variant.stl"
        export_stl(shape, str(stl), tolerance=0.01, angular_tolerance=0.15)
        mesh = load_mesh(stl)
    solids = list(shape.solids())
    pieces = parts or (solids if len(solids) > 1 else [])
    return mesh, BuildResult(name, meta, stl, stl, bool(shape.is_valid), float(shape.volume),
                             parts=parts, pieces=pieces, shape=shape)


def evaluate(name: str, path: Path, overrides: dict[str, float]) -> dict[str, Check]:
    """Checks by name: mesh integrity, walls, fit; a failed build is a FAIL called `build`."""
    from .build import BuildError
    from .interference import check_fit
    from .mesh_check import integrity, wall_thickness

    try:
        mesh, result = build_variant(name, path, overrides)
    except BuildError as error:
        return {"build": Check("build", "FAIL", str(error).splitlines()[0])}
    checks = [integrity(mesh, result.brep_valid, declared=len(result.parts) or 1)]
    if checks[0].status != "FAIL":
        checks += [wall_thickness(mesh), check_fit(result)]
    return {check.name: check for check in checks if check}


def describe(check: Check) -> str:
    return f"{check.name} {check.status}: {check.summary}"


def sweep_check(name: str) -> Check:
    from .config import model_dir

    path = model_dir(name) / "model.py"
    if not path.exists():
        return Check("sweep", "FAIL", f"no such model: {name}")
    params = dict(list(literal_floats(ast.parse(path.read_text())).items())[:MAX_PARAMS])
    if not params:
        return Check("sweep", "SKIP", "no UPPER_CASE float parameter with CLEAR/GAP/TOL in its name")
    base = evaluate(name, path, {})
    base_text = describe(max(base.values(), key=lambda c: RANK[c.status]))
    problems, worst, runs = [], 0, 0
    for param, value in params.items():
        for sign in (-1, 1):
            variant = round(value + sign * DELTA_MM, 6)
            if variant < 0:
                continue
            runs += 1
            # Compare check by check: a nominal walls WARN must not hide a fit that breaks.
            worse = [c for c in evaluate(name, path, {param: variant}).values()
                     if RANK[c.status] > (RANK[base[c.name].status] if c.name in base else 0)]
            if worse:
                check = max(worse, key=lambda c: RANK[c.status])
                worst = max(worst, RANK[check.status])
                problems.append(f"{param}={variant:g}: {describe(check)}")
    summary = f"{runs} variants of {', '.join(params)} at +-{DELTA_MM} mm"
    facts = {"params": params, "baseline": base_text}
    if problems:
        return Check("sweep", "FAIL" if worst == 2 else "WARN", f"{summary}; breaks: " + " | ".join(problems[:3]), facts)
    return Check("sweep", "OK", f"{summary}, none worse than nominal ({base_text})", facts)
