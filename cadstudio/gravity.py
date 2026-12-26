"""Gravity audit: in-use tip-over stability and print-orientation search (overhangs, supports, bed contact)."""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
import trimesh
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from shapely.geometry import MultiPoint, Point
from shapely.ops import nearest_points

from .config import audit_cfg, printer_cfg
from .mesh_check import first_hits, split_bodies
from .report import RANK, Check

CONTACT_TOL_MM = 0.05
FIRST_LAYER_MM = 0.2
SAME_DIRECTION_DOT = 0.996
AS_MODELED_BONUS = 0.5
MAX_STABLE_POSES = 8
STABLE_TIP_DEG = 4.0  # a pose tipping below this is only a last resort
FALLS_TIP_DEG = 1.0
ZERO_CONTACT_CM2 = 0.01
# Penalties far above any support/height score, worst problem first.
FLOATING_PENALTY = 1e5
TIPPING_PENALTY = 1e4
ISLAND_DEPTH_MM = 0.4  # shallower dips under a surface print as slight droop
SAME_HEIGHT_MM = 1e-3


@dataclass
class Footing:
    contact_cm2: float
    tip_deg: float
    margin_mm: float
    weak_side: str


@dataclass
class Orientation:
    label: str
    transform: np.ndarray
    support_cm2: float
    overhang_cm2: float
    contact_cm2: float
    height_mm: float
    tip_deg: float
    fits: bool
    floating: int = 0  # bodies that do not reach the bed
    score: float = 0.0

    def describe(self) -> str:
        return (f"{self.label}: support {self.support_cm2:.1f} cm2, overhang {self.overhang_cm2:.1f} cm2, "
                f"contact {self.contact_cm2:.1f} cm2, h {self.height_mm:.0f} mm")


@dataclass
class PrintPlan:
    chosen: Orientation
    supports: bool
    brim: bool
    mesh: trimesh.Trimesh
    candidates: list[Orientation] = field(default_factory=list)
    plate_only: bool = False  # supports may stand on the bed only, never on or inside the part


def axis_name(vector: np.ndarray) -> str:
    axis = int(np.argmax(np.abs(vector[:2])))
    return ("+" if vector[axis] > 0 else "-") + "XY"[axis]


def footing(mesh: trimesh.Trimesh, com: np.ndarray) -> Footing | None:
    """Support polygon = convex hull of everything touching the lowest plane."""
    zmin = mesh.bounds[0][2]
    touching = mesh.vertices[mesh.vertices[:, 2] < zmin + CONTACT_TOL_MM][:, :2]
    hull = MultiPoint([tuple(p) for p in touching]).convex_hull
    if hull.geom_type != "Polygon" or hull.area < 1.0:
        return None
    point = Point(com[0], com[1])
    distance = hull.exterior.distance(point)
    margin = distance if hull.contains(point) else -distance
    edge_point = nearest_points(hull.exterior, point)[0]
    toward_edge = np.array([edge_point.x - com[0], edge_point.y - com[1]])
    direction = toward_edge if margin >= 0 else -toward_edge
    height = max(com[2] - zmin, 1e-6)
    normals_down = -mesh.face_normals[:, 2]
    on_plane = (normals_down > 0.995) & (mesh.triangles_center[:, 2] < zmin + CONTACT_TOL_MM)
    return Footing(
        contact_cm2=float(mesh.area_faces[on_plane].sum() / 100),
        tip_deg=math.degrees(math.atan2(margin, height)),
        margin_mm=margin,
        weak_side=axis_name(direction) if np.linalg.norm(direction) > 1e-9 else "?",
    )


def use_stability(mesh: trimesh.Trimesh, meta: dict, part_grams: float) -> Check:
    """Model coordinates are the in-use orientation (Z up). Loads are extra masses carried in use."""
    if not meta["standing"]:
        return Check("use", "SKIP", "not free-standing (META standing=False)")
    cfg = audit_cfg()
    weighted = mesh.center_mass * part_grams
    total = part_grams
    for load in meta["loads"]:
        weighted = weighted + np.asarray(load["at"], dtype=float) * float(load["grams"])
        total += float(load["grams"])
    com = weighted / total
    foot = footing(mesh, com)
    load_note = f" incl. {total - part_grams:.0f} g load" if meta["loads"] else ""
    facts = {"part_g": round(part_grams, 1), "com_mm": [round(float(v), 1) for v in com]}
    if foot is None:
        return Check("use", "FAIL", "rests on a point/line, it will fall over — add a flat base", facts)
    facts.update(tip_deg=round(foot.tip_deg, 1), margin_mm=round(foot.margin_mm, 1), weak_side=foot.weak_side)
    summary = f"tips at {foot.tip_deg:.1f} deg toward {foot.weak_side}{load_note} (COM margin {foot.margin_mm:.1f} mm)"
    if foot.tip_deg < cfg["tip_fail_deg"]:
        return Check("use", "FAIL", f"{summary} — falls over; widen base toward {foot.weak_side} or lower COM", facts)
    if foot.tip_deg < cfg["tip_warn_deg"]:
        return Check("use", "WARN", f"{summary} — easy to knock over", facts)
    return Check("use", "OK", summary, facts)


