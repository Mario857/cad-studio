"""`./cad library`: prepare finished parts for the print library, a Claude artifact that stores and shows them.

The repo keeps the tool, not the parts. Files for the upload are listed in .cache/library/upload.json, and Claude sends them with
its artifact tool (`library` skill); nothing is uploaded from here. Per part: print file, source, pictures, and one line in
parts.json. A new line goes to the top of that file and wins over an older one of the same name, so adding a part never
needs the rest of the list.
"""

from __future__ import annotations

import json
import re
import shutil
import zipfile
from datetime import date
from pathlib import Path

from .config import MODELS_DIR, REPO, model_dir
from .lifecycle import effective_status

TARGET = REPO / ".cache" / "library"
PAGE = Path(__file__).with_name("library.html")
MAX_FILE = 30_000_000    # the artifact service takes 32 MiB a file, 64 MiB and 256 files a call
MAX_BATCH = 55_000_000
MAX_FILES = 200
TEXT_LENGTH = 170


class LibraryError(Exception):
    pass


def summary(doc: str, name: str) -> str:
    """First paragraph of the docstring without the leading name, cut at a word."""
    text = re.sub(r"\s+", " ", re.split(r"\n\s*\n", doc.strip())[0])
    text = re.sub(rf"^{re.escape(name)}\s*[:,—-]+\s*", "", text)
    if len(text) > TEXT_LENGTH:
        text = text[:TEXT_LENGTH].rsplit(" ", 1)[0] + "…"
    return text[:1].upper() + text[1:]


def without_gcode(source: Path, target: Path) -> None:
    """The same project without its toolpaths: still opens in Bambu Studio, but has to be sliced there."""
    with zipfile.ZipFile(source) as old, zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as new:
        for item in old.infolist():
            if ".gcode" not in item.filename:
                new.writestr(item, old.read(item))


def picture(preview: Path, target: Path, thumb: Path | None = None) -> bool:
    """Smaller copy for the page; `thumb` = only the angled view, the lower left quarter of preview.png."""
    from PIL import Image

    if not preview.exists():
        return False
    with Image.open(preview) as image:
        image = image.convert("RGB")
        if thumb:
            width, height = image.size
            image.crop((0, height - width // 2, width // 2, height)).save(thumb, quality=72, method=6)
        image.thumbnail((900, 900))
        image.save(target, quality=72, method=6)
    return True


def entry(folder: Path) -> tuple[dict, list[tuple[str, Path]]]:
    """(record for parts.json, files as (path in the artifact, path on disk))."""
    name = folder.name
    prints = sorted((folder / "out").glob("*.3mf"))
    if not prints:
        raise LibraryError(f"{name}: no print file yet, run ./cad check {name} first")
    source = (folder / "model.py").read_text()
    doc = source.split('"""')[1] if source.count('"""') > 1 else ""
    flaw = re.search(r"^Known flaw:\s*(.+)$", doc, re.M)
    try:
        checks = {c["name"]: c.get("facts") or {} for c in json.loads((folder / "out" / "report.json").read_text())["checks"]}
    except (OSError, ValueError, KeyError):
        checks = {}
    cost, mesh = checks.get("slice", {}), checks.get("mesh", {})
    preset = re.search(r"\b(PLA|PETG|ABS|ASA|TPU|PC|PA)\d*\b", str(cost.get("preset", "")).split(" + ")[-1].upper())

    stage = TARGET / "files" / name
    stage.mkdir(parents=True, exist_ok=True)
    files, listed, unsliced = [], [], False
    for path in prints:
        if path.stat().st_size > MAX_FILE:
            without_gcode(path, stage / path.name)
            path, unsliced = stage / path.name, True
        files.append((f"parts/{name}/{path.name}", path))
        listed.append(path.name)
    sources = sorted(p for p in folder.iterdir() if p.is_file() and not p.name.startswith("."))
    files += [(f"parts/{name}/{p.name}", p) for p in sources]
    has_picture = picture(folder / "out" / "preview.png", stage / "picture.webp", stage / "thumb.webp")
    if has_picture:
        files += [(f"parts/{name}/{image}", stage / image) for image in ("picture.webp", "thumb.webp")]
    look = folder / "out" / "detail.png"
    if picture(look, stage / "look.webp"):
        files.append((f"parts/{name}/look.webp", stage / "look.webp"))
    record = dict(name=name, category=folder.parent.name, text=summary(doc, name), size=[round(v) for v in mesh.get("bbox_mm", [])],
                  material=preset.group(1) if preset else "", grams=round(cost.get("grams") or 0),
                  minutes=round((cost.get("seconds") or 0) / 60), printed=effective_status(folder) == "validated",
                  flaw=flaw.group(1).strip() if flaw else "", unsliced=unsliced, picture=has_picture, look=look.exists(),
                  prints=listed, source=[p.name for p in sources], updated=date.today().isoformat())
    return record, files


def batches(files: list[tuple[str, Path]]) -> list[list[dict]]:
    """Upload calls within the limits. The page and its list go last, so the list never names a file that is not there yet."""
    calls, size = [[]], 0
    for served, path in files:
        weight = path.stat().st_size
        if calls[-1] and (size + weight > MAX_BATCH or len(calls[-1]) >= MAX_FILES):
            calls.append([])
            size = 0
        calls[-1].append({"as": served, "path": str(path)})
        size += weight
    return calls


def rows_of(folders: list[Path]) -> tuple[str, list[tuple[str, Path]]]:
    files, rows = [], []
    for folder in folders:
        record, own = entry(folder)
        rows.append(json.dumps(record, ensure_ascii=False))
        files += own
    return ",\n".join(rows), files


def prepare(action: str, names: list[str]) -> dict:
    """`new`: a whole library with its page. `add`: only the parts, plus the line(s) for parts.json. `page`: only the page."""
    folders = [model_dir(n) for n in names] if names else sorted(p.parent for p in MODELS_DIR.glob("*/*/model.py")
                                                                if p.parent.parent.name != "examples")
    if missing := [f.name for f in folders if not (f / "model.py").exists()]:
        raise LibraryError(f"no such model: {', '.join(missing)}")
    if action != "page" and not folders:
        raise LibraryError("no parts in models/ yet")
    shutil.rmtree(TARGET, ignore_errors=True)
    TARGET.mkdir(parents=True)
    rows, files = rows_of(folders) if action != "page" else ("", [])
    if action == "new":
        (TARGET / "parts.json").write_text(f"[\n{rows}\n]\n")
        files.append(("parts.json", TARGET / "parts.json"))
    if action != "add":
        shutil.copy2(PAGE, TARGET / "index.html")
        files.append(("index.html", TARGET / "index.html"))
    calls = batches(files)
    (TARGET / "upload.json").write_text(json.dumps(calls, indent=1))
    return {"parts": len(folders) if action != "page" else 0, "calls": len(calls), "files": len(files), "rows": rows,
            "mb": sum(path.stat().st_size for _, path in files) / 1e6}
