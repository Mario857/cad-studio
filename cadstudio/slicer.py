"""Headless Bambu Studio slicing with flattened presets of the selected printer."""

from __future__ import annotations

import json
import platform
import re
import shutil
import subprocess
import zipfile
from pathlib import Path

from .config import CACHE_DIR, REPO, default_printer, print_file, printer_cfg, printer_id, settings, slicer_install, slug
from .gravity import PrintPlan
from .profiles import PresetError, compatible, family_of, flatten, replaced_presets, resolve_material, resolve_quality
from .report import Check

SLICE_INFO = "Metadata/slice_info.config"
BRIM_WIDTH_MM = "5"
IGNORED_WARNINGS = {"not_support_traditional_timelapse"}  # every A1 plate has it and it says nothing about the part
KEEP_PLACE, ARRANGE = "0", "1"  # values of --arrange


def ensure_installed():
    install = slicer_install()
    if install is None and platform.system() == "Linux":
        subprocess.run(["bash", str(REPO / "scripts/install-slicer.sh")], check=False)
        install = slicer_install()
    return install


def build_presets(profiles: Path, meta: dict, plan: PrintPlan, work: Path) -> tuple[Path, Path, Path, str]:
    cfg = settings()
    machine_name = cfg["printer"]["machine"]
    machine = flatten("machine", machine_name, profiles)
    _, process_name, overrides = resolve_quality(meta["quality"])
    process = flatten("process", process_name, profiles)
    _, filament_name = resolve_material(meta["material"])
    filament = flatten("filament", filament_name, profiles)
    for kind, preset, name in (("process", process, process_name), ("filament", filament, filament_name)):
        if not compatible(preset, machine_name):
            raise PresetError(f"{kind} preset {name!r} is for {preset['compatible_printers']}, not {machine_name}")
    for preset in (process, filament):
        preset["from"] = "system"

    process.update(overrides)
    process["curr_bed_type"] = cfg["printer"]["plate"]
    process["enable_support"] = "1" if plan.supports else "0"
    if plan.supports:
        process["support_type"] = "tree(auto)"
        process["support_on_build_plate_only"] = "1" if plan.plate_only else "0"
    if plan.brim:
        process["brim_type"] = "outer_only"
        process["brim_width"] = BRIM_WIDTH_MM

    paths = []
    for kind, preset in (("machine", machine), ("process", process), ("filament", filament)):
        path = work / f"{kind}.json"
        path.write_text(json.dumps(preset))
        paths.append(path)
    return paths[0], paths[1], paths[2], f"{process_name} + {filament_name}"


def enclosure_check(material: str) -> Check | None:
    """WARN when the material shrinks and the selected printer has no enclosure to keep it warm."""
    family, printer = family_of(material), printer_cfg()
    if printer["enclosed"] or not settings()["materials"].get(family, {}).get("enclosure"):
        return None
    return Check("printer", "WARN", f"{family} on {printer['id']} (open printer): warps and splits; use PETG or an "
                 "enclosed printer", {"printer": printer["id"], "family": family})


def place(plan: PrintPlan, copies: int) -> tuple[object, str]:
    """Mesh to slice and the --arrange value.

    Arranging keeps the parts of one plate together but also turns the plate, often by an odd angle. So a single plate that
    fits is centred here and left alone; only copies, or a plate that fits just when turned, need the arranger."""
    printer = printer_cfg()
    margin = 2 * float(BRIM_WIDTH_MM) if plan.brim else 0
    low, high = plan.mesh.bounds
    size = high - low + margin
    if copies > 1 or size[0] > printer["bed_x_mm"] or size[1] > printer["bed_y_mm"]:
        return plan.mesh, ARRANGE
    x, y = printer["bed_center_mm"]
    mesh = plan.mesh.copy()
    mesh.apply_translation([x - (low[0] + high[0]) / 2, y - (low[1] + high[1]) / 2, 0])
    return mesh, KEEP_PLACE


