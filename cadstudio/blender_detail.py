"""Runs INSIDE Blender (or the `bpy` wheel), never imported by cadstudio: the surface work of `./cad detail`.

    python blender_detail.py job.json          (job written by cadstudio/detail.py)

Two modes, chosen per piece in the model's detail.py:
  wall    a closed, textured sleeve is joined to the outside of a finished part. It only adds material on that wall.
  sculpt  the body is modelled anew as a distance field by the recipe's `sculpt(k)`; the exact working solids are then cut
          out of it (`cut`) and joined to it (`add`).
1 Blender unit = 1 mm. Only stdlib + numpy + bpy.
"""

from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

import bpy  # isort: skip  (the bpy wheel only exposes the others after bpy is imported)
import numpy as np
from mathutils import Vector, noise  # isort: skip

TAU = 2 * math.pi
STEP = 0.45           # mm between sleeve points: about one extrusion width, finer would not print
SLEEVE_KEEP, SCULPT_KEEP = 0.3, 0.2  # share of triangles left after simplifying; keeps the slicer fast


# ---- textures: depth in mm for every point. u = 0..1 around the wall, z = mm, p = (n, 3) positions, length = mm around

def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def texture_woven(u, z, p, length):
    stakes, strand_h = max(6, round(length / 14.3)), 7.6
    row = np.floor(z / strand_h)
    v = z / strand_h - row - 0.5
    front = 0.5 + 0.5 * np.cos(TAU * stakes * u + math.pi * row)  # 1: strand passes in front of a stake, 0: behind it
    reeds = 1 - 0.16 * (1 - np.abs(np.cos(3 * math.pi * (v + 0.5))))
    strand = 2.3 * np.sqrt(np.clip(1 - (2 * v) ** 2, 0, 1)) * front ** 0.8 * reeds
    return np.maximum(strand, 1.15 * np.cos(TAU * stakes * u) ** 2)


def texture_knit(u, z, p, length):
    stitches, stitch_h = max(8, round(length / 9.2)), 7.2
    c = u * stitches
    side = np.abs(2 * (c - np.floor(c)) - 1)
    t = z / stitch_h - 0.95 * side
    f = t - np.floor(t) - 0.5
    across = np.sqrt(np.clip(1 - ((side - 0.5) / 0.5) ** 2, 0, 1))
    ply = 1 - 0.12 * (0.5 + 0.5 * np.cos(TAU * (2 * f + 1.5 * side)))
    return 1.9 * (0.12 + 0.88 * (0.5 + 0.5 * np.cos(TAU * f)) ** 0.75) * across ** 0.8 * ply


def texture_bark(u, z, p, length):
    out = np.empty(len(p))
    for i, (x, y, h) in enumerate(p):
        wander = noise.noise(Vector((x * 0.03, y * 0.03, h * 0.02))) * 5
        near = noise.voronoi(Vector(((x + wander) * 0.13, (y + wander) * 0.13, h * 0.03)))[0]
        plate = min(1, (near[1] - near[0]) * 3.2)
        fine = noise.fractal(Vector((x * 0.35, y * 0.35, h * 0.09)), 0.9, 2.1, 4)
        broad = 0.8 + 0.2 * noise.noise(Vector((x * 0.08, y * 0.08, h * 0.05)))
        out[i] = 2.0 * plate ** 0.7 * broad + 0.28 * fine * plate + 0.12
    return np.clip(out, 0, 2.5)


def find_texture(name: str, recipe):
    found = getattr(recipe, f"texture_{name}", None) or globals().get(f"texture_{name}")
    if found is None:
        known = sorted(k[8:] for k in globals() if k.startswith("texture_"))
        raise SystemExit(f"Error: no texture {name!r}; known: {', '.join(known)}, or define texture_{name}() in detail.py")
    return found


# ---- meshes

def add_object(name, vertices, faces):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(np.asarray(vertices).tolist(), [], [list(f) for f in faces])
    mesh.validate()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def load(path):
    data = np.load(path)
    return add_object(Path(path).stem, data["vertices"], data["faces"].tolist())


def triangles(obj):
    mesh = obj.data
    mesh.calc_loop_triangles()
    vertices = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    faces = np.empty(len(mesh.loop_triangles) * 3, dtype=np.int32)
    mesh.vertices.foreach_get("co", vertices)
    mesh.loop_triangles.foreach_get("vertices", faces)
    return vertices.reshape(-1, 3), faces.reshape(-1, 3)


