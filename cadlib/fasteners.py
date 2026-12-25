"""Metric fastener cutters. Every cutter points down (-Z) from z=0: position it on the surface and subtract."""

from build123d import Align, Cone, Cylinder, Part, Pos, RegularPolygon, Rot, extrude

from .fit import _offset, hole_d

DOWN = (Align.CENTER, Align.CENTER, Align.MAX)

# clearance hole, socket-head diameter/height, countersink diameter, hex nut across-flats/height,
# heat-set insert hole diameter/depth (CNC Kitchen style inserts).
METRIC = {
    "M2":   dict(clear=2.4, head_d=3.8, head_h=2.0, csk_d=4.4, nut_af=4.0, nut_h=1.6, insert_d=3.2, insert_h=3.0),
    "M2.5": dict(clear=2.9, head_d=4.5, head_h=2.5, csk_d=5.5, nut_af=5.0, nut_h=2.0, insert_d=3.6, insert_h=4.0),
    "M3":   dict(clear=3.4, head_d=5.5, head_h=3.0, csk_d=6.3, nut_af=5.5, nut_h=2.4, insert_d=4.0, insert_h=4.0),
    "M4":   dict(clear=4.5, head_d=7.0, head_h=4.0, csk_d=8.4, nut_af=7.0, nut_h=3.2, insert_d=5.6, insert_h=5.0),
    "M5":   dict(clear=5.5, head_d=8.5, head_h=5.0, csk_d=10.4, nut_af=8.0, nut_h=4.0, insert_d=6.4, insert_h=6.0),
    "M6":   dict(clear=6.6, head_d=10.0, head_h=6.0, csk_d=12.6, nut_af=10.0, nut_h=5.0, insert_d=8.0, insert_h=7.0),
    "M8":   dict(clear=8.6, head_d=13.0, head_h=8.0, csk_d=16.6, nut_af=13.0, nut_h=6.5, insert_d=9.7, insert_h=8.0),
}
NUT_CLEARANCE = 0.3
# Countersunk wood / chipboard screws (DIN 7505 heads 7/8/9/10 mm): what walls and furniture really get. bolt_hole(head="csk") only.
WOOD = {
    "W3.5": dict(clear=4.0, csk_d=7.6),
    "W4":   dict(clear=4.5, csk_d=8.6),
    "W4.5": dict(clear=5.0, csk_d=9.6),
    "W5":   dict(clear=5.5, csk_d=10.6),
}


def spec(size: str) -> dict:
    if size not in METRIC and size not in WOOD:
        raise ValueError(f"unknown fastener {size!r}; options: {', '.join([*METRIC, *WOOD])}")
    return METRIC.get(size) or WOOD[size]


def bolt_hole(size: str, depth: float, head: str | None = "socket", head_depth: float | None = None) -> Part:
    """Through/blind clearance hole of `depth`; head = 'socket' (counterbore), 'csk' (countersink) or None."""
    s = spec(size)
    if size in WOOD and head == "socket":
        raise ValueError(f"{size} is a countersunk wood screw: use head='csk' (or None)")
    clear = s["clear"] + _offset("hole_offset")  # calibrated per material, see fit.py
    cutter = Cylinder(clear / 2, depth, align=DOWN)
    if head == "socket":
        cutter += Cylinder(s["head_d"] / 2 + 0.3, head_depth or s["head_h"] + 0.2, align=DOWN)
    elif head == "csk":
        sink = (s["csk_d"] - clear) / 2
        cutter += Cone(clear / 2, s["csk_d"] / 2, sink, align=DOWN)
    return cutter


def nut_trap(size: str, depth: float | None = None, rotation: float = 0) -> Part:
    """Hex pocket (flats along X by default); add `bolt_hole` for the shank. ISO 4032 nuts can be 4.7 (M5) / 6.8 (M8)
    high and nyloc nuts higher: pass `depth` for those."""
    s = spec(size)
    hexagon = RegularPolygon((s["nut_af"] + NUT_CLEARANCE + _offset("hole_offset")) / 2, 6, major_radius=False, rotation=rotation)
    return Pos(0, 0, -(depth or s["nut_h"] + 0.3)) * extrude(hexagon, depth or s["nut_h"] + 0.3)


def insert_hole(size: str, depth: float | None = None) -> Part:
    """Blind hole for a SHORT heat-set insert, with a small lead-in chamfer and melt overflow room.
    Standard-length inserts (CNC Kitchen M3 5.7, M4 8.1, M5 9.5 mm) stick out: pass depth = insert length + 1."""
    s = spec(size)
    hole_depth = depth or s["insert_h"] + 1.0
    radius = (s["insert_d"] + _offset("hole_offset")) / 2
    return Cylinder(radius, hole_depth, align=DOWN) + Cone(radius + 0.4, radius, 0.4, align=DOWN)


def pin_hole(diameter: float, depth: float) -> Part:
    """Vertical hole that prints at `diameter`."""
    return Cylinder(hole_d(diameter) / 2, depth, align=DOWN)


# Rotation that turns a cutter pointing down (-Z) into the direction the screw is driven.
INTO = {"-Z": (0, 0, 0), "+Z": (180, 0, 0), "+X": (0, -90, 0), "-X": (0, 90, 0), "+Y": (90, 0, 0), "-Y": (-90, 0, 0)}
SCREW_MARGIN = 1.0
DRIVER_D, DRIVER_REACH = 12.0, 60.0


def _direction(into: str) -> tuple[int, int, int]:
    if into not in INTO:
        raise ValueError(f"into={into!r}: the direction the screw is driven, one of {', '.join(INTO)}")
    return tuple((1 if into[0] == "+" else -1) * (axis == into[1]) for axis in "XYZ")


def wall_screw(size: str, at: tuple, into: str, thickness: float, head: str | None = "csk") -> Part:
    """Screw hole cutter already turned and placed. `at` = point on the surface the user sees (the head sinks in
    there), `into` = direction the screw is driven ("-Y" ...), through `thickness` of plastic plus 1 mm margin."""
    _direction(into)
    return Pos(*at) * Rot(*INTO[into]) * bolt_hole(size, thickness + SCREW_MARGIN, head)


def screw_probes(size: str, at: tuple, into: str, thickness: float, what: str = "") -> list[dict]:
    """META probes matching `wall_screw` with a head: hole open, head recess there, room for the driver."""
    spec(size)
    nominal, direction = float(size[1:]), _direction(into)

    def along(mm: float) -> tuple:
        return tuple(round(p + mm * d, 4) for p, d in zip(at, direction))

    name = what or f"{size} screw"
    return [
        dict(kind="hole", a=along(-1), b=along(thickness + 1), d=nominal, what=name),
        dict(kind="free", a=along(0.5), b=along(0), d=1.5 * nominal, what=f"{name} head"),
        dict(kind="free", a=along(0), b=along(-DRIVER_REACH), d=DRIVER_D, what=f"{name} driver"),
    ]
