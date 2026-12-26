"""./cad <command> — see `./cad -h`."""

from __future__ import annotations

import argparse
import ast
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

from .config import (MODELS_DIR, REPO, audit_cfg, model_dir, out_dir, settings, slicer_install, slug, use_printer,
                     work_dir)
from .config import print_file as print_file_name
from .report import AUDIT_VERSION, NOT_SLICED, Check, Report

TEMPLATE = REPO / "templates" / "model.py"
# Words that give away a chosen or guessed value behind a MEASURED tag.
NOT_MEASURED = re.compile(r"design|typical|adequate|structural|strength|common|average|estimate|assum|comfort", re.I)
TAG = re.compile(r"\b(?:MEASURED|STANDARD|DESIGN|UNVERIFIED)\b")
# The tag words used in a sentence ("no UNVERIFIED dims"), not on a dimension.
TAG_PROSE = re.compile(r"\b(?:no|not|nothing|zero|without) UNVERIFIED\b|\bUNVERIFIED (?:dim|item)\w*", re.I)
DIMENSION = re.compile(r"\d|length|width|height|depth|thick|diameter|radius|bore|slot|gap|jaw|clearance|pitch", re.I)
GAUGE = re.compile(r"-(?:fit-gauge|coupon)$")  # parts that exist to measure an UNVERIFIED dimension


def rel(path) -> str:
    try:
        return str(path.relative_to(REPO))
    except ValueError:
        return str(path)


def model_key(directory: Path) -> str:
    """`<category>/<name>`: unique, unlike the bare name."""
    return directory.relative_to(MODELS_DIR).as_posix()


def source_hash(name: str) -> str:
    return hashlib.sha256((model_dir(name) / "model.py").read_bytes()).hexdigest()[:16]


def cmd_new(args) -> int:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*(/[a-z0-9][a-z0-9-]*)?", args.name):
        print("name must be kebab-case: lowercase letters, digits, dashes")
        return 2
    if "/" not in args.name and list(MODELS_DIR.glob(f"*/{args.name}/model.py")):
        print(f"exists: {args.name}")
        return 1
    if "/" not in args.name:
        args.name = f"{args.category}/{args.name}"
    target = MODELS_DIR / args.name / "model.py"
    if target.exists():
        print(f"exists: {rel(target)}")
        return 1
    names = {path.parent.name: path.parent for path in MODELS_DIR.glob("*/*/model.py")}
    if similar := difflib.get_close_matches(slug(args.name), names, n=3, cutoff=0.8):
        print("WARN similar model exists, change that one instead? " + ", ".join(model_key(names[n]) for n in similar))
    target.parent.mkdir(parents=True)
    target.write_text(TEMPLATE.read_text().replace("{{NAME}}", slug(args.name)))
    print(f"created {rel(target)}")
    return 0


def spec_check(name: str) -> Check:
    """Docstring discipline: assumptions + risks stated, dimensions tagged, UNVERIFIED ones counted (fit-gauge gate)."""
    doc = ast.get_docstring(ast.parse((model_dir(name) / "model.py").read_text()), clean=False) or ""
    lines = [TAG_PROSE.sub("", line) for line in doc.splitlines()]
    tagged = [line for line in lines if TAG.search(line) and DIMENSION.search(line)]
    unverified = sum(line.count("UNVERIFIED") for line in tagged)
    mistagged = [line.strip() for line in tagged
                 if re.search(r"\bMEASURED\b", line) and "UNVERIFIED" not in line and NOT_MEASURED.search(line)]
    facts = {"unverified": unverified, "mistagged": len(mistagged)}
    gauge = GAUGE.search(slug(name))
    problems = []
    if missing := [k for k in ("Assumptions", "Risks") if k not in doc]:
        problems.append(f"docstring lacks {' + '.join(missing)}")
    if unverified and not gauge:
        problems.append(f"{unverified} UNVERIFIED dim(s): print a fit gauge/coupon first, ask user to confirm")
    if not tagged and not gauge:
        problems.append("no dimension is tagged MEASURED/STANDARD/DESIGN/UNVERIFIED")
    if mistagged:
        problems.append(f"{len(mistagged)} dim(s) tagged MEASURED but described as chosen/typical "
                        f"(e.g. '{mistagged[0][:60]}'): retag DESIGN if nothing mates with it, else UNVERIFIED")
    if problems:
        return Check("spec", "WARN", "; ".join(problems), facts)
    if gauge:
        return Check("spec", "OK", f"gauge: {unverified} UNVERIFIED dim(s) expected, assumptions+risks stated", facts)
    return Check("spec", "OK", "no UNVERIFIED dims, assumptions+risks stated", facts)


