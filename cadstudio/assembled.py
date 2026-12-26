"""Assembled-pose audit: print layout is not proof that the kit works in use."""

from __future__ import annotations

import inspect
import tempfile
from pathlib import Path

from .report import Check

DESK_EPS_MM = 0.4
MAX_OVERLAP_MM3 = 0.5
LAPTOP_OVERLAP_MM3 = 1.0
SAME_MM = 0.01


def _settings(module) -> list[int | None]:
    params = inspect.signature(module.assembled).parameters
    if "setting" not in params:
        return [None]
    angles = getattr(module, "ANGLES", None)
    if angles:
        return list(range(1, len(angles) + 1))
    return list(getattr(module, "SETTINGS", None) or [2])


def _call(fn, setting):
    return fn() if setting is None else fn(setting)


def _shapes(raw, label: str) -> list:
    from build123d import Shape

    if not isinstance(raw, (list, tuple)) or not raw:
        raise TypeError(f"{label} must return a non-empty list of solids")
    parts = list(raw)
    if not all(isinstance(part, Shape) for part in parts):
        raise TypeError(f"{label} returned {type(parts[0]).__name__}, expected build123d solids")
    return parts


def _mesh(parts: list):
    from build123d import Compound, export_stl

    from .mesh_check import load_mesh

    shape = parts[0] if len(parts) == 1 else Compound(children=parts)
    with tempfile.TemporaryDirectory() as folder:
        stl = Path(folder) / "assembled.stl"
        export_stl(shape, str(stl), tolerance=0.05, angular_tolerance=0.2)
        return load_mesh(stl)


def _same_as_plate(parts: list, printed: list) -> bool:
    """True when every part sits exactly where build() put it: that is the plate again, not the use pose."""
    if len(printed) < 2 or len(parts) != len(printed):
        return False

    def corners(part) -> list[float]:
        box = part.bounding_box()
        return [*box.min, *box.max]

    return all(abs(a - b) < SAME_MM for one, two in zip(parts, printed) for a, b in zip(corners(one), corners(two)))


def check_one(module, setting, printed: list = ()) -> Check:
    from .gravity import use_stability
    from .interference import overlap_volume
    from .probe import ProbeError, measure

    parts = _shapes(_call(module.assembled, setting), "assembled()")
    tag = f"setting {setting}" if setting is not None else "assembled"
    fails, facts = [], {"parts": len(parts)}
    if _same_as_plate(parts, list(printed)):
        fails.append(f"{tag} is the print layout again: move every part to where it sits in use")
    low = min(float(part.bounding_box().min.Z) for part in parts)
    facts["min_z"] = round(low, 2)
    if low < -DESK_EPS_MM:
        fails.append(f"{tag} goes {low:.1f} mm through the desk")
    if low > DESK_EPS_MM:
        fails.append(f"{tag} floats {low:.1f} mm above the desk")
    for i in range(len(parts)):
        for j in range(i + 1, len(parts)):
            vol = overlap_volume(parts[i], parts[j])
            if vol > MAX_OVERLAP_MM3:
                fails.append(f"{tag} parts {i}&{j} overlap {vol:.1f} mm3")
    if hasattr(module, "laptop"):
        ghost = module.laptop() if setting is None else module.laptop(setting)
        for i, part in enumerate(parts):
            vol = overlap_volume(part, ghost)
            if vol > LAPTOP_OVERLAP_MM3:
                fails.append(f"{tag} laptop overlaps part {i} by {vol:.1f} mm3")
    probe_parts = parts
    if hasattr(module, "assembled_probe_parts"):
        probe_parts = _shapes(_call(module.assembled_probe_parts, setting), "assembled_probe_parts()")
    probes = []
    if hasattr(module, "assembled_probes"):
        probes = _call(module.assembled_probes, setting) or []
    facts["probes"] = len(probes)
    for probe in probes:
        try:
            ok, detail, _ = measure(probe_parts, probe)
        except ProbeError as error:
            fails.append(str(error))
            continue
        if not ok:
            fails.append(f"{probe.get('what', probe.get('kind'))}: {detail}")
    loads = []
    if hasattr(module, "assembled_loads"):
        loads = _call(module.assembled_loads, setting) or []
    mesh = _mesh(parts)
    grams = max(float(mesh.volume) / 1000.0 * 1.27, 1.0)  # PETG-ish; tip uses the carried load more than this
    use = use_stability(mesh, {"standing": True, "loads": loads}, grams)
    facts["tip"] = use.summary
    if use.status == "FAIL":
        fails.append(f"{tag} {use.summary}")
    if fails:
        more = f" (+{len(fails) - 3} more)" if len(fails) > 3 else ""
        return Check("assembled", "FAIL", "; ".join(fails[:3]) + more, facts)
    warn = use.status == "WARN" or not probes
    summary = f"{tag}, {len(parts)} parts, {len(probes)} probes, {use.summary}"
    if not probes:
        summary += " — nothing proves the joints: add assembled_probes()"
    return Check("assembled", "WARN" if warn else "OK", summary, facts)


def assembled_check(module, printed: list = ()) -> Check | None:
    """None when the model has no assembled pose and build() is already the use pose."""
    if not hasattr(module, "assembled"):
        return None
    try:
        results = [check_one(module, setting, printed) for setting in _settings(module)]
    except Exception as error:
        return Check("assembled", "FAIL", f"assembled pose could not be checked: {error}")
    fails = [item for item in results if item.status == "FAIL"]
    if fails:
        return fails[0]
    warns = [item for item in results if item.status == "WARN"]
    chosen = warns[0] if warns else results[-1]
    if len(results) > 1:
        chosen = Check(chosen.name, chosen.status, f"{len(results)} settings; " + chosen.summary, chosen.facts)
    return chosen


def missing_assembled(parts: list, meta: dict, module) -> Check | None:
    """Several printed parts need a use pose, unless they are independent (loose_set) or already placed (assembly).

    WARN, not FAIL: the plate itself is fine to print, only nobody has shown that the kit goes together.
    """
    if meta.get("assembly") or hasattr(module, "assembled"):
        return None
    if len(parts) < 2:
        return None
    if meta.get("loose_set"):
        return Check("assembled", "SKIP", f"loose_set: {len(parts)} parts declared as used on their own")
    return Check("assembled", "WARN", f"{len(parts)} parts and no use pose: add assembled() (docs/kits.md), "
                 "or loose_set=True if they are never joined")
