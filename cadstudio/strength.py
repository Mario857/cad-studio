"""Strength estimate (APPROXIMATE): peak bending + axial stress on the weakest cross-section along the load path.

For each declared force (META force=[dict(at, newtons, dir)] and META loads, treated as gravity forces) the body nearest to
the load point is sliced by planes perpendicular to the lever arm (load point -> its centre of mass). At each slice the
moment of the force about the section centroid and the section's second moments of area (product of inertia included) give
the stress at every corner of the section. The worst slice is compared with the material's printed strength: strength_z if
the beam axis is within 45 deg of the print Z axis (tension across layers), else strength_xy. Solid-section assumption;
infill, stress concentrations, torsion, creep and layer-line quality are NOT modelled, hence the safety factor.

That search is a guess: on hooks, boxes and assemblies the lever arm crosses sections that carry nothing. So it can only
WARN. Name the section that carries the load, `root=((x, y, z), (nx, ny, nz))` = a point inside it and its normal, on a
force or load entry: then only that section of the real geometry is used, and a low safety factor is a FAIL. Entries with
the same root act together; `loads` are carried for good, so they also need the higher safety factor against creep.
"""

from __future__ import annotations

import ast
import re
from typing import NamedTuple

import numpy as np
import trimesh
from shapely.geometry import Point as ShapelyPoint, Polygon
from shapely.geometry.polygon import orient

from .config import audit_cfg, settings
from .report import Check

GRAVITY = 9.81
SECTIONS = 48
END_MARGIN = 0.02  # skip the very ends of the lever arm (zero moment at the tip, mesh edge at the far end)
Z_AXIS_DOT = 0.707
ROOT_REACH_MM = 1.0  # the root point may sit this far outside its section
CREEP_SF = 5  # plastic under a permanent load keeps stretching far below its strength
LOADS_LINE = re.compile(r"^\s*(?:no\s+(?:\w+\s+)?)?loads?\b[^:=\n]{0,40}:", re.IGNORECASE | re.MULTILINE)
# The answer after `Loads:` that means "carries nothing": the only one that needs no META force/loads.
UNLOADED = re.compile(r"(?:none|no|nothing|unloaded|not\s+loaded|n/a|negligible|decorat\w*)\b", re.IGNORECASE)
MEANINGLESS_SF = 50  # usually a load point resting on solid material, so no lever arm is measured


class Force(NamedTuple):
    at: np.ndarray
    vector: np.ndarray  # newtons
    root: tuple | None  # (point, unit normal)
    permanent: bool


def unit(vector, what: str) -> np.ndarray:
    vector = np.asarray(vector, dtype=float)
    norm = float(np.linalg.norm(vector))
    if vector.shape != (3,) or not np.isfinite(norm) or norm < 1e-9:
        raise ValueError(f"{what} {tuple(vector.tolist())} is not a direction")
    return vector / norm


def forces_of(meta: dict) -> list[Force]:
    """Every declared force and load. ValueError on a direction or root normal without a direction."""
    def force(item, newtons, direction, permanent):
        root = item.get("root")
        if root is not None:
            root = (np.asarray(root[0], dtype=float), unit(root[1], "root normal"))
        return Force(np.asarray(item["at"], dtype=float), newtons * direction, root, permanent)

    found = [force(i, float(i["newtons"]), unit(i.get("dir", (0, 0, -1)), "force dir"), False)
             for i in meta.get("force") or [] if float(i["newtons"]) > 0]
    return found + [force(i, float(i["grams"]) * GRAVITY / 1000, np.array([0.0, 0.0, -1.0]), True)
                    for i in meta.get("loads") or [] if float(i["grams"]) > 0]


def same_root(a: tuple, b: tuple) -> bool:
    return bool(np.allclose(a[0], b[0], atol=0.01) and abs(float(a[1] @ b[1])) > 0.9999)


def grouped(forces: list[Force]) -> list[list[Force]]:
    """Forces that share a declared root act together; every guess stays on its own."""
    groups: list[list[Force]] = []
    for force in forces:
        mates = [g for g in groups if force.root is not None and g[0].root is not None and same_root(g[0].root, force.root)]
        if mates:
            mates[0].append(force)
        else:
            groups.append([force])
    return groups


def bodies_of(mesh: trimesh.Trimesh) -> list[trimesh.Trimesh]:
    """Separate solids, each with its own internal voids: a loose block next to the part does not make it stronger."""
    shells = mesh.split(only_watertight=False)
    solids = sorted((s for s in shells if s.volume > 0), key=lambda s: s.volume)
    if len(solids) < 2:
        return [mesh]
    owned = {id(s): [s] for s in solids}
    for void in (s for s in shells if s.volume <= 0):
        for solid in solids:
            if (solid.bounds[0] <= void.bounds[0]).all() and (solid.bounds[1] >= void.bounds[1]).all():
                owned[id(solid)].append(void)
                break
    return [trimesh.util.concatenate(group) if len(group) > 1 else group[0] for group in owned.values()]


