"""2.5D test shot: flat 2D Tolu in a toon-shaded 3D Lagos market stall (Blender, EEVEE).

Run from this folder:
  /root/.venvs/blender/bin/python scene.py still     # one check still -> still.png
  /root/.venvs/blender/bin/python scene.py anim      # 3 s preview -> frames/ (then ffmpeg)
Saves tolu-25d.blend next to it so the shot stays editable.
"""
import bpy, math, os, sys

MODE = sys.argv[-1] if sys.argv[-1] in ("still", "anim") else "still"
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, FRAMES = 24, 72
W, H = 540, 960

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = "BLENDER_EEVEE"
S.render.resolution_x, S.render.resolution_y = W, H
S.render.fps = FPS
S.frame_start, S.frame_end = 1, FRAMES
S.view_settings.view_transform = "Standard"
S.render.film_transparent = False
# flat toon shading needs few samples; 8 keeps edges clean and renders far faster on software GL
if hasattr(S, "eevee"):
    S.eevee.taa_render_samples = 8


def hexc(h, k=1.0):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92 for c in srgb]
    return (lin[0] * k, lin[1] * k, lin[2] * k, 1)


# ---- toon material: lit shading quantised into 3 flat steps, darkest step never black
def toon(name, color):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfDiffuse")
    bsdf.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.0, hexc(color, 0.55)
    e[1].position, e[1].color = 0.25, hexc(color, 0.8)
    e.new(0.55).color = hexc(color, 1.0)
    emit = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(bsdf.outputs[0], s2r.inputs[0])
    nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], emit.inputs["Color"])
    nt.links.new(emit.outputs[0], out.inputs["Surface"])
    return m


INK = bpy.data.materials.new("ink")
INK.use_nodes = True
INK.node_tree.nodes.clear()
_o = INK.node_tree.nodes.new("ShaderNodeOutputMaterial")
_e = INK.node_tree.nodes.new("ShaderNodeEmission")
_e.inputs["Color"].default_value = hexc("#2a2230")
INK.node_tree.links.new(_e.outputs[0], _o.inputs["Surface"])
INK.use_backface_culling = True


def finish(obj, mat, outline=0.025):
    obj.data.materials.append(mat)
    if outline:
        obj.data.materials.append(INK)
        sol = obj.modifiers.new("ink", "SOLIDIFY")
        sol.thickness = -outline
        sol.use_flip_normals = True
        sol.material_offset = 1
    return obj


def box(name, size, loc, color, outline=0.025, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = o.modifiers.new("bev", "BEVEL"); b.width = bevel; b.segments = 3
    return finish(o, toon(name, color), outline)


def cyl(name, r, h, loc, color, outline=0.02, verts=24, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=verts, rotation=rot)
    o = bpy.context.object; o.name = name
    return finish(o, toon(name, color), outline)


def ball(name, r, loc, color, scale=(1, 1, 1), outline=0.015):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12)
    o = bpy.context.object; o.name = name; o.scale = scale
    bpy.ops.object.shade_smooth()
    return finish(o, toon(name, color), outline)


# ================= the market =================
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
finish(bpy.context.object, toon("ground", "#c8a77d"), outline=0)

# our stall: counter, top plank, poles, striped roof with a scalloped valance
box("counter", (2.8, 0.8, 1.0), (0, 0, 0.5), "#8a5a36")
box("counter-top", (3.0, 0.95, 0.08), (0, 0, 1.04), "#a56d43")
for x in (-1.35, 1.35):
    for y in (-0.38, 0.9):
        cyl(f"pole{x}{y}", 0.05, 2.6, (x, y, 1.3), "#7a4a2a", outline=0.012)
for i in range(12):
    x = -1.5 + 0.25 + i * 0.25
    col = "#2557d6" if i % 2 == 0 else "#f5f7fb"
    box(f"roof{i}", (0.25, 1.7, 0.05), (x, 0.26, 2.62), col, outline=0.012)
    cyl(f"scallop{i}", 0.125, 0.04, (x, -0.59, 2.6), col, outline=0.01, rot=(math.pi / 2, 0, 0))

# rice sack on the counter, with its red band and price tag
ball("sack", 0.36, (0.78, 0.05, 1.5), "#efe9db", scale=(1, 0.8, 1.25))
cyl("sack-top", 0.16, 0.16, (0.78, 0.05, 1.98), "#e2dccb", outline=0.012)
box("band", (0.62, 0.02, 0.13), (0.78, -0.24, 1.66), "#e03131", outline=0.008)
box("tag", (0.56, 0.02, 0.26), (0.78, -0.27, 1.36), "#ffffff", outline=0.01)
bpy.ops.object.text_add(location=(0.78, -0.285, 1.31), rotation=(math.pi / 2, 0, 0))
txt = bpy.context.object
txt.data.body = "N28,000"
txt.data.align_x = "CENTER"
txt.data.size = 0.15
txt.data.extrude = 0.004
txt.data.materials.append(toon("price-ink", "#10131f"))
bpy.ops.object.text_add(location=(0.78, -0.255, 1.635), rotation=(math.pi / 2, 0, 0))
band_txt = bpy.context.object
band_txt.data.body = "RICE 50KG"
band_txt.data.align_x = "CENTER"
band_txt.data.size = 0.075
band_txt.data.materials.append(toon("band-ink", "#ffffff"))

