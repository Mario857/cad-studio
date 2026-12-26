"""The CLI's promises: honest readiness, no stale print files, recheck of many models."""

import json
import os
import shutil
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from cadstudio import __main__ as cli
from cadstudio import build, config, slicer
from cadstudio.report import AUDIT_VERSION, Check, Report

BOX = '''"""{name}: test block.
Dimensions: side 20.0  DESIGN
Assumptions: none
Loads: none
Risks: none
"""
from build123d import *
META = dict(material="PLA")
def build():
    {body}
'''


@pytest.fixture
def repo(tmp_path, monkeypatch):
    models = tmp_path / "models"
    monkeypatch.setattr(config, "MODELS_DIR", models)
    monkeypatch.setattr(cli, "MODELS_DIR", models)

    def add(key, body="return Box(20, 20, 20)"):
        folder = models / key
        (folder / "out").mkdir(parents=True)
        (folder / "model.py").write_text(BOX.format(name=folder.name, body=body))
        return folder

    return SimpleNamespace(models=models, add=add)


def run(monkeypatch, *argv):
    monkeypatch.setattr("sys.argv", ["cad", *argv])
    return cli.main()


def print_file(folder, age_s):
    """An older .3mf, `age_s` seconds older (negative: newer) than model.py."""
    path = folder / "out" / f"{folder.name}.3mf"
    path.write_text("old")
    stamp = (folder / "model.py").stat().st_mtime - age_s
    os.utime(path, (stamp, stamp))
    return path


@pytest.mark.parametrize("checks, expected", [
    ([("mesh", "OK"), ("slice", "OK")], "ready to print: yes"),
    ([("walls", "WARN"), ("slice", "WARN")], "ready to print: yes"),
    ([("mesh", "OK")], "ready to print: no — not sliced"),
    ([("spec", "WARN"), ("cuts", "WARN"), ("slice", "SKIP")], "ready to print: no — spec, cuts, not sliced"),
    ([("strength", "WARN"), ("slice", "FAIL")], "ready to print: no — slice FAIL, strength"),
])
def test_readiness_everywhere(tmp_path, checks, expected):
    report = Report("x", [Check(name, status, "") for name, status in checks])
    report.write(tmp_path)
    saved = json.loads((tmp_path / "report.json").read_text())
    assert expected in report.terminal().splitlines()[1]
    assert f"{expected} (audit v{AUDIT_VERSION})" in (tmp_path / "report.md").read_text()
    assert saved["ready"] is expected.endswith("yes") and saved["audit_version"] == AUDIT_VERSION


@pytest.mark.parametrize("flags, warn, code", [
    (["--no-slice"], "spec", 0),
    (["--no-slice", "--strict"], "spec", 1),
    (["--no-slice", "--strict"], "walls", 0),
    (["--strict"], "walls", 1),  # not sliced although slicing was asked for
])
def test_strict(repo, monkeypatch, flags, warn, code):
    repo.add("home/box")
    monkeypatch.setattr(cli, "run_check", lambda name, **_: Report(name, [Check(warn, "WARN", ""), Check("slice", "SKIP", "")]))
    assert run(monkeypatch, "check", "box", *flags) == code


def test_missing_slicer_fails_and_drops_old_print_file(repo, monkeypatch):
    old = print_file(repo.add("home/box"), -10)
    monkeypatch.setattr(slicer, "ensure_installed", lambda: None)
    report = cli.run_check("box", do_slice=True, do_preview=False)
    assert report.verdict == "FAIL" and "slice FAIL" in report.open_items()
    assert not old.exists() and "print" not in report.files


def test_failed_build_drops_old_print_file_only_when_slicing(repo):
    old = print_file(repo.add("home/box", "return 1 / 0"), 10)
    cli.run_check("box", do_slice=False, do_preview=False)
    assert old.exists()
    cli.run_check("box", do_slice=True, do_preview=False)
    assert not old.exists()


@pytest.mark.parametrize("age_s, label", [(10, "outdated"), (-10, "print")])
def test_no_slice_keeps_print_file(repo, age_s, label):
    old = print_file(repo.add("home/box"), age_s)
    report = cli.run_check("box", do_slice=False, do_preview=False)
    assert old.exists() and {"outdated", "print"} & set(report.files) == {label}
    assert ("outdated" in next(c.summary for c in report.checks if c.name == "slice")) is (label == "outdated")


def test_category_name_uses_plain_file_names(repo, monkeypatch):
    folder = repo.add("home/box")
    real_build, seen = build.build, []
    monkeypatch.setattr(build, "build", lambda name: real_build(name.split("/")[-1]))  # build.py has its own test

    def fake_slice(name, _meta, _plan, _work, out):
        seen.append(name)
        (out / f"{name}.3mf").write_text("new")
        return Check("slice", "OK", "sliced", {"grams": 10.0, "seconds": 600})

    monkeypatch.setattr(slicer, "slice_model", fake_slice)
    report = cli.run_check("home/box", do_slice=True, do_preview=False)
    assert seen == ["box"] and report.files["print"].endswith("home/box/out/box.3mf")
    assert (folder / "out" / "box.3mf").exists() and report.readiness() == "ready to print: yes"