def candidate_directions(mesh: trimesh.Trimesh) -> list[tuple[str, np.ndarray]]:
    """Model-frame directions that would point down (-Z) on the bed."""
    directions = [
        ("as modeled", np.array([0, 0, -1.0])),
        ("top down", np.array([0, 0, 1.0])),
        ("+X down", np.array([1.0, 0, 0])),
        ("-X down", np.array([-1.0, 0, 0])),
        ("+Y down", np.array([0, 1.0, 0])),
        ("-Y down", np.array([0, -1.0, 0])),
    ]
    try:
        transforms, probabilities = trimesh.poses.compute_stable_poses(mesh, n_samples=1)
        for transform, _ in sorted(zip(transforms, probabilities), key=lambda tp: -tp[1])[:MAX_STABLE_POSES]:
            down = transform[:3, :3].T @ np.array([0, 0, -1.0])
            directions.append(("stable face", down / np.linalg.norm(down)))
    except Exception:
        pass
    unique: list[tuple[str, np.ndarray]] = []
    for label, direction in directions:
        if all(np.dot(direction, kept) < SAME_DIRECTION_DOT for _, kept in unique):
            unique.append((label, direction))
    return unique


def floating_count(bodies: list[trimesh.Trimesh], transform: np.ndarray) -> int:
    if len(bodies) < 2:
        return 0
    lowest = [float((body.vertices @ transform[2, :3]).min()) + transform[2, 3] for body in bodies]
    return sum(z > CONTACT_TOL_MM for z in lowest)


def midair_starts(mesh: trimesh.Trimesh) -> list[np.ndarray]:
    """Points where material begins above the bed with nothing under it (a peg hanging from an arm).

    These are the local minima of the surface height that face down; a hole ceiling is not one (it joins its walls), nor
    is the floor of a pocket or sealed void (it faces up)."""
    heights = mesh.vertices[:, 2]
    edges = mesh.edges_unique
    count = len(heights)

    def regions(kept: np.ndarray) -> np.ndarray:
        graph = coo_matrix((np.ones(len(kept)), (kept[:, 0], kept[:, 1])), shape=(count, count))
        return connected_components(graph, directed=False)[1]

    rise = heights[edges[:, 1]] - heights[edges[:, 0]]
    level = regions(edges[np.abs(rise) < SAME_HEIGHT_MM])
    upper = np.where(rise > 0, edges[:, 1], edges[:, 0])[np.abs(rise) >= SAME_HEIGHT_MM]
    lowest = np.ones(level.max() + 1, dtype=bool)
    lowest[level[upper]] = False
    lowest[level[heights < mesh.bounds[0][2] + FIRST_LAYER_MM]] = False
    facing = np.zeros(len(lowest))
    np.add.at(facing, level[mesh.faces], mesh.face_normals[:, 2:3])
    starts = []
    for region in np.flatnonzero(lowest & (facing < 0)):
        vertex = int(np.flatnonzero(level == region)[0])
        limit = heights[vertex] + ISLAND_DEPTH_MM
        near = regions(edges[(heights[edges] < limit).all(axis=1)])
        joined = heights[near == near[vertex]]
        if joined.min() > heights[vertex] - SAME_HEIGHT_MM:
            starts.append(mesh.vertices[vertex])
    return starts


def buried_support_cm2(placed: trimesh.Trimesh) -> float:
    """Area that needs support but has the part itself below it, not the bed: supports there are hard or impossible to remove."""
    down = -placed.face_normals[:, 2] > math.cos(math.radians(audit_cfg()["support_deg"]))
    faces = np.flatnonzero(down & (placed.triangles_center[:, 2] > FIRST_LAYER_MM))
    if not len(faces):
        return 0.0
    origins = placed.triangles_center[faces] - (0, 0, 1e-3)
    _, hit = first_hits(placed, origins, np.tile((0.0, 0.0, -1.0), (len(faces), 1)))
    return float(placed.area_faces[faces[np.unique(hit)]].sum() / 100)