def cuts_check(result) -> Check | None:
    notes = getattr(result, "cut_notes", None) or []
    if not notes:
        return None
    more = f" (+{len(notes) - 3} more)" if len(notes) > 3 else ""
    return Check("cuts", "WARN", f"{len(notes)} cut(s) removed nothing: " + "; ".join(notes[:3]) + more,
                 {"cuts": len(notes)})


def run_check(name: str, do_slice: bool, do_preview: bool, do_sweep: bool = False) -> Report:
    from .build import BuildError, build
    from .gravity import plan_print, use_stability
    from .mesh_check import integrity, load_mesh, wall_thickness
    from .profiles import density

    report = Report(name)
    script = model_dir(name) / "model.py"
    out = script.parent / "out"
    print_file = out / print_file_name(name)
    if do_slice:  # whatever happens next, an older print file must not pass for this version
        print_file.unlink(missing_ok=True)
    try:
        result = build(name)
    except BuildError as error:
        report.add(Check("build", "FAIL", str(error)))
        return report
    source = script.read_text()
    report.source = source_hash(name)
    report.add(Check("build", "WARN" if result.notes else "OK", "; ".join(result.notes) or "B-rep valid"))
    report.files.update(stl=rel(result.stl), step=rel(result.step))

    if cuts := cuts_check(result):
        report.add(cuts)
    mesh = load_mesh(result.stl)
    if report.add(integrity(mesh, result.brep_valid, declared=len(result.parts) or 1)).status == "FAIL":
        return report
    from .lifecycle import cost_check, early_cost_check, status_check

    report.add(status_check(name, result.meta.get("status")))
    report.add(wall_thickness(mesh))
    report.add(spec_check(name))
    from .interference import check_fit

    if (fit := check_fit(result)):
        report.add(fit)
    from .probe import probe_check

    report.add(probe_check(result, source))
    from .assembled import assembled_check, missing_assembled
    from .build import load_module

    module, _ = load_module(name)
    if missing := missing_assembled(result.parts or result.pieces, result.meta, module):
        report.add(missing)
    elif assembled := assembled_check(module, result.parts):
        report.add(assembled)
    estimated_grams = mesh.volume / 1000 * density(result.meta["material"]) * audit_cfg()["fill_fraction"]
    use_index = len(report.checks)
    report.add(use_stability(mesh, result.meta, estimated_grams))

    plan, checks = plan_print(mesh, result.meta)
    report.checks += checks
    from .strength import strength_check

    report.add(strength_check(mesh, result.meta, plan, source))

    blocked = any(c.status == "FAIL" for c in report.checks)
    if do_slice and plan.chosen.fits and not blocked:
        from .slicer import slice_model

        sliced = slice_model(slug(name), result.meta, plan, work_dir(name), out)
        if sliced.status == "SKIP":  # slicing was asked for: no slicer means no print file, not a pass
            sliced = Check("slice", "FAIL", sliced.summary, sliced.facts)
        report.add(sliced)
        if sliced.facts.get("grams"):
            report.checks[use_index] = use_stability(mesh, result.meta, sliced.facts["grams"])
            report.add(cost_check(name, result.meta, report.checks, sliced))
        if print_file.exists():
            report.files["print"] = rel(print_file)
    else:
        reason = "--no-slice" if not do_slice else "fix FAILs first" if blocked else "does not fit bed"
        if print_file.exists():
            if print_file.stat().st_mtime < script.stat().st_mtime:
                reason += "; existing .3mf is outdated (older than model.py)"
                report.files["outdated"] = rel(print_file)
            elif not blocked:
                report.files["print"] = rel(print_file)
        report.add(Check("slice", "SKIP", reason))
        report.add(early_cost_check(name, result.meta, estimated_grams))
        from .slicer import enclosure_check

        if (unsuitable := enclosure_check(result.meta["material"])):
            report.add(unsuitable)

    if do_sweep:
        from .sweep import sweep_check

        report.add(sweep_check(name))

    from .detail import stale_check

    if stale := stale_check(name):
        report.add(stale)

    if do_preview:
        from .preview import render

        report.files["preview"] = rel(render(mesh, plan.mesh, out / "preview.png"))
    return report