def test_unknown_model_creates_no_folder(repo, monkeypatch):
    repo.add("home/box")
    assert run(monkeypatch, "check", "bxo", "--no-slice") == 1
    assert not (repo.models / "bxo").exists()


def test_cuts_are_reported():
    assert cli.cuts_check(SimpleNamespace()) is None
    check = cli.cuts_check(SimpleNamespace(cut_notes=["a", "b", "c", "d"]))
    assert (check.name, check.status) == ("cuts", "WARN") and check.summary.endswith("a; b; c (+1 more)")



def test_recheck(repo, monkeypatch, capsys):
    good = repo.add("home/good")
    repo.add("home/bad", "return Box(20, 20, 0.3)")
    repo.add("home/crash")
    old = print_file(good, 10)
    real = cli.run_check

    def fragile(name, **kwargs):
        if name.endswith("crash"):
            raise RuntimeError("boom")
        return real(name, **kwargs)

    monkeypatch.setattr(cli, "run_check", fragile)
    assert run(monkeypatch, "recheck") == 1
    out = capsys.readouterr().out
    assert "home/good" in out and "CRASH -: RuntimeError: boom" in out
    assert "3 models: 1 PASS (1 with nothing open), 1 FAIL, 1 crashed; 3 checked" in out
    assert old.exists() and [p.name for p in (good / "out").iterdir()] == ["good.3mf"]

    run(monkeypatch, "recheck", "--stale")
    assert "; 1 checked" in capsys.readouterr().out  # only the crash is tried again
    (good / "model.py").write_text((good / "model.py").read_text() + "# changed\n")
    run(monkeypatch, "recheck")
    assert "; 2 checked" in capsys.readouterr().out
    monkeypatch.setattr(cli, "AUDIT_VERSION", AUDIT_VERSION + 1)
    run(monkeypatch, "recheck")
    assert "; 3 checked" in capsys.readouterr().out


def test_recheck_names_and_all(repo, monkeypatch, capsys):
    repo.add("home/good")
    assert run(monkeypatch, "recheck", "good") == 0
    assert run(monkeypatch, "recheck", "home/good") == 0
    assert "unchanged since last recheck" in capsys.readouterr().out
    assert run(monkeypatch, "recheck", "--all") == 0
    assert "; 1 checked" in capsys.readouterr().out
    assert run(monkeypatch, "recheck", "nope") == 2


def test_recheck_in_processes(repo):
    repo.add("home/one")
    repo.add("home/two", "raise SystemExit(3)")
    done = subprocess.run([cli.sys.executable, "-m", "cadstudio", "recheck", "--jobs", "2"], cwd=cli.REPO, text=True,
                          capture_output=True, env={**os.environ, "CAD_MODELS_DIR": str(repo.models)})
    assert "2 models: 1 PASS (1 with nothing open), 0 FAIL, 1 crashed" in done.stdout, done.stderr


def test_list_shows_readiness_only_while_it_holds(repo, monkeypatch, capsys):
    folder = repo.add("home/box")
    report = Report("box", [Check("slice", "OK", "")], source=cli.source_hash("home/box"))
    report.write(folder / "out")
    run(monkeypatch, "list")
    assert "ready:yes" in capsys.readouterr().out
    (folder / "model.py").write_text((folder / "model.py").read_text() + "# changed\n")
    run(monkeypatch, "list")
    assert "ready:- " in capsys.readouterr().out


@pytest.mark.parametrize("command", [["check", "box"], ["recheck"], ["preview", "box"], ["render", "box"], ["materials"]])
def test_printer_is_selected_first(repo, monkeypatch, command):
    calls = []
    monkeypatch.setattr(cli, "use_printer", calls.append)
    monkeypatch.setattr(cli, f"cmd_{command[0]}", lambda _args: len(calls))
    assert run(monkeypatch, *command, "--printer", "p1s") == 1 and calls == ["p1s"]


def test_new_warns_about_similar_name(repo, monkeypatch, capsys):
    repo.add("home/wall-hook")
    assert run(monkeypatch, "new", "wall-hooks", "--category", "home") == 0
    out = capsys.readouterr().out
    assert "home/wall-hook" in out.splitlines()[0] and "created" in out
    run(monkeypatch, "new", "soap-dish")
    assert "WARN" not in capsys.readouterr().out