def nearest_body(bodies: list[trimesh.Trimesh], point: np.ndarray) -> trimesh.Trimesh:
    if len(bodies) == 1:
        return bodies[0]
    return min(bodies, key=lambda b: 0.0 if b.contains([point])[0] else float(b.nearest.on_surface([point])[1][0]))


def section_stress(polygons: list[Polygon], loads: list[tuple[np.ndarray, float]]) -> float | None:
    """Peak stress (MPa) in a planar section under loads [(bending moment vector in plane coordinates, axial force)].

    Bending is solved for both axes together (product of inertia), so an L or an angled rib gets the stress of its real
    extreme fibre. Each load may be absent, so at every corner only the loads that pull (or press) the same way add up.
    """
    area = sum(p.area for p in polygons)
    if area < 1e-6:
        return None
    first, second, corners = np.zeros(2), np.zeros((2, 2)), []
    for poly in polygons:
        poly = orient(poly, 1.0)
        corners.append(np.asarray(poly.exterior.coords))
        for ring in [poly.exterior, *poly.interiors]:
            p, q = np.asarray(ring.coords)[:-1], np.asarray(ring.coords)[1:]
            cross = p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]
            first += ((p + q) * cross[:, None]).sum(axis=0) / 6
            outer = (p + q).T @ ((p + q) * cross[:, None]) + p.T @ (p * cross[:, None]) + q.T @ (q * cross[:, None])
            second += outer / 24
    centroid = first / area
    second -= area * np.outer(centroid, centroid)
    if np.linalg.det(second) <= 1e-9:
        return None
    arms = np.concatenate(corners) - centroid
    # sigma = g . r with integral(r x sigma) = M  ->  second @ g = (-My, Mx)
    bending = np.array([arms @ np.linalg.solve(second, (-m[1], m[0])) for m, _ in loads])
    peak = max(np.maximum(bending, 0).sum(axis=0).max(), np.maximum(-bending, 0).sum(axis=0).max())
    return float(peak) + sum(axial for _, axial in loads) / area


def stress_of(polygons: list[Polygon], to_3d: np.ndarray, normal: np.ndarray, forces: list[Force]):
    """(MPa or None, centroid xyz) for the forces acting on a section of the part."""
    area = sum(p.area for p in polygons)
    centroid = sum((np.asarray(p.centroid.coords[0]) * p.area for p in polygons)) / area
    centroid = (to_3d @ np.array([*centroid, 0, 1.0]))[:3]
    loads = [((to_3d[:3, :3].T @ np.cross(f.at - centroid, f.vector))[:2], abs(float(f.vector @ normal))) for f in forces]
    return section_stress(polygons, loads), centroid


def root_section(bodies: list[trimesh.Trimesh], forces: list[Force]):
    """Return (MPa, unit normal, centroid xyz) in the one section region at the shared root, or None if nothing is there."""
    where, normal = forces[0].root
    found = []
    for body in bodies:
        path = body.section(plane_origin=where, plane_normal=normal)
        if path is None:
            continue
        planar, to_3d = path.to_2D()
        here = ShapelyPoint((np.linalg.inv(to_3d) @ np.append(where, 1.0))[:2])
        found += [(p.distance(here), p, to_3d) for p in planar.polygons_full if p.is_valid]
    found = [f for f in found if f[0] < ROOT_REACH_MM]
    if not found:
        return None
    _, region, to_3d = min(found, key=lambda f: f[0])
    stress, centroid = stress_of([region], to_3d, normal, forces)
    return None if stress is None else (stress, normal, centroid)


def worst_section(mesh: trimesh.Trimesh, force: Force):
    """Return (peak MPa, axis unit vector, location xyz) over sections along the lever arm, or None."""
    lever = mesh.center_mass - force.at
    if np.linalg.norm(lever) < 1e-6:
        return None
    axis = lever / np.linalg.norm(lever)
    t_end = float(((mesh.vertices - force.at) @ axis).max())
    if t_end <= 0:
        return None
    worst = None
    for t in np.linspace(t_end * END_MARGIN, t_end * (1 - END_MARGIN), SECTIONS):
        path = mesh.section(plane_origin=force.at + axis * t, plane_normal=axis)
        if path is None:
            continue
        planar, to_3d = path.to_2D()
        polygons = [p for p in planar.polygons_full if p.is_valid]
        if not polygons:
            continue
        stress, centroid = stress_of(polygons, to_3d, axis, [force])
        if stress is not None and (worst is None or stress > worst[0]):
            worst = (stress, axis, centroid)
    return worst


