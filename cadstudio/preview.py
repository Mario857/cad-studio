"""One small PNG (880 x 900 px, about 10-30 KB) with four labelled views, made for a single look by a person or an agent.

Drawn with a depth buffer, not a plotting library: holes, slots and loose pieces show exactly, without triangle seams.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import trimesh

PANEL = 440           # px per view; the sheet is 2 x 2 plus a title line
TITLE = 20
FILL = 0.84           # share of a panel that the part may cover
STEP = 0.6            # sample spacing in px, below 1 so no pixel of a surface is missed
CHUNK = 4_000_000     # samples held in memory at once
BASE_COLOR = np.array([90, 150, 225])
FLAT = 0.4            # a part lower than this share of its longest side shows its top instead of its side
LIGHT = np.array([-0.35, 0.45, 0.82])  # in view space: from the upper left, towards the viewer
VIEWS = {  # name: (elevation, azimuth) of the viewer in degrees, axes named (right, up) in the straight views
    "front": (0, -90, "X right, Z up"),
    "right side": (0, 0, "Y right, Z up"),
    "from front right, above": (28, -55, ""),
    "from behind, below": (-28, 125, ""),
    "top": (90, -90, "X right, Y up"),
}


def view_matrix(elevation: float, azimuth: float) -> np.ndarray:
    """Rows: right, up, towards the viewer."""
    e, a = np.radians([elevation, azimuth])
    toward = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    right = np.array([-np.sin(a), np.cos(a), 0.0])
    return np.array([right, np.cross(toward, right), toward])


def samples(tri: np.ndarray):
    """Yield (triangle index, points) covering each projected triangle at STEP px; `tri` is (n, 3, 3) in px."""
    edges = np.linalg.norm(np.roll(tri, -1, axis=1)[..., :2] - tri[..., :2], axis=2)
    longest = edges.argmax(axis=1)
    rows = np.arange(len(tri))
    a, b, c = (tri[rows, (longest + k) % 3] for k in range(3))
    length = edges[rows, longest]
    cross = (b - a)[:, 0] * (c - a)[:, 1] - (b - a)[:, 1] * (c - a)[:, 0]
    along = np.ceil(length / STEP).astype(int) + 2
    across = np.ceil(np.abs(cross) / np.maximum(length, 1e-9) / STEP).astype(int) + 2
    count = along * across
    group = np.cumsum(count) // CHUNK
    for g in np.unique(group):
        chosen = np.flatnonzero(group == g)
        index = np.repeat(chosen, count[chosen])
        local = np.arange(len(index)) - np.repeat(np.cumsum(count[chosen]) - count[chosen], count[chosen])
        u = (local % along[index] / (along[index] - 1))[:, None]
        v = (local // along[index] / (across[index] - 1))[:, None]
        yield index, (1 - v) * (a[index] + u * (b[index] - a[index])) + v * c[index]


def draw(mesh: trimesh.Trimesh, elevation: float, azimuth: float) -> np.ndarray:
    """PANEL x PANEL x 3 uint8 picture, orthographic, scaled to fit."""
    matrix = view_matrix(elevation, azimuth)
    points = mesh.vertices @ matrix.T
    low, high = points.min(axis=0), points.max(axis=0)
    points = (points - (low + high) / 2) * (FILL * PANEL / max((high - low)[:2].max(), 1e-6)) + [PANEL / 2, PANEL / 2, 0]
    normals = mesh.face_normals @ matrix.T
    front = np.flatnonzero(normals[:, 2] > 1e-6)
    depth, face = np.full(PANEL * PANEL, -np.inf), np.full(PANEL * PANEL, -1)
    for index, p in samples(points[mesh.faces[front]]):
        x, y = np.clip(p[:, 0].astype(int), 0, PANEL - 1), np.clip(PANEL - 1 - p[:, 1].astype(int), 0, PANEL - 1)
        pixel, order = y * PANEL + x, np.argsort(p[:, 2], kind="stable")
        nearest = np.full(PANEL * PANEL, -1)
        nearest[pixel[order]] = order  # the last write wins: the sample nearest to the viewer
        hit = np.flatnonzero(nearest >= 0)
        hit = hit[p[nearest[hit], 2] > depth[hit]]
        depth[hit], face[hit] = p[nearest[hit], 2], front[index[nearest[hit]]]
    image = np.full((PANEL * PANEL, 3), 255.0)
    seen = face >= 0
    shade = 0.45 + 0.6 * np.clip(normals[face[seen]] @ (LIGHT / np.linalg.norm(LIGHT)), 0, 1)
    image[seen] = np.clip(BASE_COLOR * shade[:, None], 0, 255)
    shown = np.where(seen[:, None], normals[face], 0).reshape(PANEL, PANEL, 3)
    outline(image.reshape(PANEL, PANEL, 3), depth.reshape(PANEL, PANEL), shown)
    return image.reshape(PANEL, PANEL, 3).astype(np.uint8)


def outline(image: np.ndarray, depth: np.ndarray, normal: np.ndarray) -> None:
    """Dark lines where the surface bends sharply or jumps in depth: makes edges, holes and steps readable."""
    flat = np.where(np.isfinite(depth), depth, -1e6)
    for axis in (0, 1):
        near, far = [slice(None)] * 2, [slice(None)] * 2
        near[axis], far[axis] = slice(None, -1), slice(1, None)
        near, far = tuple(near), tuple(far)
        bend = (normal[near] * normal[far]).sum(axis=2) < 0.85
        slope = 3 + 3 / np.maximum(np.minimum(normal[near][..., 2], normal[far][..., 2]), 0.15)
        line = (bend | (np.abs(flat[near] - flat[far]) > slope)) & (np.isfinite(depth[near]) | np.isfinite(depth[far]))
        image[near][line] = image[near][line] * 0.35


def same_pose(a: trimesh.Trimesh, b: trimesh.Trimesh) -> bool:
    return len(a.faces) == len(b.faces) and np.allclose(a.face_normals, b.face_normals, atol=1e-3)


def render(use_mesh: trimesh.Trimesh, print_mesh: trimesh.Trimesh | None, target: Path) -> Path:
    """Front, right side (flat parts: top), above, and the print pose if it differs, else from behind/below."""
    from PIL import Image, ImageDraw, ImageFont

    x, y, z = use_mesh.extents
    names = ["front", "top" if z < FLAT * max(x, y) else "right side", "from front right, above", "from behind, below"]
    panels = [(f"{n} ({VIEWS[n][2]})" if VIEWS[n][2] else n, use_mesh, *VIEWS[n][:2]) for n in names]
    if print_mesh is not None and not same_pose(use_mesh, print_mesh):
        elevation, azimuth, _ = VIEWS["from front right, above"]
        panels[3] = ("as printed, bed below", print_mesh, elevation, azimuth)
    sheet = Image.new("RGB", (2 * PANEL, 2 * PANEL + TITLE), "white")
    pen, font = ImageDraw.Draw(sheet), ImageFont.load_default(15)
    pen.text((6, 2), f"{target.parent.parent.name}   in use: X {x:.1f} x Y {y:.1f} x Z {z:.1f} mm", fill="black", font=font)
    for i, (title, mesh, elevation, azimuth) in enumerate(panels):
        corner = (i % 2 * PANEL, TITLE + i // 2 * PANEL)
        sheet.paste(Image.fromarray(draw(mesh, elevation, azimuth)), corner)
        pen.text((corner[0] + 6, corner[1] + 4), title, fill="black", font=font)
    sheet.quantize(64).save(target)
    return target
