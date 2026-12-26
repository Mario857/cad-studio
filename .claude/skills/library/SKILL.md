---
name: library
description: Store a finished part (print file, source, pictures) in the user's print library, a Claude artifact, or fetch a part back from it. Use at the end of design, tweak, detail and printed, and whenever the user asks for a part that is not in models/ ("change my towel hook", "send me the file of ...").
argument-hint: <add|get|new> <model-name>
---
Print library: $ARGUMENTS

Parts are not committed: `models/` is ignored by git except `models/examples/`, and a cloud session loses the folder when it ends.
The library is one artifact titled "Print library", private to the user until they share it. It holds, per part,
`parts/<name>/` with the `.3mf`, `model.py`, `detail.py`, `PRINTLOG.md` and pictures, and one line in `parts.json`.

Use your artifact tool (its names differ: Artifact, publish_files, edit_version, read_file, list_artifacts). None in this session →
say where the files are (`models/<category>/<name>/out/`) and that they were not uploaded. Never invent a link.

**add** (after a full `./cad check` that says `ready to print: yes`, or a part the user wants to keep as it is)
1. Find the artifact by its title. None → **new**.
2. `./cad library add <name>` lists the files in `.cache/library/upload.json`: one inner list = one publish call, in that order, as a
   patch (never replace: that would delete the other parts).
3. It also prints one line of JSON. Edit `parts.json` in the artifact: old text `[` + line break, new text `[` + line break + that line
   + line break. Do not download the list: it is long. An older line of the same part may stay, the first one wins.
4. Reply with the link once.

**get** Read `parts/<name>/model.py`, and `detail.py` and `PRINTLOG.md` if the part has them, into `models/<category>/<name>/`; then
work as usual (`tweak`), and **add** it again. Name unsure → try the likely one, else ask the user to look it up in the library.

**new** `./cad library new <names>` (no names = every part in `models/`): publish the lists in order, title "Print library", icon
"box", capabilities `{"downloads": {}}` so the page can save files. `./cad library page` renews only the page.

Private data (names, phone numbers, addresses engraved on a part) goes into the library only when the user agrees.
