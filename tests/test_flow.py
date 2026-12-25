"""Docstring tags and print log: the parts of the flow that decide what counts as proven."""

import pytest

from cadstudio import __main__ as cli
from cadstudio.lifecycle import log_ok

DOC = '"""x: test\nDimensions:\n  {line}\nAssumptions: none\nRisks: none\n"""\n'


@pytest.mark.parametrize("line, status", [
    ("rod 19.0  MEASURED (user, calipers)", "OK"),
    ("screw M4  STANDARD (ISO 7046)", "OK"),
    ("plate 8.0  DESIGN (adequate strength)", "OK"),
    ("plate 8.0  MEASURED (adequate strength)", "WARN"),
    ("cord 8-15  MEASURED (typical household range)", "WARN"),
    ("cord 8-15  UNVERIFIED (typical household range)", "WARN"),
])
def test_spec_tags(tmp_path, monkeypatch, line, status):
    (tmp_path / "model.py").write_text(DOC.format(line=line))
    monkeypatch.setattr(cli, "model_dir", lambda _name: tmp_path)
    assert cli.spec_check("x").status == status


@pytest.mark.parametrize("entries, expected", [
    (["2026-12-25 ok slides on, SLOT_W = 12.0"], True),
    (["2026-12-25 fail first one was not ok"], False),
    (["2026-12-20 ok fits", "2026-12-25 tweak now too loose"], False),
    (["2026-12-20 fail snapped", "2026-12-25 ok"], True),
])
def test_last_log_entry_decides(tmp_path, entries, expected):
    (tmp_path / "PRINTLOG.md").write_text("# x\n\n" + "".join(f"- {e}\n" for e in entries))
    assert log_ok(tmp_path) is expected
