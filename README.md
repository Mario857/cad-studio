# cad-studio

Describe a part, get a print file. cad-studio turns [Claude Code](https://claude.com/claude-code) into a careful designer of
3D-printable parts for **Bambu Lab** printers: H2C, P1S, P2S, X1C, A1 and A1 mini.

> *"/design a wall hook for my bike helmet, two 4 mm screws"* → a parametric model, checked and sliced, ready to open in Bambu Studio.

Claude writes a short [build123d](https://github.com/gumyr/build123d) script. Free, deterministic tools in this repo then check what
usually goes wrong: does the screwdriver reach the screw, does the lid clear the box, does the arm hold the load, does it need
supports, does it tip over. Claude reads a ten-line verdict and fixes the part until it says `ready to print: yes`.

![A plain plant pot next to three textured versions](docs/img/plant-pot.png)

## Quick start

You need [uv](https://docs.astral.sh/uv/), [Claude Code](https://claude.com/claude-code), and macOS (with Bambu Studio installed)
or x86-64 Linux (Bambu Studio is installed for you).

```bash
git clone --depth 1 https://github.com/Mario857/cad-studio && cd cad-studio
./cad doctor                    # is everything there?
./cad check bike-helmet-hook    # try the pipeline on an example
claude                          # then: /design <what you need>
```

Not an H2C? Set `default = "p1s"` (or `p2s`, `x1c`, `a1`, `a1-mini`) in
`config/printer.toml`, or add `--printer p1s` to a single command.

It also works from your phone: open your fork in the Claude app under **Code**, and describe the part.

## What you can ask

Plain language is enough; the commands are shortcuts.

| Command | What it does |
|---|---|
| `/design <part>` | New part from a description. Sizes nobody measured get a small fit gauge first, not a wasted print |
| `/fromphoto <image>` | New part from a photo or sketch |
| `/tweak <name> <change>` | Change an existing part |
| `/printed <name> ok\|fail\|tweak <note>` | Tell it how the print went. It finds the cause, fixes the part and remembers the lesson |
| `/look <name>` | Let Claude inspect a rendered picture |
| `/detail <name> <look>` | Textured surface or sculpted body for decorative parts. Claude also decides this by itself |
| `/library add\|get <name>` | Store a finished part in your print library, or get one back |

## What gets checked

| Check | Question it answers |
|---|---|
| build, mesh | Is it one closed solid, with the size you meant? |
| cuts | Did every cut remove something, or does a hole exist only in the code? |
| walls, fit | Are walls thick enough? Do separate parts stay separate on the plate? |
| probe | Does it do its job? Screw holes open, driver has access, roots solid, tested on the exact geometry |
| assembled | Do the parts of a kit fit together in use? |
| use, strength | Does it tip over? Does it hold the declared load? (rough estimate) |
| orient, support | Best way to lay it on the bed. Supports only where needed, and not where you could never remove them |
| spec, cost | Which sizes are still guesses? Is this first print expensive enough to test a slice first? |
| slice | Bambu Studio slices it: print time, weight and the `.3mf` file |

A part that passes can still fail. The strength check is a beam estimate, and nobody has measured your wall for you. Do not use
this for anything that protects people or carries them.

## Where parts live

- `models/examples/`: five parts, from simple to complex, that also test the pipeline in CI.
- `models/<category>/<name>/`: your parts. Git ignores them, so the repo stays small and your parts stay private.
- **Print library**: a private page on claude.ai that Claude creates for you. It keeps the print file, the source and a picture of
  each finished part, and you can share it. Prefer git? Delete the marked lines in `.gitignore`.

| Example | Shows |
|---|---|
| `usb-sd-card-holder` | a plain part |
| `bike-helmet-hook` | screws, driver access, strength |
| `coaster-holder` | several parts that fit together |
| `plant-pot` | textured looks |
| `piggy-bank` | screw thread, supports, sculpted body |

![The low-poly piggy bank and its sculpted version](docs/img/piggy-bank.png)

Both pigs share the same coin slot and threaded plug. `detail.py` next to the model says what Blender may change; the check proves
that the working parts did not move and that no detail broke through a wall.

## Printers, materials, filament

Models name a material (`PLA`, `PETG`, `ABS`, `ASA`, `TPU`, `PC`), never a brand. Slicing uses Bambu Studio's own generic preset for
your printer, so nothing has to be set up; choose your own filament in Bambu Studio before printing if you like.
`./cad materials` lists what your printer can do.

- `config/printer.toml`: default printer, material data, limits of the checks.
- `config/printers/<id>.toml`: machine, plate, usable bed, quality presets. Copy one to add a printer.
- `./cad calibrate`: print a coupon once, store the measured offsets, and holes come out right on your printer.

## Without Claude

```bash
./cad new my-part --category home    # scaffold model.py
./cad check my-part --no-slice       # fast check while you edit
./cad check my-part                  # full check and print file
./cad probe my-part "hole:0,-1,20>0,9,20:4"   # does a 4 mm screw pass from a to b?
./cad render my-part                 # ray-traced review sheet
./cad detail plant-pot --look bark   # textured version
./cad -h                             # everything else
```

`render` and `detail` download Blender as a Python package on first use (250-430 MB, into uv's cache). To use an installed Blender,
set `CAD_BLENDER_BIN`.

## Cost and safety for your session

- `.claude/settings.json` starts on Sonnet and runs `./cad` without asking. Everything that changes git still asks.
- Checks run on your machine, not on tokens. Claude never reads meshes or print files, and looks at one small picture per part.

## Layout

```
cad                entry point
cadstudio/         the pipeline: build, checks, orientation, slicer, render, detail, library
cadlib/            helpers for models: screws, inserts, fits, ribs, labels, sizes of real objects
config/            printers, materials, limits
docs/              lessons, materials, mechanisms, kits
models/examples/   the five examples
.claude/skills/    the commands above
CLAUDE.md          the rules Claude follows
```

## Contributing

Run `uv run pytest`; CI also takes the five examples through the whole pipeline, slicer included. Printed something with it? A result
for `docs/lessons.md` (what happened, why, what to do instead) helps more than another model.

## License

[MIT](LICENSE). Bambu Studio, build123d and Blender are separate programs with their own licenses.