def cmd_check(args) -> int:
    report = run_check(args.name, do_slice=not args.no_slice, do_preview=not args.no_preview, do_sweep=args.sweep)
    if (model_dir(args.name) / "model.py").exists():  # a mistyped name must not create a folder
        report.write(out_dir(args.name))
    print(report.terminal())
    still_open = [item for item in report.open_items() if not (args.no_slice and item == NOT_SLICED)]
    return 1 if report.verdict == "FAIL" or (args.strict and still_open) else 0


def recheck_file() -> Path:
    return MODELS_DIR.parent / ".cache" / "recheck.json"


def load_recheck() -> dict:
    try:
        return json.loads(recheck_file().read_text())
    except (OSError, ValueError):
        return {}


def save_recheck(cache: dict) -> None:
    path = recheck_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_suffix(".tmp")
    partial.write_text(json.dumps(cache, indent=0, sort_keys=True))
    partial.replace(path)


def is_current(entry: dict | None, name: str) -> bool:
    """Does a stored result (recheck cache or report.json) belong to today's model.py and today's audit?"""
    return bool(entry) and entry.get("audit_version") == AUDIT_VERSION and entry.get("source") == source_hash(name)


def crashed(reason: str) -> dict:
    return {"verdict": "CRASH", "open": [], "why": reason}


def audit_one(name: str) -> dict:
    """One model without slicing. Exports go to a temp folder, so the committed out/ files stay as they are."""
    import gc
    import tempfile

    from . import build as builder

    normal_out = builder.out_dir
    try:
        with tempfile.TemporaryDirectory() as scratch:
            def scratch_out(model: str) -> Path:
                (Path(scratch) / model).parent.mkdir(parents=True, exist_ok=True)
                return Path(scratch)

            builder.out_dir = scratch_out
            report = run_check(name, do_slice=False, do_preview=False)
        found = [c for c in report.checks if c.status in ("WARN", "FAIL")]
        fails = [c.summary.splitlines()[0] for c in found if c.status == "FAIL" and c.summary]
        return {"verdict": report.verdict, "open": [i for i in report.open_items() if i != NOT_SLICED],
                "why": fails[0] if fails else "", "audit_version": AUDIT_VERSION, "source": source_hash(name),
                "checks": {c.name: f"{c.status} {c.summary}" for c in found}}
    except (Exception, SystemExit) as error:  # one broken model must not stop the other 300
        return crashed(f"{type(error).__name__}: {error}".splitlines()[0])
    finally:
        builder.out_dir = normal_out
        gc.collect()  # OCC shapes sit in reference cycles


def audit_many(names: list[str], jobs: int, printer: str | None):
    if jobs < 2:
        for name in names:
            yield name, audit_one(name)
        return
    from concurrent.futures import ProcessPoolExecutor, as_completed
    from multiprocessing import get_context

    from cadstudio.__main__ import audit_one as task  # workers cannot import a function of a running `-m` module

    with ProcessPoolExecutor(jobs, get_context("spawn"), use_printer, (printer,)) as pool:
        futures = {pool.submit(task, name): name for name in names}
        for future in as_completed(futures):
            try:
                yield futures[future], future.result()
            except Exception as error:  # a worker was killed (native crash, out of memory)
                yield futures[future], crashed(f"{type(error).__name__}: worker died, retry with --jobs 1")


def recheck_line(name: str, entry: dict, note: str = "") -> str:
    why = f": {entry['why'][:100]}" if entry["why"] else ""
    return f"{name:<40} {entry['verdict']:<5} {', '.join(entry['open']) or '-'}{why}{note}"


