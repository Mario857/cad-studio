"""Functional probes: does the hole go through, is the path free, is the root solid?

The other checks prove that a part prints. A probe proves one thing it must DO. Each probe is a cylinder of
diameter `d` from point `a` to point `b` in model coordinates (mm), compared with the exact B-rep:
  hole   a screw/rod/pin passes: empty, walled in on all sides over a common stretch, both ends outside the part
  blind  an insert/pin goes in and stops: like hole, but only `a` is outside and there is a floor or shoulder beyond `b`
  slot   like hole, but it may slide along: keyhole or adjustment slot, closed at both ends
  free   nothing in the way (driver access, swing path, finger room, cable route)
  solid  completely filled (hook root, rib attached, floor under a pocket)
META probes=[dict(kind="hole", a=(x,y,z), b=(x,y,z), d=4.0, what="top wall screw")]; optional part=<list index>.
"""

from __future__ import annotations

import ast
import math
import re

import numpy as np

from .report import Check

WALLED = ("hole", "blind", "slot")
KINDS = (*WALLED, "free", "solid")
RING_MM = 1.2         # a wall is looked for this far around the probe (d/4 on large ones: real holes are wider than d)
MIN_ENGAGE_MM = 0.5   # common stretch that counts as a wall: any printable plate, not a sliver
NOISE_MM = 0.02       # length of probe (full cross-section) treated as numerical noise; absolute, so a long probe hides nothing
END_MM = 0.1          # an end is "outside" when the hole has stopped this far beyond it
MIN_FLOOR_MM = 0.4    # a blind hole needs at least this much floor (or a shoulder worth as much)
SLOT_REACH = 4        # a slot must close within this many diameters
RAYS, SECTOR = 32, 4  # directions tested; a hole is open where a whole 45 deg sector finds no wall (a saw kerf is not a gap)
MAX_TILT = 1.75       # tan 60 deg: steepest wall a hole may cross
FASTENER = re.compile(
    r"\b(?:wall_screw|bolt_hole|insert_hole|nut_trap|pin_hole)\(|^[A-Z0-9_]*(?:SCREW|BOLT|MOUNT\w*_HOLE)\w*\s*(?::\s*\w+\s*)?=",
    re.MULTILINE)
# These also make drains, vents and cord eyes: they count only in a file that talks about fasteners, on a line that does not
# name another use.
MAYBE = re.compile(r"^(?:.*\bteardrop_hole\(|HOLE_D\s*(?::\s*\w+\s*)?=).*$", re.MULTILINE)
FASTENER_WORD = re.compile(r"\b(?:screws?|bolts?|pins?|axles?|nails?|M\d)\b", re.IGNORECASE)
OTHER_USE = re.compile(r"drain|vent|water|drip|outlet|tone|cord|cable|wire|twine|string|lanyard|hang|loop|\bair", re.IGNORECASE)


SCREW_CUTTERS = ("wall_screw", "bolt_hole", "insert_hole")  # what screw_count() counts


class ProbeError(ValueError):
    pass


def parse(text: str) -> dict:
    """'hole:x,y,z>x,y,z:d' (command line form) -> probe dict."""
    try:
        kind, points, diameter = text.split(":")
        a, b = (tuple(float(v) for v in p.split(",")) for p in points.split(">"))
        probe = dict(kind=kind, a=a, b=b, d=float(diameter))
        validate(probe, 1)
        return probe
    except ValueError:
        raise ProbeError(f'bad probe {text!r}; expected "{'|'.join(KINDS)}:x,y,z>x,y,z:d"') from None


def label_of(probe: dict) -> str:
    def point(p):
        return ",".join(f"{float(v):g}" for v in p)

    where = f"{probe['kind']} d{float(probe['d']):g} {point(probe['a'])}>{point(probe['b'])}"
    return f"{probe['what']} ({where})" if probe.get("what") else where