@pytest.fixture
def git_repo(tmp_path):
    """check-changed.sh in a throwaway repo, with a ./cad that only echoes its arguments."""
    def git(*args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=tmp_path, check=True,
                       capture_output=True)

    (tmp_path / "scripts").mkdir()
    shutil.copy(Path(cli.REPO) / "scripts" / "check-changed.sh", tmp_path / "scripts")
    (tmp_path / "cad").write_text('#!/bin/sh\necho "cad $*"\ncase "$2" in *bad*) exit 1;; esac\n')
    (tmp_path / "cad").chmod(0o755)
    git("init", "-q", "-b", "main")
    git("add", ".")
    git("commit", "-qm", "base")

    def change(*keys, text="x"):
        for key in keys:
            (tmp_path / "models" / key).mkdir(parents=True, exist_ok=True)
            (tmp_path / "models" / key / "model.py").write_text(text)
        git("add", ".")
        git("commit", "-qm", "change")

    def script(base):
        return subprocess.run(["bash", "scripts/check-changed.sh", base], cwd=tmp_path, capture_output=True, text=True)

    return SimpleNamespace(change=change, script=script)


def test_check_changed_bad_base_is_loud(git_repo):
    done = git_repo.script("origin/nope")
    assert done.returncode == 2 and "origin/nope" in done.stderr


def test_check_changed_summary(git_repo):
    assert git_repo.script("HEAD").returncode == 0
    git_repo.change("home/good", "pet/bad")
    done = git_repo.script("HEAD~1")
    assert done.returncode == 1 and "cad check home/good --no-slice" in done.stdout
    assert "2 model(s) checked against HEAD~1, 1 not ready\n  pet/bad" in done.stdout


def test_check_changed_is_strict_for_new_and_probed_models_only(git_repo):
    git_repo.change("home/old")
    assert "--strict" in git_repo.script("HEAD~1").stdout  # new model
    git_repo.change("home/old", text="y")
    assert "--strict" not in git_repo.script("HEAD~1").stdout  # only touched
    git_repo.change("home/old", text="META = dict(probes=[*screw_probes(*S)])")
    assert "--strict" in git_repo.script("HEAD~1").stdout  # brought up to standard


@pytest.mark.parametrize("text, strict", [
    ('META = dict(\n    material="PLA",\n    probes=[\n        *screw_probes(*S, what="top"),\n    ],\n)', True),  # the usual layout
    ('META = dict(material="PLA",\n            probes=[  # what it must do\n                dict(kind="hole")])', True),
    ('META = {\n    "probes": [\n        dict(kind="free"),\n    ],\n}', True),
    ("META = dict(probes=PROBES)", True),
    ('META = dict()\nMETA["probes"] = [\n    dict(kind="solid")]', True),
    ("META = dict(material='PLA',\n    probes=[\n    ],\n)", False),
    ("META = dict(probes=[])  # probes=[dict(kind='hole')] later", False),
    ('"""probes=[\n  dict(kind="hole")]"""\nMETA = dict(material="PLA")', False),  # only talks about them
    ("META = dict(probes=[\n", True),  # does not parse: not a reason to look less closely
])
def test_check_changed_sees_probes_however_they_are_written(git_repo, text, strict):
    git_repo.change("home/old")
    git_repo.change("home/old", text=text)
    done = git_repo.script("HEAD~1")
    assert ("cad check home/old --no-slice --no-preview --strict" in done.stdout) is strict, done.stdout + done.stderr


@pytest.mark.parametrize("before, after, code", [("spec", "spec", 0), ("spec", "spec,strength", 1), ("probe,spec", "spec", 0),
                                                 ("build FAIL", "build FAIL", 1), ("", "spec", 1)])
def test_check_changed_excuses_only_what_was_open_before(git_repo, tmp_path, before, after, code):
    """The stub reports the model's comment as its open items."""
    (tmp_path / "cad").write_text("""#!/bin/sh
items=$(sed -n 's/^# *//p' "models/$2/model.py" | sed 's/[^,][^,]*/"&"/g')
mkdir -p "models/$2/out"
echo "{\\"open\\": [$items]}" > "models/$2/out/report.json"
[ -z "$items" ]
""")
    probes = "\nMETA = dict(probes=[1])"
    git_repo.change("home/old", text=f"# {before}{probes}")
    git_repo.change("home/old", text=f"# {after}{probes}\nX = 1")
    done = git_repo.script("HEAD~1")
    assert done.returncode == code, done.stdout + done.stderr
    assert not (tmp_path / "models" / "home" / "zz-before").exists()


def test_check_changed_takes_the_commit_before_a_push(git_repo):
    """CI on a push to the default branch: base = the old tip; for a new branch GitHub sends zeros."""
    git_repo.change("home/old")
    git_repo.change("pet/bad")
    done = git_repo.script("0" * 40)
    assert done.returncode == 1 and "1 model(s) checked against HEAD~1" in done.stdout and "home/old" not in done.stdout


def test_ci_audits_models_on_pull_requests_and_pushes_to_the_default_branch():
    workflow = (Path(cli.REPO) / ".github" / "workflows" / "test.yml").read_text()
    assert "on: [push, pull_request]" in workflow and "default_branch" in workflow and "github.event.before" in workflow


def test_big_first_print_is_advice_not_a_blocker():
    report = Report("x", [Check("cost", "WARN", "56 g"), Check("slice", "OK", "")])
    assert report.readiness().startswith("ready to print: yes") and "test piece" in report.readiness()
