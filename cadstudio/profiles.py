"""Preset resolution: repo `profiles/` (your Bambu Studio user presets) first, then Bambu system presets."""

from __future__ import annotations

import json
import re
import shutil
from functools import cache
from pathlib import Path

from .config import AUTO, REPO, printer_cfg, printer_id, printers, settings, slicer_install

USER_PROFILES = REPO / "profiles"
BAMBU_USER_DIR = Path.home() / "Library/Application Support/BambuStudio/user"
KINDS = ("filament", "process")
NIL = "nil"
DEFAULT_DENSITY = 1.25
VENDORS = ("Bambu", "Generic")  # system presets to pick from, best first
# What a process preset of another printer still says about the part; its speeds belong to that printer.
CARRIED = ("wall_loops", "sparse_infill_density", "sparse_infill_pattern", "top_shell_layers", "bottom_shell_layers")


class PresetError(Exception):
    pass


@cache
def user_index(kind: str) -> dict[str, Path]:
    folder = USER_PROFILES / kind
    if not folder.exists():
        return {}
    return {json.loads(path.read_text())["name"]: path for path in sorted(folder.glob("*.json"))}


def system_dir() -> Path | None:
    install = slicer_install()
    return install.profiles if install else None


def preset_path(kind: str, name: str, system: Path | None) -> Path | None:
    if name in user_index(kind):
        return user_index(kind)[name]
    if system and (system / kind / f"{name}.json").exists():
        return system / kind / f"{name}.json"
    return None


def merge(parent: dict, child: dict) -> dict:
    """Child overrides parent; per-extruder-variant list entries of "nil" keep the parent's value (or stay "nil")."""
    merged = dict(parent)
    for key, value in child.items():
        inherited = parent.get(key)
        if isinstance(value, list) and NIL in value and isinstance(inherited, list):
            value = [inherited[i] if v == NIL and i < len(inherited) else v for i, v in enumerate(value)]
        merged[key] = value
    return merged


def flatten(kind: str, name: str, system: Path | None = None) -> dict:
    """The CLI ignores `inherits` for files passed on the command line, so resolve the chain here."""
    system = system or system_dir()
    if kind == "machine":
        path = system / kind / f"{name}.json" if system else None
    else:
        path = preset_path(kind, name, system)
    if path is None or not path.exists():
        raise PresetError(f"{kind} preset not found: {name!r} (./cad materials lists options)")
    leaf = json.loads(path.read_text())
    parent = leaf.pop("inherits", None)
    base = flatten(kind, parent, system) if parent else {}
    merged = merge(base, leaf)
    merged.setdefault("type", kind)
    merged.setdefault("instantiation", "true")
    return merged


def known(kind: str, name: str) -> bool:
    system = system_dir()
    return preset_path(kind, name, system) is not None or system is None


def product_of(preset: str) -> str:
    """Product line without vendor and printer: "Bambu PETG HF @BBL X1C" -> "PETG HF"."""
    product = preset.split(" @")[0]
    for vendor in VENDORS:
        product = product.removeprefix(f"{vendor} ")
    return product


def fits_printer(kind: str, name: str) -> bool:
    """False only when the preset is known to be for other printers; what cannot be read is reported by the slicer."""
    try:
        return compatible(flatten(kind, name), printer_cfg()["machine"])
    except PresetError:
        return True


@cache
def system_filament(products: tuple[str, ...], machine: str, system: Path) -> str | None:
    """Bambu's preset of the first product line that lists `machine`, else the generic one. Read from
    `compatible_printers`, because printers share presets (a P1S uses X1C ones) and names do not follow a rule."""
    paths = sorted((system / "filament").glob("*.json"))
    for vendor in VENDORS:
        for product in products:
            for path in paths:
                if path.stem.split(" @")[0] != f"{vendor} {product}":
                    continue
                preset = flatten("filament", path.stem, system)
                if preset["instantiation"] == "true" and machine in (preset.get("compatible_printers") or []):
                    return path.stem
    return None


def family_of(material: str) -> str | None:
    """Material family (key of [materials]) of a family name or a filament preset name."""
    table = settings()["materials"]
    if material.upper() in table:
        return material.upper()
    product = product_of(material)
    named = next((key for key, entry in table.items() if product in entry["products"]), None)
    if named:
        return named
    try:
        kind = flatten("filament", material).get("filament_type", [""])[0].upper()
        return next((key for key in (kind, kind.split("-")[0]) if key in table), None)
    except PresetError:
        words = set(re.split(r"[^A-Z0-9]+", material.upper()))
        return next((key for key in sorted(table, key=len, reverse=True) if set(key.split("-")) <= words), None)


