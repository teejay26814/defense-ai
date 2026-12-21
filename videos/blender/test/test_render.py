"""Headless Blender smoke test: a lit rounded cube on a floor, one Cycles still at 540x960."""
import bpy, os
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 48
scene.render.resolution_x, scene.render.resolution_y = 540, 960
bpy.ops.mesh.primitive_plane_add(size=20)
floor = bpy.context.object
m = bpy.data.materials.new("floor"); m.use_nodes = True
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.86, 0.88, 0.92, 1)
floor.data.materials.append(m)
bpy.ops.mesh.primitive_cube_add(size=1.4, location=(0, 0, 0.7))
cube = bpy.context.object
bev = cube.modifiers.new("bevel", "BEVEL"); bev.width = 0.18; bev.segments = 6
cm = bpy.data.materials.new("cube"); cm.use_nodes = True
p = cm.node_tree.nodes["Principled BSDF"]
p.inputs["Base Color"].default_value = (0.15, 0.34, 0.84, 1); p.inputs["Roughness"].default_value = 0.35
cube.data.materials.append(cm)
cube.rotation_euler = (0, 0, 0.6)
bpy.ops.object.light_add(type="AREA", location=(-2.5, -2.5, 4)); key = bpy.context.object
key.data.energy = 900; key.data.size = 3
bpy.ops.object.light_add(type="AREA", location=(3, 2, 2.5)); rim = bpy.context.object
rim.data.energy = 300; rim.data.color = (0.75, 0.85, 1.0)
bpy.ops.object.camera_add(location=(3.2, -4.6, 2.6))
cam = bpy.context.object; scene.camera = cam
c = cam.constraints.new("TRACK_TO"); c.target = cube; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
world = bpy.data.worlds.new("w"); scene.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.62, 0.78, 0.95, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6
scene.render.filepath = os.path.abspath("test.png")
bpy.ops.render.render(write_still=True)
print("rendered", scene.render.filepath)