def validate(probe: dict, count: int) -> None:
    try:
        ok = (probe["kind"] in KINDS and len(probe["a"]) == len(probe["b"]) == 3 and float(probe["d"]) > 0
              and tuple(probe["a"]) != tuple(probe["b"]))
    except (KeyError, TypeError, ValueError):
        ok = False
    if not ok:
        raise ProbeError(f"bad probe {probe!r}; needs kind ({'|'.join(KINDS)}), a=(x,y,z), b=(x,y,z), d>0")
    if probe.get("part") is not None and not 0 <= probe["part"] < count:
        raise ProbeError(f"probe part={probe['part']} out of range (build() returns {count} part(s))")


def common_pieces(parts: list, tool) -> list:
    found = []
    for part in parts:
        inter = part & tool
        for piece in inter if isinstance(inter, (list, tuple)) else [inter]:
            if float(getattr(piece, "volume", 0.0) or 0.0) > 0:
                found.append(piece)
    return found


def common_volume(parts: list, tool) -> float:
    return sum(float(piece.volume) for piece in common_pieces(parts, tool))


def coords(point) -> str:
    return "(" + ", ".join(f"{round(float(v), 1) + 0.0:.1f}" for v in point) + ")"


def lines_inside(parts: list, place, radii, angles, depths) -> np.ndarray:
    """mask[angle, depth]: is there material on a line parallel to the probe axis, at any of the radii?"""
    from OCP.gp import gp_Dir, gp_Lin
    from OCP.IntCurvesFace import IntCurvesFace_ShapeIntersector

    mask = np.zeros((len(angles), len(depths)), dtype=bool)
    direction = gp_Dir(*place.z_dir)
    for part in parts:
        caster = IntCurvesFace_ShapeIntersector()
        caster.Load(part.wrapped, 1e-6)
        for i, angle in enumerate(angles):
            for radius in radii:
                start = place.from_local_coords((radius * math.cos(angle), radius * math.sin(angle), 0.0))
                caster.Perform(gp_Lin(start.to_pnt(), direction), -1e4, 1e4)
                hits = sorted(caster.WParameter(k) for k in range(1, caster.NbPnt() + 1))
                hits = [h for k, h in enumerate(hits) if k == 0 or h - hits[k - 1] > 1e-5]  # an edge is hit once per face
                if len(hits) % 2 == 0:  # odd = grazed an edge: neighbouring lines decide
                    for enter, leave in zip(hits[::2], hits[1::2]):
                        mask[i] |= (depths >= enter) & (depths <= leave)
    return mask


def stretches(mask: np.ndarray) -> list[tuple[int, int]]:
    """(first, last) index of every unbroken run of True."""
    edges = np.flatnonzero(np.diff(np.concatenate(([0], mask.astype(int), [0]))))
    return [(int(i), int(j) - 1) for i, j in zip(edges[::2], edges[1::2])]


def sectors(lines: np.ndarray, test) -> np.ndarray:
    """Row i = `test` (any/all) over the SECTOR neighbouring directions from i on."""
    return test([np.roll(lines, -k, axis=0) for k in range(SECTOR)], axis=0)


def middles() -> np.ndarray:
    return 2 * math.pi * (np.arange(RAYS) + SECTOR / 2) / RAYS


def straightened(walls: np.ndarray, max_shift: float) -> np.ndarray:
    """Sectors x depth, shifted to undo a wall that the hole crosses at an angle (its sides sit at different depths)."""
    runs = [max(stretches(row), key=lambda r: r[1] - r[0], default=None) for row in walls]
    if None in runs:
        return walls
    fit = np.column_stack([np.ones(RAYS), np.cos(middles()), np.sin(middles())])
    tilt = np.linalg.lstsq(fit, np.array([(i + j) / 2 for i, j in runs]), rcond=None)[0][1:]
    if np.hypot(*tilt) > max_shift:
        return walls
    return np.array([np.roll(row, -round(s)) for row, s in zip(walls, fit[:, 1:] @ tilt)])