def held_tip_deg(mesh: trimesh.Trimesh, supports: bool, brim: bool) -> float:
    """Tip angle on the bed when the brim and the supported faces widen the footprint."""
    from .slicer import BRIM_WIDTH_MM

    zmin = mesh.bounds[0][2]
    base = MultiPoint(mesh.vertices[mesh.vertices[:, 2] < zmin + CONTACT_TOL_MM][:, :2]).convex_hull
    if brim:
        base = base.buffer(float(BRIM_WIDTH_MM))
    if supports:
        steep = -mesh.face_normals[:, 2] > math.cos(math.radians(audit_cfg()["support_deg"]))
        propped = mesh.triangles[steep & (mesh.triangles_center[:, 2] > zmin + FIRST_LAYER_MM)].reshape(-1, 3)
        base = base.union(MultiPoint(propped[:, :2])).convex_hull
    com = mesh.center_mass
    point = Point(com[0], com[1])
    if base.geom_type != "Polygon" or not base.contains(point):
        return 0.0
    return math.degrees(math.atan2(base.exterior.distance(point), max(com[2] - zmin, 1e-6)))


def evaluate(mesh: trimesh.Trimesh, label: str, down: np.ndarray, bodies: list | None = None) -> Orientation:
    cfg, printer = audit_cfg(), printer_cfg()
    rotation = trimesh.geometry.align_vectors(down, [0, 0, -1.0])
    placed = mesh.copy()
    placed.apply_transform(rotation)
    lift = trimesh.transformations.translation_matrix([0, 0, -placed.bounds[0][2]])
    placed.apply_transform(lift)
    transform = lift @ rotation

    facing_down = -placed.face_normals[:, 2]
    heights = placed.triangles_center[:, 2]
    areas = placed.area_faces
    lifted = heights > FIRST_LAYER_MM
    overhang = lifted & (facing_down > math.cos(math.radians(cfg["overhang_deg"])))
    support = lifted & (facing_down > math.cos(math.radians(cfg["support_deg"])))

    foot = footing(placed, placed.center_mass)
    x, y, z = placed.extents
    fits = z <= printer["bed_z_mm"] and (
        (x <= printer["bed_x_mm"] and y <= printer["bed_y_mm"]) or (y <= printer["bed_x_mm"] and x <= printer["bed_y_mm"])
    )
    return Orientation(
        label=label,
        transform=transform,
        support_cm2=float(areas[support].sum() / 100),
        overhang_cm2=float(areas[overhang].sum() / 100),
        contact_cm2=foot.contact_cm2 if foot else 0.0,
        height_mm=float(z),
        tip_deg=foot.tip_deg if foot else 0.0,
        fits=bool(fits),
        floating=floating_count(bodies or [], transform),
    )


def score(option: Orientation) -> float:
    value = option.support_cm2 * 8 + option.overhang_cm2 * 1.5 + option.height_mm / 25 - min(option.contact_cm2, 25) * 0.3
    if option.tip_deg < 10:
        value += 5
    if option.tip_deg < STABLE_TIP_DEG or option.contact_cm2 < ZERO_CONTACT_CM2:
        value += TIPPING_PENALTY
    if option.floating:
        value += FLOATING_PENALTY
    if option.contact_cm2 < 0.5:
        value += 50
    if not option.fits:
        value += 1e6
    if option.label == "as modeled":
        value -= AS_MODELED_BONUS
    return value


def fixed_orientation(mesh: trimesh.Trimesh, angles_deg) -> Orientation:
    rx, ry, rz = (math.radians(a) for a in angles_deg)
    rotation = trimesh.transformations.euler_matrix(rx, ry, rz, "sxyz")
    down = rotation[:3, :3].T @ np.array([0, 0, -1.0])
    option = evaluate(mesh, f"fixed rot {tuple(angles_deg)}", down)
    placed = mesh.copy().apply_transform(rotation)
    option.transform = trimesh.transformations.translation_matrix([0, 0, -placed.bounds[0][2]]) @ rotation
    return option


def pose_check(placed: trimesh.Trimesh, chosen: Orientation, supports: bool, brim: bool) -> tuple[str, str]:
    """(status, note) for how the part stands on the bed while it prints."""
    grounded = chosen.contact_cm2 >= ZERO_CONTACT_CM2
    if not chosen.fits or (grounded and chosen.tip_deg >= 10):
        return "OK", ""
    note = f"wobbly on bed (tips at {chosen.tip_deg:.0f} deg)" if grounded else "no flat contact with the bed"
    if chosen.tip_deg >= FALLS_TIP_DEG and grounded:
        return "WARN", note
    # A brim only holds a part that has a first layer to attach it to.
    if held_tip_deg(placed, supports, brim and grounded) >= STABLE_TIP_DEG:
        return "WARN", f"{note}, held only by {'supports' if supports else 'the brim'}"
    cause = f"tips at {chosen.tip_deg:.0f} deg" if grounded else "rests on a point/edge"
    return "FAIL", f"falls over on the bed ({cause}): add a flat base or set another print_orientation"