def cmd_recheck(args) -> int:
    """Audit many models in one process (library start-up is paid once), results in .cache/recheck.json only."""
    import time
    from collections import Counter

    if args.names and (args.all or args.stale):
        print("give names, --all or --stale, not both")
        return 2
    if unknown := [n for n in args.names if not (model_dir(n) / "model.py").exists()]:
        print(f"no such model: {', '.join(unknown)}")
        return 2
    folders = [model_dir(n) for n in args.names] or sorted(p.parent for p in MODELS_DIR.glob("*/*/model.py"))
    names = list(dict.fromkeys(model_key(folder) for folder in folders))
    suffix = f"@{args.printer}" if args.printer else ""  # results of another printer are kept apart
    cache = load_recheck()
    todo = [n for n in names if args.all or not is_current(cache.get(n + suffix), n)]
    results = {n: cache[n + suffix] for n in names if n not in todo}
    if args.names:
        for name, entry in results.items():
            print(recheck_line(name, entry, " (unchanged since last recheck)"))
    start = time.monotonic()
    for name, entry in audit_many(todo, args.jobs, args.printer):
        results[name] = entry
        cache.pop(name + suffix, None)
        if entry["verdict"] != "CRASH":  # a crash is tried again next time
            cache[name + suffix] = entry
        save_recheck(cache)  # every time: an interrupted run continues where it stopped
        print(recheck_line(name, entry), flush=True)

    verdicts = Counter(entry["verdict"] for entry in results.values())
    clean = sum(entry["verdict"] == "PASS" and not entry["open"] for entry in results.values())
    print(f"{len(names)} models: {verdicts['PASS']} PASS ({clean} with nothing open), {verdicts['FAIL']} FAIL, "
          f"{verdicts['CRASH']} crashed; {len(todo)} checked in {time.monotonic() - start:.0f} s, "
          f"{len(names) - len(todo)} unchanged; not sliced")
    if reasons := Counter(item for entry in results.values() for item in entry["open"]).most_common():
        print("open: " + ", ".join(f"{item} {count}" for item, count in reasons))
    return 1 if verdicts["FAIL"] or verdicts["CRASH"] else 0


def cmd_probe(args) -> int:
    """Run functional probes (META probes, or the ones on the command line). Writes nothing."""
    from .build import BuildError, resolve_meta, load_module
    from .probe import ProbeError, label_of, parse, run

    try:
        probes = [parse(text) for text in args.probes]
        module, _ = load_module(args.name)
        meta = resolve_meta(module)
        shape = module.build()
        parts = list(shape) if isinstance(shape, (list, tuple)) else [shape]
        probes = probes or meta["probes"]
        if not probes:
            print("no META probes; pass some, e.g. \"hole:0,-1,20>0,9,20:4\" (kind:from>to:diameter)")
            return 2
        failed = 0
        for probe in probes:
            ok, detail = run(parts, probe)
            failed += not ok
            print(f"  {'OK' if ok else 'FAIL':<4} {label_of(probe)}: {detail}")
    except (BuildError, ProbeError) as error:
        print(f"probe FAIL: {error}")
        return 1
    return 1 if failed else 0


def cmd_preview(args) -> int:
    from .build import BuildError, build
    from .gravity import plan_print
    from .mesh_check import load_mesh
    from .preview import render

    try:
        result = build(args.name)
    except BuildError as error:
        print(f"build FAIL: {error}")
        return 1
    mesh = load_mesh(result.stl)
    plan, _ = plan_print(mesh, result.meta)
    print(rel(render(mesh, plan.mesh, out_dir(args.name) / "preview.png")))
    return 0


def cmd_render(args) -> int:
    """Blender review sheet: 8 ray-traced views incl. a section cut -> out/render.png (see render.py)."""
    from .build import BuildError, build
    from .gravity import plan_print
    from .mesh_check import load_mesh
    from .render import RenderError, render

    try:
        result = build(args.name)
    except BuildError as error:
        print(f"build FAIL: {error}")
        return 1
    mesh = load_mesh(result.stl)
    plan, _ = plan_print(mesh, result.meta)
    try:
        files = render(slug(args.name), mesh, plan.mesh, out_dir(args.name), work_dir(args.name) / "render",
                       cut=args.cut, hero=args.hero, tile_px=args.size, samples=args.samples)
    except RenderError as error:
        print(f"render FAIL: {error}")
        return 1
    print("\n".join(rel(path) for path in files))
    return 0


def cmd_detail(args) -> int:
    """Optional second step: a textured or sculpted version in Blender -> out/<name>-<look>.3mf (see detail.py)."""
    from .build import BuildError
    from .detail import DetailError, detail
    from .probe import ProbeError
    from .render import RenderError

    try:
        reports = detail(args.name, args.look, do_slice=not args.no_slice, do_picture=not args.no_picture)
    except (BuildError, DetailError, ProbeError, RenderError) as error:
        print(f"detail FAIL: {error}")
        return 1
    for report in reports:
        report.files = {label: rel(Path(path)) for label, path in report.files.items()}
        print(report.terminal())
    return 1 if any(report.verdict == "FAIL" for report in reports) else 0