# tomatoes in a basket
cyl("basket", 0.3, 0.18, (-0.95, 0.0, 1.17), "#c98b4a", outline=0.012)
for i, (dx, dy, dz) in enumerate([(-0.13, -0.08, 0), (0.0, -0.1, 0), (0.13, -0.07, 0), (-0.07, 0.05, 0.02), (0.07, 0.06, 0.02), (0.0, -0.02, 0.12)]):
    ball(f"tomato{i}", 0.085, (-0.95 + dx, dy, 1.32 + dz), "#d9302c", outline=0.008)

# the street behind: other stalls under umbrellas, buildings
colors = ["#e03131", "#ffd166", "#2b9348", "#e8590c", "#2557d6"]
for i in range(6):
    x = -3.6 + i * 1.45
    y = 3.4 + (i % 2) * 0.6
    box(f"stall{i}", (1.1, 0.6, 0.8), (x, y, 0.4), "#9a6a42", outline=0.015)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.75, location=(x, y, 1.9), segments=24, ring_count=8)
    u = bpy.context.object; u.scale = (1, 1, 0.42)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.bisect(plane_co=(x, y, 1.9), plane_no=(0, 0, 1), clear_inner=True); bpy.ops.object.mode_set(mode="OBJECT")
    finish(u, toon(f"umb{i}", colors[i % 5]), outline=0.015)
    cyl(f"upole{i}", 0.03, 1.9, (x, y, 0.95), "#2a2230", outline=0)
for i, (x, w, h, c) in enumerate([(-3.8, 2.0, 4.5, "#cbb594"), (-1.4, 2.2, 3.4, "#d8c3a2"), (1.2, 2.0, 5.0, "#bfa580"), (3.6, 2.4, 3.8, "#cbb594")]):
    box(f"bldg{i}", (w, 1.6, h), (x, 7.5, h / 2), c, outline=0.02)
    for wy in range(2):
        for wx in (-0.45, 0.45):
            box(f"win{i}{wy}{wx}", (0.4, 0.02, 0.5), (x + wx, 6.69, h - 0.9 - wy * 1.1), "#7fa6c9", outline=0.008)

# ================= Tolu: a flat cut-out that always faces the camera =================
img = bpy.data.images.load(os.path.join(HERE, "tolu.png"))
aspect = img.size[0] / img.size[1]
TH = 2.2                                   # cut-out height in metres
bpy.ops.mesh.primitive_plane_add(size=1, location=(-0.2, 0.55, 0.0))
tolu = bpy.context.object
tolu.name = "tolu"
tolu.scale = (TH * aspect, TH, 1)
tolu.rotation_euler = (math.pi / 2, 0, 0)
bpy.ops.object.transform_apply(scale=True, rotation=True)
# put the origin at the bottom edge so it stands on the ground behind the counter
for v in tolu.data.vertices:
    v.co.z += TH / 2
tolu.location.z = 0.32
tm = bpy.data.materials.new("tolu")
tm.use_nodes = True
nt = tm.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial")
tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img; tex.interpolation = "Linear"
emit = nt.nodes.new("ShaderNodeEmission")
transp = nt.nodes.new("ShaderNodeBsdfTransparent")
mix = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(tex.outputs["Color"], emit.inputs["Color"])
nt.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
nt.links.new(transp.outputs[0], mix.inputs[1])
nt.links.new(emit.outputs[0], mix.inputs[2])
nt.links.new(mix.outputs[0], out.inputs["Surface"])
tm.surface_render_method = "BLENDED" if hasattr(tm, "surface_render_method") else None
tolu.data.materials.append(tm)

# ================= camera: a slow push in =================
bpy.ops.object.empty_add(location=(0.1, 0.3, 1.25))
aim = bpy.context.object; aim.name = "aim"
bpy.ops.object.camera_add(location=(0.55, -5.4, 1.55))
cam = bpy.context.object; S.camera = cam
cam.data.lens = 36
tc = cam.constraints.new("TRACK_TO"); tc.target = aim; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
lt = tolu.constraints.new("LOCKED_TRACK"); lt.target = cam; lt.track_axis = "TRACK_Y"; lt.lock_axis = "LOCK_Z"
# Tolu's plane faces -Y; flip the track so its front faces the camera
lt.track_axis = "TRACK_NEGATIVE_Y"

cam.location = (0.55, -5.4, 1.55); cam.keyframe_insert("location", frame=1)
cam.location = (0.2, -4.1, 1.5); cam.keyframe_insert("location", frame=FRAMES)
# a gentle idle bob so something moves in every frame
for f in range(1, FRAMES + 1, 12):
    tolu.location.z = 0.32 + (0.025 if (f // 12) % 2 else 0.0)
    tolu.keyframe_insert("location", index=2, frame=f)
for fc in (cam.animation_data.action.fcurves if cam.animation_data and hasattr(cam.animation_data.action, "fcurves") else []):
    for k in fc.keyframe_points:
        k.interpolation = "SINE"

# ================= light: warm sun + sky =================
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(48), 0, math.radians(-35)))
sun = bpy.context.object; sun.data.energy = 3.6; sun.data.color = (1.0, 0.92, 0.8); sun.data.angle = math.radians(4)
world = bpy.data.worlds.new("sky"); S.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = hexc("#9fd0f5"); bg.inputs["Strength"].default_value = 1.0

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "tolu-25d.blend"))

if MODE == "still":
    S.frame_set(FRAMES // 2)
    S.render.filepath = os.path.join(HERE, "still.png")
    bpy.ops.render.render(write_still=True)
    print("still ->", S.render.filepath)
else:
    os.makedirs(os.path.join(HERE, "frames"), exist_ok=True)
    S.render.filepath = os.path.join(HERE, "frames", "f_")
    S.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
    print("frames done")