def apply(obj, kind, **settings):
    modifier = obj.modifiers.new(kind, kind)
    for key, value in settings.items():
        setattr(modifier, key, value)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.modifier_apply(modifier=modifier.name)


def combine(obj, other, operation):
    apply(obj, "BOOLEAN", operation=operation, object=other, solver="MANIFOLD")
    bpy.data.objects.remove(other)
    if not obj.data.polygons:
        raise SystemExit(f"Error: {operation} left nothing: one of the solids is not closed")


def volume(obj) -> float:
    vertices, faces = triangles(obj)
    a, b, c = (vertices[faces[:, i]].astype(float) for i in range(3))
    return float(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)


def shared_volume(obj, tool) -> float:
    """mm3 that `obj` loses when `tool` is taken away. (Asked for an empty intersection, Blender hands back the whole mesh.)"""
    rest = obj.copy()
    rest.data = obj.data.copy()
    bpy.context.collection.objects.link(rest)
    before = volume(rest)
    apply(rest, "BOOLEAN", operation="DIFFERENCE", object=tool, solver="MANIFOLD")
    found = before - volume(rest)
    bpy.data.objects.remove(rest)
    return found


def measure(obj, paths) -> list[float]:
    """Common volume with every solid in `paths`. First a cube of 1 cm across its lowest corner of material must register:
    on a mesh that is not closed the boolean silently does nothing, which would read as "nothing in the way"."""
    if not paths:
        return []
    vertices, _ = triangles(obj)
    x, y, z = vertices[vertices[:, 2].argmin()]
    cube = [(x + 5 * i, y + 5 * j, z + 5 * k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    control = add_object("control", cube, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    if shared_volume(obj, control) <= 0:
        raise SystemExit("Error: the finished mesh is not closed, so nothing can be measured on it")
    bpy.data.objects.remove(control)
    found = []
    for path in paths:
        tool = load(path)
        found.append(shared_volume(obj, tool))
        bpy.data.objects.remove(tool)
    return found


# ---- mode "wall"

def outline(wall, count):
    """`count` points around the wall at z=0, evenly spaced, with outward normals. A circle is a square with full corners."""
    length, width, r = wall["l"] / 2, wall["w"] / 2, wall["r"]
    a, b = length - r, width - r
    arc = r * math.pi / 2
    runs = [(2 * b, (length, -b), 0), (arc, (a, b), 0), (2 * a, (a, width), 1), (arc, (-a, b), 1),
            (2 * b, (-length, b), 2), (arc, (-a, -b), 2), (2 * a, (-a, -width), 3), (arc, (a, -b), 3)]
    total = sum(run[0] for run in runs)
    points, normals = np.empty((count, 2)), np.empty((count, 2))
    for i in range(count):
        s = total * i / count
        for k, (size, start, quarter) in enumerate(runs):
            if s < size or k == 7:
                break
            s -= size
        angle = quarter * math.pi / 2
        if k % 2:                                                    # corner: `start` is its centre
            angle += s / r if r else 0
            normals[i] = math.cos(angle), math.sin(angle)
            points[i] = np.array(start) + r * normals[i]
        else:                                                        # straight run, counter-clockwise
            normals[i] = math.cos(angle), math.sin(angle)
            points[i] = np.array(start) + s * np.array((-math.sin(angle), math.cos(angle)))
    return points, normals, total


def sleeve(wall, texture):
    """Closed ring: textured outside, hidden inside the wall; at both z ends the texture fades to nothing."""
    z0, z1 = wall["z"]
    total = outline(wall, 8)[2] + TAU * max(wall["grow"], 0)
    count, rows = int(total / STEP), int((z1 - z0) / STEP) + 1
    points, normals, _ = outline(wall, count)
    zs = np.linspace(z0, z1, rows)
    z = np.repeat(zs, count)
    base, out = np.tile(points, (rows, 1)), np.tile(normals, (rows, 1))
    spread = (wall["grow"] * z / wall["h"])[:, None]
    middle = np.column_stack([points + normals * wall["grow"] / 2, np.zeros(count)])
    where = np.tile(middle, (rows, 1))
    where[:, 2] = z
    depth = np.clip(texture(np.tile(np.arange(count) / count, rows), z, where, total), 0, None) * wall.get("depth", 1.0)
    fade = max(1.75 * float(depth.max()), 2.0)                       # smooth start, never flatter than 45 deg
    fade = min(fade, (z1 - z0) / 2)
    mask = smooth(z0, z0 + fade, z) * (1 - smooth(z1 - fade, z1, z))
    hidden = -wall["sag"] - 0.25                                     # just under the surface: vanishes where mask = 0
    offset = hidden + (depth - hidden) * mask
    inner = -wall["sag"] - 0.6 * wall["thick"]
    rings = [np.column_stack([base + out * (spread + o[:, None]), z]) for o in (offset, np.full(len(z), inner))]
    grid = np.arange(rows * count).reshape(rows, count)
    after, n = np.roll(grid, -1, axis=1), rows * count
    a, b, c, d = grid[:-1], after[:-1], after[1:], grid[1:]
    faces = [np.stack([a, b, c, d], -1), np.stack([a, d, c, b], -1) + n,
             np.stack([grid[0], grid[0] + n, after[0] + n, after[0]], -1),
             np.stack([grid[-1], after[-1], after[-1] + n, grid[-1] + n], -1)]
    obj = add_object("sleeve", np.concatenate(rings), np.concatenate([f.reshape(-1, 4) for f in faces]).tolist())
    apply(obj, "DECIMATE", ratio=SLEEVE_KEEP)
    return obj


# ---- mode "sculpt"

class Kit:
    """What `sculpt(k)` works with. A shape is an array of distances to its surface (mm, negative inside) on the grid
    k.x, k.y, k.z; k.ay = |y| makes a pair, left and right. Combine shapes with blend/carve and return the last one."""

    def __init__(self, piece: str, box, voxel: float):
        self.piece, self.voxel = piece, voxel
        self.low = np.array(box[0], dtype=float) - 4 * voxel
        axes = [np.arange(a, b + 4 * voxel, voxel, dtype=np.float32) for a, b in zip(self.low, box[1])]
        self.x, self.y, self.z = np.meshgrid(*axes, indexing="ij")
        self.ay = np.abs(self.y)

    def _y(self, pair):
        return self.ay if pair else self.y

    def ellipsoid(self, centre, radii, pair=False):
        p = (self.x - centre[0], self._y(pair) - centre[1], self.z - centre[2])
        near = np.sqrt(sum((q / r) ** 2 for q, r in zip(p, radii)))
        slope = np.sqrt(sum((q / r**2) ** 2 for q, r in zip(p, radii))) + 1e-6
        return near * (near - 1) / slope

    def limb(self, a, b, ra, rb=None, pair=False):
        """Round bar from a to b, radius ra to rb: legs, arms, snouts."""
        rb = ra if rb is None else rb
        d = np.subtract(b, a, dtype=float)
        x, y, z = self.x - a[0], self._y(pair) - a[1], self.z - a[2]
        t = np.clip((x * d[0] + y * d[1] + z * d[2]) / (d @ d), 0, 1)
        return np.sqrt((x - t * d[0]) ** 2 + (y - t * d[1]) ** 2 + (z - t * d[2]) ** 2) - (ra + (rb - ra) * t)

    def tube(self, path, ra, rb=None):
        """Round cord through the points of `path`: tails, handles, smiles."""
        rb, n = ra if rb is None else rb, len(path) - 1
        shape = None
        for i in range(n):
            part = self.limb(path[i], path[i + 1], ra + (rb - ra) * i / n, ra + (rb - ra) * (i + 1) / n)
            shape = part if shape is None else np.minimum(shape, part)
        return shape

    @staticmethod
    def blend(a, b, soft=5.0):
        """Union with a soft, `soft` mm wide seam."""
        h = np.clip(0.5 + 0.5 * (b - a) / soft, 0, 1)
        return b * (1 - h) + a * h - soft * h * (1 - h)

    def common(self, a, b, soft=0.5):
        return -self.blend(-a, -b, soft)

    def carve(self, a, b, soft=0.8):
        """a without b, with a rounded edge."""
        return self.common(a, -b, soft)

    @staticmethod
    def _spread(layer, step):
        """One layer moved sideways by 0.85 voxel in every direction: a slope a little steeper than 45 deg, without steps."""
        def pushed(spots):
            moved = layer
            for shift in spots:
                moved = step(moved, np.roll(layer, shift, axis=(0, 1)))
            return moved

        cross = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        square = cross + [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        return layer + 0.85 * (0.6 * pushed(cross) + 0.4 * pushed(square) - layer)

    def _row(self, z):
        return int(np.clip(round((z - self.low[2]) / self.voxel), 0, self.z.shape[2] - 1))

    def stand(self, body, up_to):
        """Fill flat undersides between the bed and z = up_to, so chin, belly and snout print without support."""
        body = body.copy()
        for k in range(self._row(up_to), 0, -1):
            body[:, :, k - 1] = np.minimum(body[:, :, k - 1], self._spread(body[:, :, k], np.maximum))
        return body

    def hollow(self, body, wall, like=None):
        """Empty the body, leaving `wall` mm. The ceiling is a ridge along y = 0 that slopes down at 45 deg to both sides,
        so nothing inside needs support. `like`: do not enter what was added after this earlier shape (ears, tail)."""
        natural = np.maximum(body + wall, wall - self.z)
        if like is not None:
            natural = np.maximum(natural, like + wall)
        inside = natural.copy()
        inside[:, :, -1] = self.voxel                                # nothing above the grid
        ridge = self.ay[:, :, 0] - self.voxel
        for k in range(inside.shape[2] - 1, 0, -1):
            reach = np.minimum(self._spread(inside[:, :, k], np.minimum) - 0.1 * self.voxel, ridge)
            inside[:, :, k - 1] = np.maximum(natural[:, :, k - 1], reach)
        for axis in (0, 1, 2) * 2:                                   # the layer steps would print as small ledges
            inside = 0.5 * inside + 0.25 * (np.roll(inside, 1, axis) + np.roll(inside, -1, axis))
        # A pointed ridge: on a flat one, even 2 mm wide, the slicer stands trees that nobody can take out.
        point = min(1.2, wall - 1.2)
        column = inside[:, int(np.argmin(self.ay[0, :, 0])), :]
        height = np.where((column < 0).any(axis=1), self.low[2] + self.voxel * (column.shape[1] - 1 - (column[:, ::-1] < 0).argmax(axis=1)), -1e3)
        wedge = (self.z - height[:, None, None] - point + 1.2 * self.ay) / 1.56
        near = np.maximum(self.ay - 2.5, height[:, None, None] - 1.5 - self.z)
        inside = np.minimum(inside, np.maximum(np.maximum(wedge, near), natural - point))  # never thinner than 1.2 mm
        inside = np.maximum(inside, wall - self.z)
        room = float((inside < 0).sum()) * self.voxel**3 / 1000
        print(f"@@NOTE@@ {self.piece}: hollow {room:.0f} cm3 before the working parts")
        return np.maximum(body, -inside)

    def mesh(self, field):
        bpy.utils.expose_bundled_modules()
        import openvdb

        band = 4 * self.voxel
        grid = openvdb.FloatGrid(band)
        grid.copyFromArray(np.clip(np.maximum(field, -self.z), -band, band).astype(np.float32), tolerance=0)
        grid.transform = openvdb.createLinearTransform(self.voxel)
        vertices, tris, quads = grid.convertToPolygons(isovalue=0, adaptivity=0)
        if not len(vertices):
            raise SystemExit("Error: sculpt() returned an empty shape")
        obj = add_object("sculpt", vertices + self.low, quads.tolist() + tris.tolist())
        apply(obj, "DECIMATE", ratio=SCULPT_KEEP)
        return obj


# ---- picture

def picture(job):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene, groups = bpy.context.scene, job["groups"]

    def paint(name, color, roughness):
        mat = bpy.data.materials.new(name)
        if mat.node_tree is None:
            mat.use_nodes = True
        node = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        node.inputs["Base Color"].default_value = (*color, 1)
        node.inputs["Roughness"].default_value = roughness
        return mat

    plastic, turn = paint("plastic", job["color"], 0.45), math.radians(job["turn"])
    spin = np.array([[math.cos(turn), -math.sin(turn), 0], [math.sin(turn), math.cos(turn), 0], [0, 0, 1]])
    shown = []
    for group in groups:
        parts = []
        for path, shift in group:
            data = np.load(path)
            parts.append(((data["vertices"] + np.array(shift)) @ spin.T, data["faces"].tolist()))
        shown.append(parts)
    low = np.array([np.min([v.min(axis=0) for v, _ in parts], axis=0) for parts in shown])
    high = np.array([np.max([v.max(axis=0) for v, _ in parts], axis=0) for parts in shown])
    pitch = float((high - low)[:, 0].max()) * 1.18
    tall = float(high[:, 2].max())
    for i, parts in enumerate(shown):
        move = np.array([(i - (len(shown) - 1) / 2) * pitch - (low[i][0] + high[i][0]) / 2, 0, 0])
        for vertices, faces in parts:
            add_object("shown", vertices + move, faces).data.materials.append(plastic)
    across = pitch * len(shown)
    floor = add_object("table", [(-9e3, -9e3, 0), (9e3, -9e3, 0), (9e3, 9e3, 0), (-9e3, 9e3, 0)], [(0, 1, 2, 3)])
    floor.data.materials.append(paint("table", (0.72, 0.70, 0.66), 0.8))

    size = max(across, tall) / 600
    for spot, wide, power, angles in (((-520, -260, 420), 220, 8e6, (52, 0, -62)), ((500, -500, 500), 600, 2e6, (55, 0, 45))):
        lamp = bpy.data.lights.new("lamp", "AREA")
        lamp.size, lamp.energy = wide * size, power * size**2
        obj = bpy.data.objects.new("lamp", lamp)
        obj.location, obj.rotation_euler = [v * size for v in spot], [math.radians(v) for v in angles]
        scene.collection.objects.link(obj)
    world = bpy.data.worlds.new("sky")
    if world.node_tree is None:
        world.use_nodes = True
    sky = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    sky.inputs[0].default_value, sky.inputs[1].default_value = (0.85, 0.9, 1, 1), 0.22
    scene.world = world

    camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    scene.collection.objects.link(camera)
    scene.camera, camera.data.lens, camera.data.clip_end = camera, 85, 1e5
    width = job["width"]
    height = int(width * np.clip((tall * 1.3 + pitch * 0.15) / across, 0.31, 0.75))
    distance = max(across * 1.04 / (36 / 85), 1.4 * tall * 85 / 36 * width / height) + float((high - low)[:, 1].max()) / 2
    target, tilt = Vector((0, 0, tall * 0.47)), math.radians(20)
    camera.location = target + Vector((0, -math.cos(tilt), math.sin(tilt))) * distance
    camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
    render = scene.render
    render.engine, render.resolution_x, render.resolution_y, render.filepath = "CYCLES", width, height, job["out"]
    scene.cycles.device, scene.cycles.samples, scene.cycles.use_denoising = "CPU", job["samples"], True
    render.image_settings.file_format = "PNG"
    for attribute, value in (("view_transform", "AgX"), ("look", "AgX - Medium High Contrast")):
        try:
            setattr(scene.view_settings, attribute, value)
        except TypeError:
            pass
    bpy.ops.render.render(write_still=True)


def main() -> None:
    job = json.loads(Path(sys.argv[-1]).read_text())
    spec = importlib.util.spec_from_file_location("recipe", job["recipe"])
    recipe = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(recipe)
    measured = []
    for task in job["build"]:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        if task.get("wall"):
            obj = load(task["solid"])
            combine(obj, sleeve(task["wall"], find_texture(task["look"], recipe)), "UNION")
        else:
            kit = Kit(task["piece"], task["sculpt"]["box"], task["sculpt"].get("voxel", 0.5))
            obj = kit.mesh(recipe.sculpt(kit))
        for path in task["cut"]:
            combine(obj, load(path), "DIFFERENCE")
        for path in task["add"]:
            combine(obj, load(path), "UNION")
        vertices, faces = triangles(obj)
        np.savez(task["out"], vertices=vertices, faces=faces)
        measured.append(measure(obj, task["measure"]))
    for solid, paths in job["measure"]:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        measured.append(measure(load(solid), paths))
    Path(job["measured"]).write_text(json.dumps(measured))
    if job.get("picture"):
        picture(job["picture"])
    print("@@DONE@@ blender", bpy.app.version_string)


if __name__ == "__main__":
    main()
