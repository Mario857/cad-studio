# cad-studio

Design 3D-printable parts by talking to Claude Code (from your phone), print them on a
**Bambu Lab** printer: H2C by default, also P1S, X1C, A1 and A1 mini.

Claude writes a small parametric [build123d](https://github.com/gumyr/build123d) script; deterministic,
free tools in this repo do the rest and hand back a ~10-line verdict:

| stage | what it checks / does |
|---|---|
| build | runs `models/<category>/<name>/model.py`, exports STEP + STL, B-rep validity |
| mesh | watertight, winding, volume, size, stray bodies (more bodies than `build()` returns parts) |
| cuts | subtractions that removed nothing: a hole or slot that exists only in the code |
| walls | ray-cast wall thickness (fail < 0.6 mm, warn < 1.2 mm) |
| fit | parts of one print that overlap, touch or sit < 0.2 mm apart (they would print fused); assembly overlaps, mate gaps |
| probe | what the part must do, tested on the exact geometry: screw holes open, driver access free, loaded roots solid (`META probes`) |
| use (gravity) | in-use tip-over angle incl. carried loads, weak side to widen |
| orient (gravity) | searches stable resting poses for least support / overhang, best bed contact |
| support | floating bodies, tree supports wherever the part needs them (from the bed only when that is enough), auto brim. A model that says "off" is overruled unless it gives a reason |
| slice | headless Bambu Studio, presets of the chosen printer → ready-to-print `.3mf`, time + grams |
| preview | 4-view PNG for you (Claude looks once per new part: images cost tokens) |
| render (on demand) | `./cad render`: ray-traced 8-view sheet with a section cut, via Blender (not part of `check`) |

| detail (on demand) | `./cad detail`: textured or sculpted version in Blender, with the working parts proven unchanged (see below) |

## From your phone

1. Open the Claude app → **Code** → choose this GitHub repo.
2. Type `/design wall bracket for a 25 mm pipe, two M4 screws` (or just describe it).
3. Claude iterates until the check says `ready to print: yes` (`PASS` only means
   that nothing failed), commits `models/<category>/<name>/` and pushes a branch.
4. In the GitHub app, open `models/<category>/<name>/out/`: `<name>.stl` renders as a rotatable 3D view,
   `preview.png` shows all views, `<name>.3mf` is the sliced print file
   (`git pull`, open it in Bambu Studio, press Print: it is already sliced). It fits only the printer it was sliced
   for; name yours in the request if it is not the H2C.

Other skills: `/fromphoto <image>` (photo or sketch → fit gauge first), `/tweak <name> <change>`, `/printed <name> ok|fail|tweak <note>`
(log the real print result → lessons), `/look <name>` (visual review, costs image tokens),
`/detail <name> <look>` (nicer surface or body for decorative parts). Plain language works too:
"the hook snapped" starts `/printed`.

## Locally

```bash
./cad new my-part          # scaffold from templates/model.py
./cad check my-part        # full pipeline (add --no-slice for fast iteration)
./cad preview my-part      # only the PNG
./cad render my-part       # Blender review sheet -> out/render.png (--cut z=12, --hero for out/hero.png)
./cad detail my-part       # textured/sculpted version from its detail.py -> out/my-part-<look>.3mf + out/detail.png
./cad probe my-part "hole:0,-1,20>0,9,20:4"   # can a 4 mm screw pass from a to b? (also blind: free: solid:)
./cad list [word]          # models + last verdict
./cad doctor               # toolchain status
./cad -h                   # the rest: many models at once, coupons, calibration, objects
scripts/test-cloud-env.sh  # replay a fresh cloud session in Docker (x86_64 Ubuntu 24.04)
```

Requires [uv](https://docs.astral.sh/uv/); macOS uses the installed Bambu Studio app, Linux/cloud installs
the pinned Bambu Studio AppImage automatically (`scripts/install-slicer.sh`, ~250 MB, background on
session start).

## Rendered review sheet (`./cad render`)

`out/render.png` shows eight ray-traced views: iso front/back, front, side, top, bottom, a capped
section cut and the as-printed pose, with one colour per body. `--cut x|y|z[=mm]` moves the section
(default: through the middle of the biggest body), `--hero` adds a large perspective shot (`out/hero.png`).

No Blender install is needed: the first run lets uv fetch the pinned `bpy` wheel (Blender as a Python
module, ~250 MB on macOS, ~430 MB on Linux) into uv's own cache; the project environment is untouched.
To use an installed Blender instead: `CAD_BLENDER_BIN=/Applications/Blender.app/Contents/MacOS/Blender`.
It renders on the CPU with Cycles, so it works headless in cloud sessions (about 5-10 s per view on
a 2-core cloud machine). `CAD_TEST_BLENDER=1 uv run pytest tests/test_render.py` runs a real render.

## Detailed looks (`./cad detail`)

A second step for decorative parts; Claude decides when a part gains from it, or you ask with `/detail`. `model.py` keeps everything that must fit; a `detail.py` next to it says what
Blender may change: a texture on an outer wall (`woven`, `knit`, `bark` or your own), or a new body around the exact working
parts. Examples: `plant-pot`, `piggy-bank`. The plain part and its print file stay as they are; the result is a mesh (3MF, no STEP).

| check | what it proves |
|---|---|
| keep | threads, bores, slots and all surfaces outside the textured band are where `model.py` put them |
| holes | no detail broke through a wall |
| probe | the model's own probes, repeated on the detailed mesh |
| mesh, walls, support, use, slice | as in `./cad check` |

`out/detail.png` shows the plain part next to each look. Uses the same Blender as `./cad render`.

## Keeping Claude cheap

- `.claude/settings.json` defaults to **Sonnet**; switch to Opus with `/model` only for hard geometry.
- `CLAUDE.md` has token-budget rules: no reading meshes or 3MF, one preview image per part, iterate with `--no-slice`,
  max 5 iterations, short replies, the cadlib + build123d API inline so nothing needs exploring.
- Read-deny rules block STL/3MF/STEP/`.work`/`.venv` reads.
- All heavy lifting (audit, orientation search, slicing) is local CPU, not tokens.
- The SessionStart hook prints a single line.

## Layout

```
cad                 entry point (uv run python -m cadstudio)
cadstudio/          pipeline: build, mesh_check, probe, gravity, slicer, preview, report; render + blender_scene (Blender sheet),
                    detail + blender_detail (textured/sculpted versions)
cadlib/             helpers for models: fasteners, fits, teardrops, ribs, labels
config/             printer.toml (default printer, materials, audit thresholds), printers/<id>.toml (machine, plate, bed,
                    presets), filaments.toml (your own filament per printer), calibration.toml (measured offsets, optional)
models/<category>/<name>/      model.py, detail.py (optional) + out/ (stl, step, 3mf, preview.png, report.md, render.png on demand)
templates/model.py  scaffold for ./cad new
scripts/            setup.sh (SessionStart), install-slicer.sh, test-cloud-env.sh
.claude/            settings (model, hook, permissions) and skills/ (/design /fromphoto /tweak /look /detail /printed)
```

## Changing printer setup

`config/printer.toml` holds what all printers share: the `default` printer, material data, the overrides of the `strong`
quality, audit thresholds. Each printer has a file `config/printers/<id>.toml`: `machine`, `plate`, bed size,
quality → process preset, material → filament preset. Another printer for one command: `CAD_PRINTER=p1s ./cad check <name>`.
`./cad calibration <material> --hole-offset <mm>` stores measured offsets in `config/calibration.toml` under
`<printer>/<material>`; builds use that table, else one named after the material alone.

## Your own filaments and presets

Models name only a material family (`material="ABS"`), so they print on any printer and for anyone. Which of your own filaments
stands for that family is set per printer in `config/filaments.toml`; `./cad materials` lists the presets you can put there.
The presets themselves live in `profiles/filament/` and `profiles/process/`. Inheritance from Bambu system
presets (including per-nozzle `"nil"` entries) is resolved at slice time, so they work in the cloud too.
Supports are still switched on/off by the gravity audit (META `supports`); the rest of the process
preset is kept.

After creating or editing presets in Bambu Studio on the Mac: `./cad profiles-sync`, commit, push.
