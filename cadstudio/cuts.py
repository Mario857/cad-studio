"""Find subtractions that remove nothing: the usual reason why a finished part has no screw hole or slot.

`watch(path)` wraps build123d's `-` while a model runs. Only calls made from the model file itself are looked at.
The result handed back is always build123d's own. A harmless cut is silenced with a trailing `# cut: optional`.
"""

from __future__ import annotations

import ast
import re
import sys
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

NOTHING_MM3 = 0.02
TOUCH_MM = 1e-3
FLIP_SHARE = 0.25  # a cutter counts as "went the other way" when this much of it would then be inside the part
OPTIONAL = re.compile(r"#\s*cut:\s*optional\b")
MAX_CODE = 60
EXPLAIN = 3  # misses of one line that are examined; the first ones may miss for a second reason


@dataclass
class Site:
    """One `-` in the source; a loop or helper function runs it many times."""

    first: int
    last: int
    code: str
    total: int = 0
    empty: int = 0
    where: str = ""
    explained: int = 0
    solved: bool = False


@dataclass
class CutLog:
    path: Path
    source: str = ""
    sites: dict = field(default_factory=dict)
    known: tuple = (None, 0.0)  # last result and its volume: the next cut usually starts from it

    def notes(self) -> list[str]:
        lines = self.source.splitlines()
        texts = []
        for site in sorted(self.sites.values(), key=lambda s: s.first):
            if not site.empty or any(OPTIONAL.search(line) for line in lines[site.first - 1:site.last]):
                continue
            times = f" ({site.empty} of {site.total} cuts)" if site.total > 1 else ""
            texts.append(f"line {site.first} `{site.code}`: removes nothing{times}, {site.where}")
        return texts

    def clear(self) -> None:
        self.sites.clear()

    def volume(self, shape) -> float:
        return self.known[1] if shape is self.known[0] else float(shape.volume)

    def record(self, frame, part, cutters: list, result) -> None:
        if part._dim != 3:
            return
        cutters = [c for c in cutters if c is not None and c._dim == 3]
        unclear = [c for c in cutters if not surely_cuts(part, c)]
        missed = []
        if unclear:
            before, after = self.volume(part), float(result.volume)
            self.known = (result, after)
            if before - after < NOTHING_MM3:
                missed = cutters = [c for c in cutters if c.volume > NOTHING_MM3]
            elif len(cutters) > 1:
                missed = [c for c in unclear if common_volume(part, c) < NOTHING_MM3 < c.volume]
        if not cutters:
            return
        key = (frame.f_code, frame.f_lasti)
        site = self.sites.get(key) or self.sites.setdefault(key, self.site(frame))
        site.total += len(cutters)
        site.empty += len(missed)
        for cutter in missed[:EXPLAIN - site.explained]:
            if site.solved:
                break
            text, site.solved = self.explain(part, cutter)
            site.explained += 1
            if site.solved or not site.where:
                site.where = text

    def site(self, frame) -> Site:
        first, last, start, end = list(frame.f_code.co_positions())[frame.f_lasti // 2]
        first = first or frame.f_lineno
        last = last or first
        lines = self.source.splitlines()[first - 1:last]
        if start is not None and end is not None and lines:  # columns are utf-8 byte offsets
            lines[-1] = lines[-1].encode()[:end].decode(errors="ignore")
            lines[0] = lines[0].encode()[start:].decode(errors="ignore")
        code = " ".join(" ".join(lines).split())
        return Site(first, last, shorten(code))

    def explain(self, part, cutter) -> tuple[str, bool]:
        """(what is wrong with this cutter, whether a cure was found)."""
        side = outside(box(part), box(cutter))
        text = f"the cutter lies outside the part ({side} side)" if side else "the cutter misses the part"
        axis, distance = flipped(part, cutter)
        if axis:
            text += f"; {distance:.3g} mm further {axis} it would cut"
            if type(cutter).__name__ == "Part" and "extrude(" in self.source:  # not a plain Box, Cylinder, ...
                text += ": extrude went the other way?" + (" (clockwise points flip it)" if "Polygon(" in self.source else "")
        return text, bool(axis)


def shorten(code: str) -> str:
    """At most MAX_CODE characters; in a long `a - b - c` the cutter is the last operand, so keep that."""
    if len(code) <= MAX_CODE:
        return code
    try:
        node = ast.parse(code).body[0].value
        if isinstance(node, ast.BinOp):
            code = "... - " + ast.get_source_segment(code, node.right)
    except (SyntaxError, AttributeError):
        pass
    return code if len(code) <= MAX_CODE else code[:MAX_CODE] + "..."


def box(shape) -> tuple:
    """(xmin, ymin, zmin, xmax, ymax, zmax); never meshes, so the later STL export is unaffected."""
    from OCP.Bnd import Bnd_Box
    from OCP.BRepBndLib import BRepBndLib

    bounds = Bnd_Box()
    BRepBndLib.AddOptimal_s(shape.wrapped, bounds, False, False)
    low, high = bounds.CornerMin(), bounds.CornerMax()
    return low.X(), low.Y(), low.Z(), high.X(), high.Y(), high.Z()


def outside(part: tuple, cutter: tuple) -> str:
    """Side of the part on which the whole cutter lies ('+Z'; the widest gap), or '' when the boxes overlap."""
    gaps = [(cutter[i] - part[i + 3], f"+{axis}") for i, axis in enumerate("XYZ")]
    gaps += [(part[i] - cutter[i + 3], f"-{axis}") for i, axis in enumerate("XYZ")]
    gap, side = max(gaps)
    return side if gap > -TOUCH_MM else ""


def flipped(part, cutter) -> tuple[str, float]:
    """Shortest move by the cutter's own length that makes it cut: it was extruded or turned the wrong way."""
    from build123d import Pos

    bounds, needed = box(cutter), cutter.volume * FLIP_SHARE
    moves = [(bounds[i + 3] - bounds[i], i, sign) for i in range(3) for sign in (1, -1)]
    for length, i, sign in sorted(moves):
        moved = Pos(*(sign * length if k == i else 0 for k in range(3))) * cutter
        if not outside(box(part), box(moved)) and common_volume(part, moved) > needed:
            return ("+" if sign > 0 else "-") + "XYZ"[i], length
    return "", 0.0


def common_volume(part, cutter) -> float:
    common = part & cutter
    pieces = common if isinstance(common, (list, tuple)) else [common]
    return sum(float(getattr(p, "volume", 0.0) or 0.0) for p in pieces)


def surely_cuts(part, cutter) -> bool:
    """Cheap proof for the usual case (several times faster than volumes): the cutter's middle lies inside both."""
    middle = cutter.center()
    return solid_contains(cutter, middle) and solid_contains(part, middle)


def solid_contains(shape, point) -> bool:
    return any(solid.is_inside(point) for solid in shape.solids())


@contextmanager
def watch(path: Path):
    """Yield a CutLog filled while the model file `path` runs; build123d is restored on any exit."""
    from build123d import Compound, Shape

    log = CutLog(path, path.read_text() if path.exists() else "")
    filename = str(path)
    originals = [(cls, cls.__dict__["__sub__"]) for cls in (Shape, Compound) if "__sub__" in cls.__dict__]

    def wrap(original):
        def __sub__(self, other):
            frame = sys._getframe(1)
            if frame.f_code.co_filename != filename:
                return original(self, other)
            cutters = [other] if other is None or isinstance(other, Shape) else list(other)
            result = original(self, other if len(cutters) == 1 and cutters[0] is other else cutters)
            try:
                log.record(frame, self, cutters, result)
            except Exception:  # an observer must never break a build
                pass
            return result

        return __sub__

    try:
        for cls, original in originals:
            cls.__sub__ = wrap(original)
        yield log
    finally:
        for cls, original in originals:
            cls.__sub__ = original
