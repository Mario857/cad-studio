"""./cad library: what is prepared for the upload."""
import json
import zipfile

import pytest

from cadstudio import library as L

DOC = '"""hook: holds one coat.\n\nMore text.\nKnown flaw: scratches the door\n"""\n'


@pytest.fixture
def parts(tmp_path, monkeypatch):
    from PIL import Image

    models = tmp_path / "models"
    monkeypatch.setattr(L, "MODELS_DIR", models)
    monkeypatch.setattr(L, "TARGET", tmp_path / "library")
    monkeypatch.setattr(L, "model_dir", lambda name: next(models.glob(f"*/{name}"), models / name))

    def make(name, category="home", printed=True):
        out = models / category / name / "out"
        out.mkdir(parents=True)
        (out.parent / "model.py").write_text(DOC.replace("hook", name, 1))
        Image.new("RGB", (880, 900), "white").save(out / "preview.png")
        slicing = {"name": "slice", "facts": {"grams": 12.4, "seconds": 1800, "preset": "0.20mm Standard + Generic PETG @BBL H2C"}}
        (out / "report.json").write_text(json.dumps({"checks": [slicing, {"name": "mesh", "facts": {"bbox_mm": [10.2, 20, 30]}}]}))
        if printed:
            with zipfile.ZipFile(out / f"{name}.3mf", "w") as archive:
                archive.writestr("3D/3dmodel.model", "shape")
                archive.writestr("Metadata/plate_1.gcode", "G1 " * 100)
        return out

    return make


def uploads():
    return [file for call in json.loads((L.TARGET / "upload.json").read_text()) for file in call]


def test_add_prepares_files_and_one_line(parts):
    parts("hook"), parts("other")
    done = L.prepare("add", ["hook"])
    row = json.loads(done["rows"])
    assert (row["name"], row["category"], row["text"], row["flaw"]) == ("hook", "home", "Holds one coat.", "scratches the door")
    assert (row["material"], row["grams"], row["minutes"], row["size"]) == ("PETG", 12, 30, [10, 20, 30])
    assert [f["as"] for f in uploads()] == [f"parts/hook/{n}" for n in ("hook.3mf", "model.py", "picture.webp", "thumb.webp")]


def test_new_library_leaves_the_examples_out_and_sends_the_page_last(parts):
    parts("hook"), parts("demo", category="examples")
    L.prepare("new", [])
    assert [f["as"] for f in uploads()][-2:] == ["parts.json", "index.html"]
    text = (L.TARGET / "parts.json").read_text()
    assert [row["name"] for row in json.loads(text)] == ["hook"]
    # adding a part later is one text replacement: the opening line must be unique and the result valid
    assert text.count("[\n") == 1 and len(json.loads(text.replace("[\n", '[\n{"name": "x"},\n'))) == 2


def test_part_without_print_file_or_unknown_is_refused(parts):
    parts("hook", printed=False)
    with pytest.raises(L.LibraryError, match="no print file"):
        L.prepare("add", ["hook"])
    with pytest.raises(L.LibraryError, match="no such model: nope"):
        L.prepare("add", ["nope"])


def test_huge_print_file_is_stored_without_toolpaths(parts, monkeypatch):
    parts("hook")
    monkeypatch.setattr(L, "MAX_FILE", 100)
    assert json.loads(L.prepare("add", ["hook"])["rows"])["unsliced"]
    stored = next(f["path"] for f in uploads() if f["as"].endswith(".3mf"))
    assert zipfile.ZipFile(stored).namelist() == ["3D/3dmodel.model"]


def test_batches_respect_the_limits(tmp_path, monkeypatch):
    monkeypatch.setattr(L, "MAX_BATCH", 25)
    files = []
    for i in range(5):
        (tmp_path / str(i)).write_text("x" * 10)
        files.append((str(i), tmp_path / str(i)))
    assert [len(call) for call in L.batches(files)] == [2, 2, 1]
