"""Functional probes: does the hole go through, is the path free, is the root solid?

The other checks prove that a part prints. A probe proves one thing it must DO. Each probe is a cylinder of
diameter `d` from point `a` to point `b` in model coordinates (mm), compared with the exact B-rep:
  hole   a screw/rod/pin passes: the cylinder is empty AND >= 1 mm of its length is surrounded by material
  free   nothing in the way (driver access, swing path, finger room, cable route)
  solid  completely filled (hook root, rib attached, floor under a pocket)
META probes=[dict(kind="hole", a=(x,y,z), b=(x,y,z), d=4.0, what="top wall screw")]; optional part=<list index>.
"""

from __future__ import annotations

import math
import re

from .report import Check

KINDS = ("hole", "free", "solid")
RING_MM = 1.2         # material is looked for this far around a hole
MIN_ENGAGE_MM = 1.0
NOISE_MM = 0.02       # length of probe (full cross-section) treated as numerical noise; absolute, so a long probe hides nothing
FASTENER = re.compile(
    r"\b(?:bolt_hole|insert_hole|nut_trap|pin_hole)\(|^[A-Z_]*(?:SCREW|BOLT|MOUNT\w*_HOLE)\w*\s*=", re.MULTILINE)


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
        raise ProbeError(f'bad probe {text!r}; expected "hole|free|solid:x,y,z>x,y,z:d"') from None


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


def common_volume(parts: list, tool) -> float:
    total = 0.0
    for part in parts:
        inter = part & tool
        for piece in inter if isinstance(inter, (list, tuple)) else [inter]:
            total += float(getattr(piece, "volume", 0.0) or 0.0)
    return total


def run(parts: list, probe: dict) -> tuple[bool, str]:
    """(passed, explanation) for one probe against build123d shapes."""
    from build123d import Align, Cylinder, Plane, Vector

    validate(probe, len(parts))
    if probe.get("part") is not None:
        parts = [parts[probe["part"]]]
    kind, d = probe["kind"], float(probe["d"])
    axis = Vector(*probe["b"]) - Vector(*probe["a"])
    length, area = axis.length, math.pi * d * d / 4
    place, up = Plane(origin=tuple(probe["a"]), z_dir=axis), (Align.CENTER, Align.CENTER, Align.MIN)
    filled = common_volume(parts, place * Cylinder(d / 2, length, align=up)) / (area * length)
    if kind == "solid":
        return (1 - filled) * length <= NOISE_MM, f"{filled:.1%} filled"
    clear = filled * length <= NOISE_MM
    text = "clear" if clear else f"BLOCKED, ~{filled * length:.2g} of {length:.1f} mm is material"
    if kind == "free":
        return clear, text
    outer = d / 2 + RING_MM
    ring = place * (Cylinder(outer, length, align=up) - Cylinder(d / 2, length, align=up))
    engaged = common_volume(parts, ring) / (math.pi * outer**2 - area)
    if clear and engaged < MIN_ENGAGE_MM:
        return False, "no material around it: the hole or the wall it belongs to is not there"
    return clear, f"{text}, {engaged:.1f} mm of wall around it"


def shapes_of(result) -> list:
    return result.parts or [result.shape]


def probe_check(result, source: str) -> Check:
    probes = result.meta.get("probes") or []
    if FASTENER.search(source) and probes and not any(isinstance(p, dict) and p.get("kind") == "hole" for p in probes):
        return Check("probe", "WARN", "has screw/pin holes but no `hole` probe among its META probes", {"missing": True})
    if not probes:
        if FASTENER.search(source):
            return Check("probe", "WARN", "has screw/pin holes but no META probes: nothing proves they are open; "
                         "add one `hole` probe per screw", {"missing": True})
        return Check("probe", "SKIP", "no META probes declared")
    failed = []
    for probe in probes:
        try:
            ok, detail = run(shapes_of(result), probe)
        except ProbeError as error:
            return Check("probe", "FAIL", str(error))
        if not ok:
            failed.append(f"{label_of(probe)}: {detail}")
    facts = {"probes": len(probes), "failed": len(failed)}
    if failed:
        more = f" (+{len(failed) - 3} more)" if len(failed) > 3 else ""
        return Check("probe", "FAIL", f"{len(failed)}/{len(probes)} failed: " + "; ".join(failed[:3]) + more, facts)
    names = ", ".join(p.get("what") or p["kind"] for p in probes[:6]) + (", ..." if len(probes) > 6 else "")
    return Check("probe", "OK", f"{len(probes)} passed: {names}", facts)