def last_result(path: Path, cache: dict) -> tuple[str, str]:
    """(verdict, ready) from report.json, or from the last recheck when the report is older than model or audit."""
    name = model_key(path.parent)
    saved = path.parent / "out" / "report.json"
    report = json.loads(saved.read_text()) if saved.exists() else {}
    if is_current(report, name):
        return report["verdict"], "yes" if report["ready"] else "no"
    entry = cache.get(name)
    if is_current(entry, name):
        return entry["verdict"], "no" if entry["open"] else "-"
    return report.get("verdict", "-"), "-"


def cmd_list(args) -> int:
    from .lifecycle import effective_status, last_print

    cache = load_recheck()
    for path in sorted(MODELS_DIR.glob("*/*/model.py")):
        doc = (path.read_text().split('"""')[1].strip().splitlines() or [""])[0] if '"""' in path.read_text() else ""
        if not all(word.lower() in f"{path.parent.name} {doc}".lower() for word in args.query):
            continue
        verdict, ready = last_result(path, cache)
        printed = (last_print(path.parent) or ("", "-"))[1]
        status = effective_status(path.parent)
        print(f"{model_key(path.parent):<36} {verdict:<5} ready:{ready:<3} {status:<9} {printed:<6} {doc}")
    return 0


def cmd_log(args) -> int:
    """Record a real-world print result: ./cad log <name> ok|fail|tweak "note"."""
    import datetime

    path = model_dir(args.name) / "PRINTLOG.md"
    if not path.parent.exists():
        print(f"unknown model: {args.name}")
        return 1
    if not path.exists():
        path.write_text(f"# {args.name} — real-world print log\n\n")
    with path.open("a") as handle:
        handle.write(f"- {datetime.date.today()} {args.result} {' '.join(args.note.split())}\n")
    print(f"logged {args.result} for {args.name}")
    if args.result != "ok":
        print("next: distil the cause into docs/lessons.md (symptom -> cause -> rule), then /tweak the model")


def cmd_materials(_args) -> int:
    from .profiles import PresetError, compatible, flatten, resolve_material, user_index

    cfg = settings()
    machine = cfg["printer"]["machine"]

    def usable(kind: str) -> str:
        names = []
        for name in user_index(kind):
            try:
                if compatible(flatten(kind, name), machine):
                    names.append(name)
            except PresetError:
                names.append(name)
        return "; ".join(names)

    def filament(family: str) -> str:
        try:
            return resolve_material(family)[1]
        except PresetError:
            return "none for this printer"

    print("materials (META material=):")
    print("  aliases: " + ", ".join(f"{k}={filament(k)}" for k in cfg["materials"]))
    print("  user presets: " + usable("filament"))
    print("qualities (META quality=):")
    print("  aliases: " + ", ".join(f"{k}={v}" for k, v in cfg["qualities"].items()))
    print("  user presets: " + usable("process"))
    print(f"machine: {machine} (presets for other nozzles hidden)")
    return 0


def cmd_profiles_sync(_args) -> int:
    from .profiles import PresetError, sync_from_bambu

    try:
        imported, skipped = sync_from_bambu()
    except PresetError as error:
        print(error)
        return 1
    print(f"imported {len(imported)} presets into profiles/; skipped {len(skipped)} (not for this printer):")
    for line in skipped:
        print(f"  skip {line}")
    return 0


def cmd_doctor(_args) -> int:
    import build123d
    import trimesh

    print(f"python   {sys.version.split()[0]}")
    print(f"build123d {build123d.__version__}, trimesh {trimesh.__version__}")
    install = slicer_install()
    print(f"slicer   {install.binary if install else 'missing (Linux: scripts/install-slicer.sh)'}")
    print(f"printer  {settings()['printer']['machine']}")
    from .render import RenderError, runner

    try:
        found = runner()
        print(f"render   {found[1] + ' (./cad render)' if found else 'unavailable (needs uv or CAD_BLENDER_BIN)'}")
    except RenderError as error:
        print(f"render   {error}")
    return 0 if install else 1


def cmd_objects(args) -> int:
    from cadlib.objects import list_objects

    found = list_objects(" ".join(args.query))
    print("\n".join(str(o) for o in found) or "no match")
    return 0 if found else 1