def parse_slice_info(three_mf: Path) -> dict:
    with zipfile.ZipFile(three_mf) as archive:
        text = archive.read(SLICE_INFO).decode()
    seconds = sum(int(v) for v in re.findall(r'key="prediction"\s+value="(\d+)"', text))
    grams = sum(float(v) for v in re.findall(r'key="weight"\s+value="([\d.]+)"', text))
    objects = len(re.findall(r"<object ", text))
    warnings = sorted(set(re.findall(r'<warning msg="([^"]+)"', text)) - IGNORED_WARNINGS)
    return {"seconds": seconds, "grams": round(grams, 1), "warnings": warnings, "objects": objects}


def duration(seconds: int) -> str:
    hours, minutes = divmod(round(seconds / 60), 60)
    return f"{hours}h{minutes:02d}m" if hours else f"{minutes}m"


def slice_model(name: str, meta: dict, plan: PrintPlan, work: Path, out: Path) -> Check:
    target = out / print_file(name)
    produced, result_file = work / target.name, work / "result.json"
    for stale in (target, produced, result_file):  # a failed run must not leave an older plate that looks current
        stale.unlink(missing_ok=True)
    install = ensure_installed()
    if install is None:
        return Check("slice", "FAIL", "Bambu Studio not installed (scripts/install-slicer.sh); geometry only: --no-slice")

    stl = work / f"{slug(name)}.stl"
    copies = meta.get("copies", 1)
    mesh, arrange = place(plan, copies)
    mesh.export(stl)
    try:
        machine, process, filament, preset_label = build_presets(install.profiles, meta, plan, work)
    except PresetError as error:
        return Check("slice", "FAIL", str(error))
    datadir = CACHE_DIR / "bambu-datadir"
    datadir.mkdir(parents=True, exist_ok=True)

    command = [
        str(install.binary),
        "--datadir", str(datadir),
        "--orient", "0",
        "--arrange", arrange,
        "--load-settings", f"{machine};{process}",
        "--load-filaments", str(filament),
        "--slice", "0",
        "--outputdir", str(work),
        "--export-3mf", target.name,
    ]
    if copies > 1:
        command += ["--clone-objects", str(copies)]  # the total, not the extra ones
    command.append(str(stl))

    timeout = settings()["slicer"]["timeout_s"]
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout, cwd=work)
    except subprocess.TimeoutExpired:
        return Check("slice", "FAIL", f"slicer timed out after {timeout}s")
    if result.returncode != 0 or not produced.exists():
        log = work / "slicer.log"
        log.write_text(result.stdout + "\n" + result.stderr)
        return Check("slice", "FAIL", f"slicer exit {result.returncode}: {slicer_error(work, result)} (log: {log.relative_to(REPO) if log.is_relative_to(REPO) else log})")
    info = parse_slice_info(produced)
    if info["objects"] < copies and copies > 1:  # before the move: a short plate must not be published in out/
        return Check("slice", "FAIL", f"asked for {copies} copies, the plate holds {info['objects']} object(s)", info)
    shutil.move(produced, target)
    facts = {**info, "preset": preset_label, "printer": printer_id()}
    prefix = "" if printer_id() == default_printer() else f"{printer_id()}: "
    summary = "; ".join([f"{prefix}{duration(info['seconds'])}, {info['grams']} g ({preset_label})", *replaced_presets(meta)])
    warnings = [f"slicer warnings: {'; '.join(info['warnings'])}"] if info["warnings"] else []
    if (unsuitable := enclosure_check(meta["material"])):
        warnings.insert(0, unsuitable.summary)
    return Check("slice", "WARN" if warnings else "OK", "; ".join([summary, *warnings]), facts)


def slicer_error(work: Path, result: subprocess.CompletedProcess) -> str:
    report = work / "result.json"
    if report.exists():
        try:
            data = json.loads(report.read_text())
            return str(data.get("error_string") or data.get("return_code"))[:300]
        except json.JSONDecodeError:
            pass
    lines = [l for l in (result.stderr or result.stdout).splitlines() if "error" in l.lower()]
    return (lines[-1] if lines else "unknown error")[-300:]
