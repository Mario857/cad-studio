"""./cad <command> — see `./cad -h`."""

from __future__ import annotations

import argparse
import json
import re
import sys

from .config import MODELS_DIR, REPO, audit_cfg, model_dir, out_dir, settings, slicer_install, work_dir
from .report import Check, Report

TEMPLATE = REPO / "templates" / "model.py"
# Words that give away a chosen or guessed value behind a MEASURED tag.
NOT_MEASURED = re.compile(r"design|typical|adequate|structural|strength|common|average|estimate|assum|comfort", re.I)


def rel(path) -> str:
    try:
        return str(path.relative_to(REPO))
    except ValueError:
        return str(path)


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
    target.parent.mkdir(parents=True)
    target.write_text(TEMPLATE.read_text().replace("{{NAME}}", args.name.split("/")[-1]))
    print(f"created {rel(target)}")
    return 0


def spec_check(name: str, grams: float | None = None) -> Check:
    """Docstring discipline: assumptions + risks stated, UNVERIFIED dimensions counted (gate for fit gauges)."""
    text = (model_dir(name) / "model.py").read_text()
    doc = text.split('"""')[1] if text.count('"""') >= 2 else ""
    unverified = len(re.findall(r"UNVERIFIED", doc))
    missing = [k for k in ("Assumptions", "Risks") if k not in doc]
    mistagged = [l.strip() for l in doc.splitlines()
                 if re.search(r"\bMEASURED\b", l) and "UNVERIFIED" not in l and NOT_MEASURED.search(l)]
    facts = {"unverified": unverified, "mistagged": len(mistagged)}
    if missing:
        return Check("spec", "WARN", f"docstring lacks {' + '.join(missing)} (see CLAUDE.md waste prevention)", facts)
    if unverified:
        return Check("spec", "WARN", f"{unverified} UNVERIFIED dim(s): print a fit gauge/coupon first, "
                     "ask user to confirm", facts)
    if mistagged:
        return Check("spec", "WARN", f"{len(mistagged)} dim(s) tagged MEASURED but described as chosen/typical "
                     f"(e.g. '{mistagged[0][:60]}'): retag DESIGN if nothing mates with it, else UNVERIFIED", facts)
    return Check("spec", "OK", "no UNVERIFIED dims, assumptions+risks stated", facts)


def run_check(name: str, do_slice: bool, do_preview: bool, do_sweep: bool = False) -> Report:
    from .build import BuildError, build
    from .gravity import plan_print, use_stability
    from .mesh_check import integrity, load_mesh, wall_thickness
    from .profiles import density

    report = Report(name)
    out = out_dir(name)
    try:
        result = build(name)
    except BuildError as error:
        report.add(Check("build", "FAIL", str(error)))
        return report
    report.add(Check("build", "WARN" if result.notes else "OK", "; ".join(result.notes) or "B-rep valid"))
    report.files.update(stl=rel(result.stl), step=rel(result.step))

    mesh = load_mesh(result.stl)
    if report.add(integrity(mesh, result.brep_valid, declared=len(result.parts) or 1)).status == "FAIL":
        return report
    from .lifecycle import cost_check, status_check

    report.add(status_check(name, result.meta.get("status")))
    report.add(wall_thickness(mesh))
    report.add(spec_check(name))
    from .interference import check_fit

    if (fit := check_fit(result)):
        report.add(fit)
    from .probe import probe_check

    report.add(probe_check(result, (model_dir(name) / "model.py").read_text()))
    estimated_grams = mesh.volume / 1000 * density(result.meta["material"]) * audit_cfg()["fill_fraction"]
    use_index = len(report.checks)
    report.add(use_stability(mesh, result.meta, estimated_grams))

    plan, checks = plan_print(mesh, result.meta)
    report.checks += checks
    from .strength import strength_check

    report.add(strength_check(mesh, result.meta, plan))

    blocked = any(c.status == "FAIL" for c in report.checks)
    if do_slice and plan.chosen.fits and not blocked:
        from .slicer import slice_model

        sliced = report.add(slice_model(name, result.meta, plan, work_dir(name), out))
        if sliced.facts.get("grams"):
            report.checks[use_index] = use_stability(mesh, result.meta, sliced.facts["grams"])
        if sliced.facts.get("grams"):
            report.add(cost_check(name, result.meta, report.checks, sliced))
        if (out / f"{name}.3mf").exists():
            report.files["print"] = rel(out / f"{name}.3mf")
    else:
        reason = "--no-slice" if not do_slice else "fix FAILs first" if blocked else "does not fit bed"
        report.add(Check("slice", "SKIP", reason))
        from .lifecycle import early_cost_check

        report.add(early_cost_check(name, result.meta, estimated_grams))
        (out / f"{name}.3mf").unlink(missing_ok=True)

    if do_sweep:
        from .sweep import sweep_check

        report.add(sweep_check(name))

    if do_preview:
        from .preview import render

        report.files["preview"] = rel(render(mesh, plan.mesh, out / "preview.png"))
    return report


