import bpy
import os
from mathutils import Vector

MODEL_PATH = os.environ.get("MODEL_PATH")
OUTPUT_DIR = "output"

if not MODEL_PATH or not os.path.isfile(MODEL_PATH):
    raise RuntimeError("MODEL_PATH must point to the generated Ara 3D GLB file.")

os.makedirs(OUTPUT_DIR, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=MODEL_PATH)

scene = bpy.context.scene
try:
    scene.render.engine = "BLENDER_EEVEE_NEXT"
except Exception:
    scene.render.engine = "BLENDER_EEVEE"

scene.render.resolution_x = 256
scene.render.resolution_y = 256
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.image_settings.color_depth = "8"
scene.render.image_settings.compression = 15
scene.render.film_transparent = True
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "Medium High Contrast"
scene.view_settings.exposure = 0
scene.view_settings.gamma = 1

world = bpy.data.worlds.new("Studio World")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.22, 0.25, 0.31, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.65
scene.world = world

meshes = [obj for obj in scene.objects if obj.type == "MESH"]
if not meshes:
    raise RuntimeError("The imported GLB contains no mesh objects.")

corners = []
for obj in meshes:
    corners.extend([obj.matrix_world @ Vector(corner) for corner in obj.bound_box])

min_x = min(v.x for v in corners)
max_x = max(v.x for v in corners)
min_y = min(v.y for v in corners)
max_y = max(v.y for v in corners)
min_z = min(v.z for v in corners)
max_z = max(v.z for v in corners)

center_x = (min_x + max_x) / 2
model_height = max_z - min_z
if model_height <= 0:
    raise RuntimeError("Could not determine the imported character's height.")

target = Vector((center_x, (min_y + max_y) / 2, min_z + model_height * 0.88))
camera_data = bpy.data.cameras.new("Portrait Camera")
camera = bpy.data.objects.new("Portrait Camera", camera_data)
scene.collection.objects.link(camera)
camera.location = Vector((center_x, min_y - max(1.0, model_height * 0.88), target.z + 0.02))
camera.rotation_euler = (target - camera.location).to_track_quat("-Z", "Y").to_euler()
camera.data.lens = 72
camera.data.dof.use_dof = False
scene.camera = camera

def area_light(name, location, energy, size, color):
    data = bpy.data.lights.new(name, "AREA")
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = Vector(location)
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    data.color = color
    obj.rotation_euler = (target - obj.location).to_track_quat("-Z", "Y").to_euler()

area_light("Key Softbox", (center_x - 2.4, min_y - 2.0, target.z + 2.0), 520, 3.0, (1.0, 0.84, 0.70))
area_light("Fill Softbox", (center_x + 2.2, min_y - 1.2, target.z + 0.5), 300, 2.5, (0.72, 0.83, 1.0))
area_light("Hair Rim", (center_x, max_y + 1.5, target.z + 1.8), 420, 2.0, (1.0, 0.90, 0.72))

jaw_keys = []
for obj in meshes:
    if obj.data.shape_keys:
        for key in obj.data.shape_keys.key_blocks:
            if key.name.lower().replace("_", "") == "jawopen":
                jaw_keys.append(key)

if not jaw_keys:
    available = sorted({
        key.name
        for obj in meshes if obj.data.shape_keys
        for key in obj.data.shape_keys.key_blocks
    })
    raise RuntimeError("The GLB did not import a jawOpen shape key. Available shape keys: " + ", ".join(available[:80]))

for key in jaw_keys:
    key.value = 0.0
scene.render.filepath = os.path.join(OUTPUT_DIR, "mouth-closed.png")
bpy.ops.render.render(write_still=True)

for key in jaw_keys:
    key.value = 0.68
scene.render.filepath = os.path.join(OUTPUT_DIR, "mouth-open.png")
bpy.ops.render.render(write_still=True)

print("Rendered matching 256x256 Discord-ready transparent PNGTuber expressions.")