def family_filament(family: str) -> str:
    """filaments.toml, else the printer's default (settings() merged both), else a compatible system preset."""
    entry, system = settings()["materials"][family], system_dir()
    if entry["filament"] != AUTO or system is None:
        return entry["filament"]
    found = system_filament(tuple(entry["products"]), printer_cfg()["machine"], system)
    if found is None:
        raise PresetError(f"Bambu Studio has no {family} preset for {printer_cfg()['machine']}: choose another material or "
                          f"printer, or name a preset in config/filaments.toml [{printer_id()}]")
    return found


def resolve_material(material: str) -> tuple[str, str]:
    """META material → (family or preset name, filament preset name for the selected printer)."""
    if material.upper() in settings()["materials"]:
        return material.upper(), family_filament(material.upper())
    if not known("filament", material):
        raise PresetError(f"unknown material {material!r}; run ./cad materials")
    if fits_printer("filament", material):
        return material, material
    family = family_of(material)
    if family is None:
        raise PresetError(f"filament preset {material!r} is not for {printer_id()} and its material has no family to fall back to")
    return material, family_filament(family)


def resolve_quality(quality: str) -> tuple[str, str, dict]:
    """META quality → (key, process preset name, overrides)."""
    qualities = settings()["qualities"]
    if quality in qualities:
        return quality, qualities[quality], settings().get("quality_overrides", {}).get(quality, {})
    if not known("process", quality):
        raise PresetError(f"unknown quality {quality!r}; run ./cad materials")
    if fits_printer("process", quality):
        return quality, quality, {}
    preset = flatten("process", quality)
    return quality, qualities["standard"], {key: preset[key] for key in CARRIED if key in preset}


def replaced_presets(meta: dict) -> list[str]:
    """One note per preset named in META that was swapped because it belongs to another printer."""
    notes = []
    material, quality = meta["material"], meta["quality"]
    if material not in settings()["materials"] and resolve_material(material)[1] != material:
        notes.append(f"{material!r} is not for {printer_id()}: {family_of(material)} used")
    if quality not in settings()["qualities"] and resolve_quality(quality)[1] != quality:
        notes.append(f"{quality!r} is not for {printer_id()}: standard used with its walls and infill")
    return notes


def density(material: str) -> float:
    aliases = settings()["materials"]
    if material in aliases:
        return float(aliases[material]["density"])
    try:
        value = flatten("filament", material).get("filament_density", [DEFAULT_DENSITY])
        return float(value[0] if isinstance(value, list) else value)
    except (PresetError, TypeError, ValueError):
        return DEFAULT_DENSITY


def compatible(preset: dict, machine: str) -> bool:
    printers = preset.get("compatible_printers") or []
    return not printers or machine in printers


def printer_models() -> tuple[str, ...]:
    """Machine names of all configured printers without the nozzle: "Bambu Lab H2C "."""
    return tuple(re.sub(r"[\d.]+ nozzle$", "", settings(p)["printer"]["machine"]) for p in printers())


def sync_from_bambu() -> tuple[list[str], list[str]]:
    """Copy user presets for the configured printers from the local Bambu Studio install into profiles/."""
    system = system_dir()
    if system is None or not BAMBU_USER_DIR.exists():
        raise PresetError("needs Bambu Studio on this machine (macOS user presets folder)")
    imported, skipped, models = [], [], printer_models()
    for kind in KINDS:
        target = USER_PROFILES / kind
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True)
        user_index.cache_clear()
        sources = sorted(p for p in BAMBU_USER_DIR.glob(f"*/{kind}/**/*.json"))
        for source in sources:
            shutil.copy2(source, target / source.name)
        user_index.cache_clear()
        for name, path in list(user_index(kind).items()):
            try:
                fits = flatten(kind, name, system).get("compatible_printers") or []
            except PresetError:
                fits = []
            if not any(printer.startswith(models) for printer in fits):
                path.unlink()
                skipped.append(f"{kind}: {name}")
            else:
                imported.append(f"{kind}: {name}")
        user_index.cache_clear()
    return imported, skipped