def plan_print(mesh: trimesh.Trimesh, meta: dict) -> tuple[PrintPlan, list[Check]]:
    cfg = audit_cfg()
    bodies, _ = split_bodies(mesh)
    if meta["print_orientation"] == "auto":
        candidates = [evaluate(mesh, label, down, bodies) for label, down in candidate_directions(mesh)]
        for option in candidates:
            option.score = score(option)
        candidates.sort(key=lambda o: o.score)
        chosen = candidates[0]
    else:
        chosen = fixed_orientation(mesh, meta["print_orientation"])
        chosen.floating = floating_count(bodies, chosen.transform)
        candidates = [chosen]

    placed = mesh.copy()
    placed.apply_transform(chosen.transform)
    wanted, reason = meta["supports"], meta.get("unsupported")
    needed = chosen.support_cm2 > cfg["auto_support_cm2"]
    starts = [] if wanted == "on" or chosen.floating else midair_starts(placed)
    # "off" is a hope, not a fact: where material would be printed in the air it counts only with a stated reason.
    overruled = wanted == "off" and not reason and (needed or bool(starts))
    supports = wanted == "on" or overruled or (wanted != "off" and (needed or bool(starts)))
    buried = buried_support_cm2(placed) if needed and wanted != "on" else 0.0
    plate_only = supports and wanted != "on" and (wanted != "auto" or buried <= cfg["auto_support_cm2"])
    footprint = min(placed.extents[0], placed.extents[1])
    tall = placed.extents[2] / max(footprint, 1e-6) > 4
    brim = {"on": True, "off": False}.get(meta["brim"], chosen.contact_cm2 < cfg["brim_below_cm2"] or tall)

    checks = []
    status = "OK" if chosen.fits else "FAIL"
    printer = printer_cfg()
    volume = "x".join(f"{printer[key]:g}" for key in ("bed_x_mm", "bed_y_mm", "bed_z_mm"))
    detail = "" if chosen.fits else f" — does not fit the {printer['machine']} build volume ({volume} mm)"
    alternatives = "; ".join(f"{o.label} {o.score:.1f}" for o in candidates[1:3])
    checks.append(Check(
        "orient", status,
        f"{chosen.describe()}{detail}" + (f" [next: {alternatives}]" if alternatives else ""),
        {"chosen": chosen.label, "score": round(chosen.score, 2)},
    ))

    support_status = "OK"
    support_note = f"supports {'ON (tree)' if supports else 'off'}, brim {'on' if brim else 'off'}"
    if chosen.floating and meta["supports"] != "on":
        # Automatic supports would hide a loose piece; only an explicit "on" says it is meant to hang there.
        support_status = "FAIL"
        support_note = (f"{chosen.floating} of {len(bodies)} bodies float{'s' if chosen.floating == 1 else ''} above the bed "
                        f"(supports {'auto-on' if supports else 'off'}): loose piece or missing union")
    elif supports:
        support_status = "WARN"
        support_note += f" for {chosen.support_cm2:.1f} cm2" + (", from the bed only" if plate_only else "")
        support_note += ("; META says off, overruled: redesign, or state unsupported=\"why it prints without\"" if overruled
                         else " — redesign (chamfers <=45 deg, teardrops) to avoid")
        if starts:
            support_note += f"; {len(starts)} region(s) start in mid-air"
    elif needed:
        support_status = "WARN"
        support_note += f"; {chosen.support_cm2:.1f} cm2 left unsupported: {reason}"
    if starts and not supports:
        where = ", ".join(f"{v:.0f}" for v in starts[0])
        support_note += f"; {len(starts)} region(s) start in mid-air with supports off, first at bed ({where})"
        support_status = "WARN"
    pose_status, pose_note = pose_check(placed, chosen, supports, brim)
    if pose_note:
        support_note += f"; {pose_note}"
        support_status = max(support_status, pose_status, key=RANK.__getitem__)
    checks.append(Check("support", support_status, support_note, {"supports": supports, "brim": brim}))
    if overruled and buried > cfg["auto_support_cm2"]:
        checks.append(Check("inside", "WARN", f"{buried:.1f} cm2 hangs over the part itself, where supports from the bed do not "
                            "reach: slope it 45 deg; or set supports=\"plate\" (short bridges, prints without) or \"on\" (you can "
                            "reach in and remove them)"))
    return PrintPlan(chosen, supports, brim, placed, candidates, plate_only), checks
