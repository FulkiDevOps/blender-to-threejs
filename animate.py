"""Clean a GLB model, add a looping animation and export it for the web.

blender --background --python animate.py -- input.glb output.glb [max_triangles]
"""
import math
import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
source, target = args[0], args[1]
max_triangles = int(args[2]) if len(args) > 2 else 100_000
SECONDS, FPS = 6, 30

# Start from an empty scene
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, SECONDS * FPS + 1

bpy.ops.import_scene.gltf(filepath=source)
meshes = [o for o in scene.objects if o.type == "MESH"]
if not meshes:
    sys.exit("No meshes found in " + source)

# Generated models often have far more triangles than a web page needs
for o in meshes:
    o.data.calc_loop_triangles()
total = sum(len(o.data.loop_triangles) for o in meshes)
if total > max_triangles:
    for o in meshes:
        o.modifiers.new("Reduce", "DECIMATE").ratio = max_triangles / total

# Center the model on the floor and scale it to one unit
bpy.context.view_layer.update()
corners = [o.matrix_world @ Vector(c) for o in meshes for c in o.bound_box]
low = Vector(min(c[i] for c in corners) for i in range(3))
high = Vector(max(c[i] for c in corners) for i in range(3))
scale = 1 / max(high - low)

pivot = bpy.data.objects.new("Pivot", None)    # this is what moves
offset = bpy.data.objects.new("Offset", None)  # this keeps the model centered
for o in (pivot, offset):
    scene.collection.objects.link(o)
offset.parent = pivot
offset.scale = (scale,) * 3
offset.location = (-(low.x + high.x) / 2 * scale, -(low.y + high.y) / 2 * scale, -low.z * scale)
for o in scene.objects:
    if o.parent is None and o is not pivot:
        o.parent = offset

# One full turn with a soft up and down movement. The last frame equals the first, so it loops.
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
STEPS = 24
for step in range(STEPS + 1):
    t = step / STEPS
    frame = 1 + t * SECONDS * FPS
    pivot.rotation_euler.z = t * 2 * math.pi
    pivot.location.z = 0.04 * (1 - math.cos(t * 2 * math.pi))
    pivot.keyframe_insert("rotation_euler", index=2, frame=frame)
    pivot.keyframe_insert("location", index=2, frame=frame)

bpy.ops.export_scene.gltf(
    filepath=target,
    export_format="GLB",
    export_apply=True,        # apply the triangle reduction
    export_animations=True,
)
print(f"Saved {target}: {total:,} triangles in, limit {max_triangles:,}")
