from __future__ import annotations

import os
import platform
import tomllib
from dataclasses import dataclass
from functools import cache
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MODELS_DIR = Path(os.environ.get("CAD_MODELS_DIR") or REPO / "models")
CONFIG_FILE = REPO / "config" / "printer.toml"
PRINTERS_DIR = REPO / "config" / "printers"
FILAMENTS_FILE = REPO / "config" / "filaments.toml"
AUTO = "auto"  # materials[F]["filament"] when nothing is configured: profiles.py looks for a compatible system preset
CACHE_DIR = Path(os.environ.get("CAD_CACHE_DIR", Path.home() / ".cache" / "cad-studio"))

MAC_APP = Path("/Applications/BambuStudio.app")
LINUX_SLICER_DIR = CACHE_DIR / "bambu-studio"


_selected: str | None = None  # set by use_printer()


def _toml(path: Path) -> dict:
    with path.open("rb") as handle:
        return tomllib.load(handle)


def printers() -> list[str]:
    return sorted(path.stem for path in PRINTERS_DIR.glob("*.toml"))


def _known_printer(name: str) -> str:
    # SystemExit: a typo in --printer or CAD_PRINTER ends the command with one line instead of a traceback.
    if name not in printers():
        raise SystemExit(f"unknown printer {name!r}; known: {', '.join(printers())}")
    return name


@cache
def default_printer() -> str:
    return _toml(CONFIG_FILE)["default"]


def printer_id() -> str:
    return _selected or _known_printer(os.environ.get("CAD_PRINTER") or default_printer())


def use_printer(name: str | None) -> None:
    """Select the printer for this process (None = CAD_PRINTER, else the default)."""
    global _selected
    _selected = _known_printer(name) if name else None


def settings(printer: str | None = None) -> dict:
    """Shared config merged with the selected printer's; cached per printer, so use_printer() works at any time."""
    return _load(printer or printer_id())


def _own_filaments(families: set[str]) -> dict:
    """filaments.toml, refusing misspelt tables and families: ignoring one would silently slice for another filament."""
    tables = _toml(FILAMENTS_FILE) if FILAMENTS_FILE.exists() else {}
    for printer, chosen in tables.items():
        _known_printer(printer)
        if unknown := set(chosen) - families:
            raise SystemExit(f"{FILAMENTS_FILE.name} [{printer}]: unknown material {', '.join(sorted(unknown))}; "
                             f"known: {', '.join(sorted(families))}")
    return tables


@cache
def _load(printer: str) -> dict:
    merged = _toml(CONFIG_FILE)
    own = _toml(PRINTERS_DIR / f"{printer}.toml")
    filaments = {**own.pop("filaments", {}), **_own_filaments(set(merged["materials"])).get(printer, {})}
    for family, entry in merged["materials"].items():
        entry["filament"] = filaments.get(family, AUTO)
    own["printer"]["id"] = printer
    return {**merged, **own}


def audit_cfg() -> dict:
    return settings()["audit"]


def printer_cfg() -> dict:
    return settings()["printer"]


@dataclass(frozen=True)
class SlicerInstall:
    binary: Path
    profiles: Path


def slicer_install() -> SlicerInstall | None:
    override = os.environ.get("CAD_SLICER_BIN")
    if override:
        binary = Path(override)
        profiles = Path(os.environ.get("CAD_SLICER_PROFILES", binary.parent.parent / "Resources/profiles/BBL"))
        return SlicerInstall(binary, profiles) if binary.exists() else None
    if platform.system() == "Darwin":
        install = SlicerInstall(MAC_APP / "Contents/MacOS/BambuStudio", MAC_APP / "Contents/Resources/profiles/BBL")
    else:
        root = LINUX_SLICER_DIR / "squashfs-root"
        install = SlicerInstall(root / "AppRun", root / "resources/profiles/BBL")
    return install if install.binary.exists() and install.profiles.exists() else None


def slug(name: str) -> str:
    """`<category>/<name>` or `<name>` -> `<name>`: use it for every output file name."""
    return name.split("/")[-1]


def print_file(name: str) -> str:
    """File name of the sliced plate: `<name>.3mf` for the default printer, `<name>.<printer>.3mf` for another."""
    suffix = "" if printer_id() == default_printer() else f".{printer_id()}"
    return f"{slug(name)}{suffix}.3mf"


def model_dir(name: str) -> Path:
    """models/<category>/<name>; `name` may also be `<category>/<name>`."""
    direct = MODELS_DIR / name
    if (direct / "model.py").exists():
        return direct
    found = sorted(MODELS_DIR.glob(f"*/{name}"))
    return found[0] if found else direct


def out_dir(name: str) -> Path:
    path = model_dir(name) / "out"
    path.mkdir(parents=True, exist_ok=True)
    return path


def work_dir(name: str) -> Path:
    path = out_dir(name) / ".work"
    path.mkdir(parents=True, exist_ok=True)
    return path
