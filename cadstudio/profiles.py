"""Slicer presets: only the ones Bambu Studio ships. A material is always its "Generic <material>" preset for the printer."""

from __future__ import annotations

import json
import re
from functools import cache
from pathlib import Path

from .config import printer_cfg, printer_id, settings, slicer_install

NIL = "nil"


class PresetError(Exception):
    pass


def system_dir() -> Path | None:
    install = slicer_install()
    return install.profiles if install else None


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
    path = system / kind / f"{name}.json" if system else None
    if path is None or not path.exists():
        raise PresetError(f"{kind} preset not found in Bambu Studio: {name!r}")
    leaf = json.loads(path.read_text())
    parent = leaf.pop("inherits", None)
    base = flatten(kind, parent, system) if parent else {}
    merged = merge(base, leaf)
    merged.setdefault("type", kind)
    merged.setdefault("instantiation", "true")
    return merged


def compatible(preset: dict, machine: str) -> bool:
    printers = preset.get("compatible_printers") or []
    return not printers or machine in printers


def family_of(material: str) -> str:
    """"ABS" -> "ABS"; a product or brand name counts as its family: "PLA-MATTE" -> "PLA", "Acme PETG HF" -> "PETG"."""
    table = settings()["materials"]
    words = [word for word in re.split(r"[^A-Z]+", material.upper()) if word]
    found = next((word for word in words if word in table), None)
    if found is None:
        raise PresetError(f"unknown material {material!r}: use one of {', '.join(table)}")
    return found


@cache
def _generic(family: str, machine: str, system: Path) -> str | None:
    """Found by `compatible_printers`, because printers share presets (a P1S uses X1C ones) and names follow no rule."""
    for path in sorted((system / "filament").glob(f"Generic {family}*.json")):
        if path.stem.split(" @")[0] == f"Generic {family}":
            preset = flatten("filament", path.stem, system)
            if preset["instantiation"] == "true" and machine in (preset.get("compatible_printers") or []):
                return path.stem
    return None


def filament_preset(family: str) -> str:
    system = system_dir()
    if system is None:
        return f"Generic {family}"
    found = _generic(family, printer_cfg()["machine"], system)
    if found is None:
        raise PresetError(f"Bambu Studio has no generic {family} preset for the {printer_id()}: choose another material or printer")
    return found


def resolve_material(material: str) -> tuple[str, str]:
    """META material → (family, filament preset name for the selected printer)."""
    family = family_of(material)
    return family, filament_preset(family)


def resolve_quality(quality: str) -> tuple[str, str, dict]:
    """META quality → (key, process preset name, overrides)."""
    qualities = settings()["qualities"]
    if quality not in qualities:
        raise PresetError(f"unknown quality {quality!r}: use one of {', '.join(qualities)}")
    return quality, qualities[quality], settings().get("quality_overrides", {}).get(quality, {})


def density(material: str) -> float:
    return float(settings()["materials"][family_of(material)]["density"])