def main() -> int:
    parser = argparse.ArgumentParser(prog="./cad", description="Design -> audit -> slice for Bambu Lab printers")
    commands = parser.add_subparsers(dest="command", required=True)

    new = commands.add_parser("new", help="scaffold models/<name>/model.py")
    new.add_argument("name", help="kebab-case name, or <category>/<name>")
    new.add_argument("--category", default="misc", help="subfolder of models/ (default: misc)")
    new.set_defaults(run=cmd_new)

    check = commands.add_parser("check", help="build + mesh/walls/gravity audit + orient + slice + preview")
    check.add_argument("name")
    check.add_argument("--no-slice", action="store_true", help="skip slicing (fast geometry iteration)")
    check.add_argument("--no-preview", action="store_true")
    check.add_argument("--sweep", action="store_true", help="rebuild with CLEAR/GAP/TOL params +-0.1 mm, re-check mesh/walls")
    check.add_argument("--strict", action="store_true", help="also exit 1 when not ready to print (with --no-slice: for another reason)")
    check.set_defaults(run=cmd_check)

    recheck = commands.add_parser("recheck", help="audit many models at once, no slicing; skips unchanged ones")
    recheck.add_argument("names", nargs="*", help="default: every model changed since its last recheck")
    recheck.add_argument("--all", action="store_true", help="every model, also unchanged ones (after a cadlib change)")
    recheck.add_argument("--stale", action="store_true", help="only changed models (the default without names)")
    recheck.add_argument("--jobs", type=int, default=1, metavar="N", help="processes (about 1 GB each)")
    recheck.set_defaults(run=cmd_recheck)

    probe = commands.add_parser("probe", help="is the hole open / path free / root solid? (exact geometry, writes nothing)")
    probe.add_argument("name")
    probe.add_argument("probes", nargs="*", metavar="KIND:x,y,z>x,y,z:d", help="hole | free | solid; default: META probes")
    probe.set_defaults(run=cmd_probe)

    preview = commands.add_parser("preview", help="render out/preview.png only")
    preview.add_argument("name")
    preview.set_defaults(run=cmd_preview)

    render = commands.add_parser("render", help="Blender review sheet out/render.png (8 views, section cut)")
    render.add_argument("name")
    render.add_argument("--cut", metavar="AXIS[=MM]", help="section plane: x, y or z, optionally =<mm> (default: mid, long axis)")
    render.add_argument("--hero", action="store_true", help="also render one large perspective shot -> out/hero.png")
    render.add_argument("--size", type=int, default=512, help="tile size in px (default 512)")
    render.add_argument("--samples", type=int, default=24, help="Cycles samples per tile (default 24)")
    render.set_defaults(run=cmd_render)

    detailed = commands.add_parser("detail", help="optional: textured/sculpted version in Blender, from the model's detail.py")
    detailed.add_argument("name")
    detailed.add_argument("--look", action="append", metavar="NAME", help="only this look (repeatable; default: all LOOKS)")
    detailed.add_argument("--no-slice", action="store_true", help="skip slicing while iterating")
    detailed.add_argument("--no-picture", action="store_true", help="skip out/detail.png (plain next to detailed)")
    detailed.set_defaults(run=cmd_detail)

    log = commands.add_parser("log", help="record a real print result (ok | fail | tweak)")
    log.add_argument("name")
    log.add_argument("result", choices=["ok", "fail", "tweak"])
    log.add_argument("note", help="what happened / what to change")
    log.set_defaults(run=cmd_log)

    listing = commands.add_parser("list", help="models, last verdict, ready to print?, last real-print result")
    listing.add_argument("query", nargs="*", help="only models whose name/first line contains every word")
    listing.set_defaults(run=cmd_list)
    materials = commands.add_parser("materials", help="filament/process presets usable in META")
    materials.set_defaults(run=cmd_materials)
    for command in (check, recheck, preview, render, detailed, materials):
        command.add_argument("--printer", metavar="NAME", help="printer to check for (default: config)")
    commands.add_parser("profiles-sync", help="import your Bambu Studio user presets (macOS)").set_defaults(
        run=cmd_profiles_sync)
    objects = commands.add_parser("objects", help="real-world mating-object dimensions (search by name)")
    objects.add_argument("query", nargs="*")
    objects.set_defaults(run=cmd_objects)
    from .calibrate import add_commands

    add_commands(commands)
    commands.add_parser("doctor", help="toolchain status").set_defaults(run=cmd_doctor)

    args = parser.parse_args()
    if getattr(args, "printer", None):
        use_printer(args.printer)  # before anything reads settings()
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