def side_of(place, open_sectors: np.ndarray) -> str:
    """Model direction ("+Z", "-X+Y") in the middle of the open sectors, "" if they are all around."""
    at = middles()[open_sectors]
    middle = place.x_dir * float(np.cos(at).sum()) + place.y_dir * float(np.sin(at).sum())
    return "".join(("+" if v > 0 else "-") + name for v, name in zip(middle, "XYZ")
                   if middle.length > 0.5 and abs(v) > 0.4 * middle.length)


def walled_in(parts: list, place, probe: dict, length: float) -> tuple[bool, str, int]:
    """(passed, explanation, number of walls) for an empty probe that must sit in a hole, blind hole or slot."""
    kind, d = probe["kind"], float(probe["d"])
    step = max(0.05, length / 4000)
    depths = np.arange(-END_MM, length + END_MM + step / 2, step)
    depths[-1] = length + END_MM
    angles = 2 * math.pi * (np.arange(RAYS) + 0.5) / RAYS
    reach = max(RING_MM, d / 4)
    lines = lines_inside(parts, place, d / 2 + np.linspace(0.05, reach, max(5, math.ceil(reach / 0.3))), angles, depths)
    walls = near = sectors(lines, np.any)
    if not near.any():
        return False, f"no material around it within {reach:.1f} mm: hole much wider than d, misplaced, or no wall there", 0

    def point(depth: float) -> str:
        return coords(place.from_local_coords((0, 0, float(depth))))

    if kind == "slot":
        far = lines | lines_inside(parts, place, np.arange(d / 2 + reach, SLOT_REACH * d + 0.5, 0.5), angles, depths)
        between = (near & np.roll(near, RAYS // 2, axis=0)).any(axis=0)
        walls = (near | sectors(far, np.all)) & between
    inner = (depths > 0) & (depths < length)
    enough = MIN_ENGAGE_MM / step
    for candidate in (walls, straightened(walls, MAX_TILT * (d / 2 + reach) / step)):
        found = [(i, j) for i, j in stretches(candidate.all(axis=0) & inner) if j - i + 1 >= enough]
        if found:
            break
    else:
        count = walls.sum(axis=0) * inner
        best = int(np.median(np.flatnonzero(count == count.max())))
        side = side_of(place, ~walls[:, best])
        hint = {"slot": f"or not closed within {SLOT_REACH * d:g} mm"}.get(kind, "or a keyhole/slot: then use kind=slot")
        return False, (f"open {f'towards {side}' if side else 'on several sides'} at {point(depths[best])}: groove, edge or "
                       f"half hole ({hint})"), 0
    text = f"clear, {sum(j - i + 1 for i, j in found) * step:.1f} mm of wall around it"
    if walls[:, 0].all():
        return False, f"starts inside the hole at {point(0)}: put `a` outside the part", 0
    if kind == "blind":
        stop = max(3.0, d)
        if common_volume(parts, probe_cylinder(place, d, stop, start=length)) < MIN_FLOOR_MM * math.pi * d * d / 4:
            return False, f"no floor within {stop:g} mm beyond b {point(length)}: it goes through (kind=hole)", 0
    elif walls[:, -1].all():
        return False, f"ends inside the hole at {point(length)}: put `b` outside the part, or kind=blind if it has a floor", 0
    return True, text, len(found)


def probe_cylinder(place, d: float, length: float, start: float = 0.0):
    from build123d import Align, Cylinder, Pos

    return place * Pos(0, 0, start) * Cylinder(d / 2, length, align=(Align.CENTER, Align.CENTER, Align.MIN))


def measure(parts: list, probe: dict) -> tuple[bool, str, int]:
    """(passed, explanation, walls the hole goes through) for one probe against build123d shapes."""
    from build123d import Plane, Vector

    validate(probe, len(parts))
    if probe.get("part") is not None:
        parts = [parts[probe["part"]]]
    kind, d = probe["kind"], float(probe["d"])
    axis = Vector(*probe["b"]) - Vector(*probe["a"])
    length, area = axis.length, math.pi * d * d / 4
    place = Plane(origin=tuple(probe["a"]), z_dir=axis)
    pieces = common_pieces(parts, probe_cylinder(place, d, length))
    filled = sum(float(p.volume) for p in pieces) / (area * length)
    if kind == "solid":
        return (1 - filled) * length <= NOISE_MM, f"{filled:.1%} filled", 0
    if filled * length > NOISE_MM:
        where = coords(max(pieces, key=lambda p: p.volume).bounding_box().center())
        return False, f"BLOCKED near {where}, ~{filled * length:.2g} of {length:.1f} mm is material", 0
    return (True, "clear", 0) if kind == "free" else walled_in(parts, place, probe, length)


def run(parts: list, probe: dict) -> tuple[bool, str]:
    """(passed, explanation) for one probe against build123d shapes."""
    return measure(parts, probe)[:2]


def shapes_of(result) -> list:
    return result.parts or [result.shape]


def needs_probe(source: str) -> bool:
    """Does the model cut holes for screws, bolts or pins?"""
    if FASTENER.search(source):
        return True
    return len(FASTENER_WORD.findall(source)) > 1 and any(not OTHER_USE.search(line) for line in MAYBE.findall(source))


def screw_count(source: str) -> int:
    """Lower bound of screw positions. Every `wall_screw` call with its own arguments is one screw (the same arguments
    again are the same screw), times the literal lists it is looped over. The bare cutters bolt_hole/insert_hole are not
    added up, because a stepped hole is one screw made of two of them: they count as the most often repeated call.
    Anything conditional or computed counts once."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return 0
    constants = {t.id: n.value for n in tree.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
    sites: dict[str, int] = {}  # wall_screw arguments -> times

    def size(node) -> int:
        node = constants.get(node.id) if isinstance(node, ast.Name) else node
        if isinstance(node, (ast.Tuple, ast.List)) and not any(isinstance(e, ast.Starred) for e in node.elts):
            return len(node.elts)
        return 1

    def most(node, times: int) -> int:
        if isinstance(node, ast.If):
            times = 1
        if isinstance(node, ast.Call) and (called := getattr(node.func, "id", "")) in SCREW_CUTTERS:
            if called != "wall_screw":
                return times
            where = ast.dump(ast.Tuple([*node.args, *node.keywords]))
            sites[where] = max(sites.get(where, 0), times)
            return 0
        inside = times * size(node.iter) if isinstance(node, ast.For) else times
        return max((most(child, inside) for child in ast.iter_child_nodes(node)), default=0)

    return most(tree, 1) + sum(sites.values())


def probe_check(result, source: str) -> Check:
    probes = result.meta.get("probes") or []
    if needs_probe(source) and not any(isinstance(p, dict) and p.get("kind") in WALLED for p in probes):
        what = "but no `hole` probe among its META probes" if probes else "but no META probes"
        return Check("probe", "WARN", f"has screw/pin holes {what}: nothing proves they are open; add one `hole` "
                     "(insert: `blind`, keyhole: `slot`) probe per screw", {"missing": True})
    if not probes:
        return Check("probe", "SKIP", "no META probes declared")
    failed, walls = [], 0
    for probe in probes:
        try:
            ok, detail, crossed = measure(shapes_of(result), probe)
        except ProbeError as error:
            return Check("probe", "FAIL", str(error))
        walls += crossed  # one long probe may prove the holes in several walls
        if not ok:
            failed.append(f"{label_of(probe)}: {detail}")
    facts = {"probes": len(probes), "failed": len(failed)}
    if failed:
        more = f" (+{len(failed) - 3} more)" if len(failed) > 3 else ""
        return Check("probe", "FAIL", f"{len(failed)}/{len(probes)} failed: " + "; ".join(failed[:3]) + more, facts)
    names = ", ".join(p.get("what") or p["kind"] for p in probes[:6]) + (", ..." if len(probes) > 6 else "")
    if walls < (screws := screw_count(source)):
        return Check("probe", "WARN", f"{len(probes)} passed ({names}), but they cover {walls} of at least {screws} screw "
                     "holes: add one per screw", {**facts, "screws": screws})
    return Check("probe", "OK", f"{len(probes)} passed: {names}", facts)