def cmd_check(args) -> int:
    report = run_check(args.name, do_slice=not args.no_slice, do_preview=not args.no_preview, do_sweep=args.sweep)
    report.write(out_dir(args.name))
    print(report.terminal())
    unproven = args.strict and any(c.facts.get("missing") for c in report.checks if c.name == "probe")
    return 1 if report.verdict == "FAIL" or unproven else 0


def cmd_probe(args) -> int:
    """Run functional probes (META probes, or the ones on the command line). Writes nothing."""
    from .build import BuildError, resolve_meta, load_module
    from .probe import ProbeError, label_of, parse, run

    try:
        probes = [parse(text) for text in args.probes]
        module, _ = load_module(args.name)
        meta = resolve_meta(module)
        from cadlib.fit import set_material

        set_material(meta["material"])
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
        files = render(args.name.split("/")[-1], mesh, plan.mesh, out_dir(args.name), work_dir(args.name) / "render",
                       cut=args.cut, hero=args.hero, tile_px=args.size, samples=args.samples)
    except RenderError as error:
        print(f"render FAIL: {error}")
        return 1
    print("\n".join(rel(path) for path in files))
    return 0


def cmd_list(args) -> int:
    from .lifecycle import effective_status

    for path in sorted(MODELS_DIR.glob("*/*/model.py")):
        report = path.parent / "out" / "report.json"
        verdict = json.loads(report.read_text())["verdict"] if report.exists() else "-"
        doc = (path.read_text().split('"""')[1].strip().splitlines() or [""])[0] if '"""' in path.read_text() else ""
        if not all(word.lower() in f"{path.parent.name} {doc}".lower() for word in args.query):
            continue
        printed = last_print_result(path)
        status = effective_status(path.parent)
        print(f"{path.parent.parent.name + "/" + path.parent.name:<36} {verdict:<5} {status:<9} {printed:<6} {doc}")
    return 0


def last_print_result(path) -> str:
    log = path.parent / "PRINTLOG.md"
    if not log.exists():
        return "-"
    rows = [l for l in log.read_text().splitlines() if l.startswith("- ")]
    return rows[-1].split()[2] if rows else "-"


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
        handle.write(f"- {datetime.date.today()} {args.result} {args.note}\n")
    print(f"logged {args.result} for {args.name}")
    if args.result != "ok":
        print("next: distil the cause into docs/lessons.md (symptom -> cause -> rule), then /tweak the model")


def cmd_materials(_args) -> int:
    from .profiles import PresetError, compatible, flatten, user_index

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

    print("materials (META material=):")
    print("  aliases: " + ", ".join(f"{k}={v['filament']}" for k, v in cfg["materials"].items()))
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
    print(f"imported {len(imported)} presets into profiles/; skipped {len(skipped)} (not for H2C):")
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
    parser = argparse.ArgumentParser(prog="./cad", description="Design -> audit -> slice for the Bambu Lab H2C")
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
    check.add_argument("--strict", action="store_true", help="also exit 1 when screw/pin holes have no META probes (CI)")
    check.set_defaults(run=cmd_check)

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

    log = commands.add_parser("log", help="record a real print result (ok | fail | tweak)")
    log.add_argument("name")
    log.add_argument("result", choices=["ok", "fail", "tweak"])
    log.add_argument("note", help="what happened / what to change")
    log.set_defaults(run=cmd_log)

    listing = commands.add_parser("list", help="models, last verdict, last real-print result")
    listing.add_argument("query", nargs="*", help="only models whose name/first line contains every word")
    listing.set_defaults(run=cmd_list)
    commands.add_parser("materials", help="filament/process presets usable in META").set_defaults(run=cmd_materials)
    commands.add_parser("profiles-sync", help="import your Bambu Studio user presets (macOS)").set_defaults(
        run=cmd_profiles_sync)
    objects = commands.add_parser("objects", help="real-world mating-object dimensions (search by name)")
    objects.add_argument("query", nargs="*")
    objects.set_defaults(run=cmd_objects)
    from .calibrate import add_commands

    add_commands(commands)
    commands.add_parser("doctor", help="toolchain status").set_defaults(run=cmd_doctor)

    args = parser.parse_args()
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