def material_strength(material: str) -> tuple[float, float, str]:
    table = settings()["materials"]
    # A user preset ("AzureFilm ABS PLUS @BBL H2C ...") takes the values of the material its name contains.
    words = re.split(r"[^A-Z0-9]+", material.upper())
    named = next((k for k in sorted(table, key=len, reverse=True) if set(k.split("-")) <= set(words)), None)
    key = material if material in table else named or "PLA"
    note = "" if key == material else f"; {key} values used for {material!r}" if named else (
        f"; no strength data for {material!r}, PLA values used")
    entry = table[key]
    return float(entry.get("strength_xy_mpa", 40)), float(entry.get("strength_z_mpa", 20)), note


def undeclared(source: str) -> Check:
    """No force and no loads in META. That is an answer only when the docstring says the part carries nothing; anything
    else is a WARN, so that `ready to print` and --strict see a part whose strength nobody looked at."""
    try:
        docstring = ast.get_docstring(ast.parse(source)) or ""
    except SyntaxError:
        docstring = ""
    stated = ""
    for line in LOADS_LINE.finditer(docstring):
        answer = docstring[line.end():].split("\n", 1)[0].strip()
        if line.group().lstrip().lower().startswith("no") or UNLOADED.match(answer):
            return Check("strength", "SKIP", "unloaded: see `Loads:` in the docstring")
        stated = stated or answer
    if stated:
        return Check("strength", "WARN", "the docstring states a load (`Loads:`) that nothing checks: declare it as META "
                     "force/loads with root=, or start the line with \"none\" if the part carries nothing")
    return Check("strength", "WARN", "nobody said what this part carries: declare META force/loads with root=, or write a "
                 "`Loads:` line in the docstring (\"Loads: none\" is an answer)")


def strength_check(mesh: trimesh.Trimesh, meta: dict, plan, source: str = "") -> Check:
    try:
        forces = forces_of(meta)
    except ValueError as error:
        return Check("strength", "FAIL", str(error))
    if not forces:
        return undeclared(source)
    cfg = audit_cfg()
    warn_sf, fail_sf = float(cfg.get("safety_factor", 3)), float(cfg.get("safety_factor_fail", 1.5))
    creep_sf = float(cfg.get("safety_factor_creep", CREEP_SF))
    xy, z, note = material_strength(meta["material"])
    rotation = plan.chosen.transform[:3, :3]
    bodies = bodies_of(mesh)

    best = None  # rank, then what the summary needs
    for group in grouped(forces):
        root = group[0].root
        held = [f for f in group if f.permanent] if root is not None else []
        cases = [(group, warn_sf)] + ([(held, creep_sf)] if held else [])
        for case, target in cases:
            if root is not None:
                result = root_section(bodies, case)
            else:
                result = worst_section(nearest_body(bodies, case[0].at), case[0])
            if result is None and root is not None:
                where = tuple(round(float(v), 2) for v in root[0])
                return Check("strength", "FAIL", f"no material at declared root {where}: the arm is not there")
            if result is None:
                continue
            stress, axis, where = result
            printed_z = abs(float((rotation @ axis)[2])) > Z_AXIS_DOT
            allowed = z if printed_z else xy
            factor = allowed / max(stress, 1e-9)
            # A declared root always outranks a guess, then what breaks, then what is furthest below its target.
            rank = (root is None, factor >= fail_sf, factor / target)
            if best is None or rank < best[0]:
                best = (rank, factor, stress, allowed, where, printed_z, case, target)
    if best is None:
        return Check("strength", "WARN", "could not slice a load path (load point at centre of mass?)")
    (guess, *_), factor, stress, allowed, where, printed_z, case, target = best
    facts = {"stress_mpa": round(stress, 2), "allowed_mpa": allowed, "safety_factor": round(factor, 2),
             "at_xyz": [round(float(v), 1) for v in where]}
    together = f", {len(case)} loads together" if len(case) > 1 else ""
    summary = (f"~{stress:.1f} MPa peak vs {allowed:g} MPa {'Z (across layers)' if printed_z else 'XY (along layers)'}, "
               f"safety factor ~{factor:.1f} near {facts['at_xyz']} "
               f"[{'rough beam estimate' if guess else 'beam at declared root'}{together}, solid section{note}]")
    if guess and factor < warn_sf:
        return Check("strength", "WARN", f"{summary} — a guess at where it breaks: declare root= on the load, or "
                     "justify by hand calculation", facts)
    if factor < fail_sf:
        return Check("strength", "FAIL", f"{summary} — will likely break; thicken the weakest section or reorient", facts)
    if factor < target:
        why = f"creep: a permanent load needs {target:g}" if target == creep_sf else f"below target {target:g}"
        return Check("strength", "WARN", f"{summary} — {why}", facts)
    if guess and factor > MEANINGLESS_SF:
        summary += " — too high to mean much: declare root= on the load to check the section that carries it"
    return Check("strength", "OK", summary, facts)
