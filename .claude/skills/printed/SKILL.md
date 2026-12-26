---
name: printed
description: Record how a real print turned out, find the cause and feed it back into the model and the shared rules. Use whenever the user reports a print result ("it fits", "the clip snapped", "slot 12 works", "hole too tight"), a photo of a printed part, or a failure plus a wish ("it broke, make it thicker", "se rompió, hazlo más grueso"), even without typing /printed.
argument-hint: <model-name> <ok|fail|tweak> <what happened>
---
Real print result: $ARGUMENTS

1. **Log it first** (part not in `models/` → `library` get), in the user's words with numbers: `./cad log <name> ok|fail|tweak "<note>"`.
   `ok` = used as intended, not merely "came off the bed". Unclear which, or no number for a fit → log it as `tweak` with
   what you know, store it (step 6), and end the reply with ONE question.
2. **`ok`**: if a dimension was UNVERIFIED and the print confirmed it, retag it `MEASURED (print <date>)`.
   Fit gauge → write the winning size into the real model, and into `cadlib/objects.py` if the object will come up again.
   Then the real part can be designed or finished.
3. **`fail` / `tweak`: cause before cure.** Pick the cause that explains what was seen, and say how sure you are:

   | Seen | Likely cause | Fix |
   |---|---|---|
   | One fit too tight/loose, others fine | that clearance | its CLEAR/GAP parameter, 0.1 mm steps |
   | All holes tight in this material | printer/material offset | `./cad calibrate`, then `./cad calibration <material> --hole-offset` |
   | Tight only at the bed end | elephant foot | 0.4 mm chamfer on that edge |
   | Snapped on a flat, smooth plane | load across layers | `print_orientation`, then thicker root |
   | Snapped with a rough, white break | overload or sharp corner | thicker root, fillet, tougher material |
   | Sagged slowly under load | creep (PLA first) | other material, thicker section, shorter arm |
   | Corners lifted | warp | brim, round corners, smaller flat area |
   | Cannot be mounted or assembled | geometry never worked | add the missing probe, then fix |

4. **Learn.** Add ONE entry to `docs/lessons.md` (symptom → cause → rule, ≤ 3 lines, general enough to help other
   parts; sharpen an existing entry rather than add a near-copy; drop `(seed)` when a print confirms it). One print
   changes this model, not `FIT` or the calibration: those need the coupon or the same error on several parts.
   If a check could have caught it, add the probe.
5. **Fix** the model per `/tweak` (the one parameter that explains the failure, never re-guess others).
6. **Store it, also for `ok`**: the `library` skill (it uploads `PRINTLOG.md` with the part). Changed `docs/lessons.md`,
   `cadlib/objects.py` or `config/calibration.toml` → offer to commit them: a cloud session loses them when it ends.

Reply in ≤ 3 lines: logged result, cause + confidence, what changed and what to print next (gauge or slice before full part).
