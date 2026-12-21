"""The Tinubu meme in 2.5D: flat 2D Tolu poses inside a toon-shaded 3D Lagos market (Blender, EEVEE).

Run from this folder:
  /root/.venvs/blender/bin/python scene_meme.py stills        # check stills at key moments -> stills/
  /root/.venvs/blender/bin/python scene_meme.py frames [a b]  # frames a..b (default all) -> frames/
Every frame is set up from its time alone, so frames can be rendered in any order or in parts.
"""
import bpy, math, os, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
MODE = args[0] if args else "stills"
FPS, W, H = 24, 540, 960

# ---- story timings (shared with the 2D and 3D versions)
T = {"HUM": 1.6, "WALK_A_END": 1.4, "WALK_END": 4.5, "STOP": 5.3, "RICE": 5.5, "RISE": 7.6, "RISE_END": 9.48, "FACE": 10.0,
     "S": 9.8, "GASP": 10.8, "HAA": 11.95, "T1": 12.65, "T1_END": 14.05, "T2": 14.5, "T2_END": 16.35, "EGBA": 16.8,
     "T3": 18.4, "T3_END": 20.8, "TEAR": 21.35, "CARD": 23.05, "END": 25.75}
RISE_T = [0.0, 0.42, 0.78, 1.08, 1.33, 1.54, 1.72, 1.88]
RISE_V = [28000, 31500, 36000, 42500, 51000, 63500, 78000, 98500]
MOUTH = json.load(open(os.path.join(HERE, "mouth.json")))      # take C loudness at 30 fps
STEPS = [round(0.25 + i * 0.46, 2) for i in range(10)] + [4.62, 5.06]
LAST = int((T["CARD"] + 0.35) * FPS)                            # after this the end card covers the frame

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = "BLENDER_EEVEE"
S.render.resolution_x, S.render.resolution_y = W, H
S.render.fps = FPS
S.view_settings.view_transform = "Standard"
if hasattr(S, "eevee"):
    S.eevee.taa_render_samples = 4


def hexc(h, k=1.0):
    h = h.lstrip("#")
    srgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [((c + 0.055) / 1.055) ** 2.4 if c > 0.04045 else c / 12.92 for c in srgb]
    return (lin[0] * k, lin[1] * k, lin[2] * k, 1)


def toon(name, color):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfDiffuse")
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.0, hexc(color, 0.55)
    e[1].position, e[1].color = 0.25, hexc(color, 0.8)
    e.new(0.55).color = hexc(color, 1.0)
    emit = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(bsdf.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], emit.inputs["Color"]); nt.links.new(emit.outputs[0], out.inputs["Surface"])
    return m


INK = bpy.data.materials.new("ink"); INK.use_nodes = True; INK.node_tree.nodes.clear()
_o = INK.node_tree.nodes.new("ShaderNodeOutputMaterial"); _e = INK.node_tree.nodes.new("ShaderNodeEmission")
_e.inputs["Color"].default_value = hexc("#2a2230"); INK.node_tree.links.new(_e.outputs[0], _o.inputs["Surface"])
INK.use_backface_culling = True


def finish(obj, mat, outline=0.025):
    obj.data.materials.append(mat)
    if outline:
        obj.data.materials.append(INK)
        sol = obj.modifiers.new("ink", "SOLIDIFY"); sol.thickness = -outline; sol.use_flip_normals = True; sol.material_offset = 1
    return obj


def box(name, size, loc, color, outline=0.025):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(scale=True)
    return finish(o, toon(name, color), outline)


def cyl(name, r, h, loc, color, outline=0.02, verts=24, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=verts, rotation=rot)
    o = bpy.context.object; o.name = name
    return finish(o, toon(name, color), outline)


def ball(name, r, loc, color, scale=(1, 1, 1), outline=0.015):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12)
    o = bpy.context.object; o.name = name; o.scale = scale; bpy.ops.object.shade_smooth()
    return finish(o, toon(name, color), outline)


def umbrella(name, loc, color, r=0.75):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=8)
    u = bpy.context.object; u.scale = (1, 1, 0.42)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.bisect(plane_co=loc, plane_no=(0, 0, 1), clear_inner=True); bpy.ops.object.mode_set(mode="OBJECT")
    finish(u, toon(name, color), outline=0.015)
    cyl(name + "-pole", 0.03, loc[2], (loc[0], loc[1], loc[2] / 2), "#2a2230", outline=0)


COLORS = ["#e03131", "#ffd166", "#2b9348", "#e8590c", "#2557d6"]

# ================= ground =================
bpy.ops.mesh.primitive_plane_add(size=120, location=(10, 5, 0)); finish(bpy.context.object, toon("ground", "#c8a77d"), outline=0)

# ================= set 1: the rice stall (around x = 0) =================
box("counter", (2.8, 0.8, 1.0), (0, 0, 0.5), "#8a5a36")
box("counter-top", (3.0, 0.95, 0.08), (0, 0, 1.04), "#a56d43")
for x in (-1.35, 1.35):
    for y in (-0.38, 0.9):
        cyl(f"pole{x}{y}", 0.05, 3.3, (x, y, 1.65), "#7a4a2a", outline=0.012)
for i in range(12):
    x = -1.5 + 0.25 + i * 0.25
    col = "#2557d6" if i % 2 == 0 else "#f5f7fb"
    box(f"roof{i}", (0.25, 1.7, 0.05), (x, 0.26, 3.32), col, outline=0.012)
    cyl(f"scallop{i}", 0.125, 0.04, (x, -0.59, 3.3), col, outline=0.01, rot=(math.pi / 2, 0, 0))
ball("sack", 0.36, (0.78, 0.05, 1.5), "#efe9db", scale=(1, 0.8, 1.25))
cyl("sack-top", 0.16, 0.16, (0.78, 0.05, 1.98), "#e2dccb", outline=0.012)
box("band", (0.62, 0.02, 0.13), (0.78, -0.24, 1.66), "#e03131", outline=0.008)
tag = box("tag", (0.56, 0.02, 0.26), (0.78, -0.27, 1.36), "#ffffff", outline=0.01)
bpy.ops.object.text_add(location=(0.78, -0.285, 1.31), rotation=(math.pi / 2, 0, 0))
price = bpy.context.object; price.data.body = "N28,000"; price.data.align_x = "CENTER"; price.data.size = 0.15; price.data.extrude = 0.004
INK_PRICE, RED_PRICE = toon("price-ink", "#10131f"), toon("price-red", "#e03131")
price.data.materials.append(INK_PRICE)
bpy.ops.object.text_add(location=(0.78, -0.255, 1.635), rotation=(math.pi / 2, 0, 0))
bt = bpy.context.object; bt.data.body = "RICE 50KG"; bt.data.align_x = "CENTER"; bt.data.size = 0.075; bt.data.materials.append(toon("band-ink", "#ffffff"))
cyl("basket", 0.3, 0.18, (-0.95, 0.0, 1.17), "#c98b4a", outline=0.012)
for i, (dx, dy, dz) in enumerate([(-0.13, -0.08, 0), (0.0, -0.1, 0), (0.13, -0.07, 0), (-0.07, 0.05, 0.02), (0.07, 0.06, 0.02), (0.0, -0.02, 0.12)]):
    ball(f"tomato{i}", 0.085, (-0.95 + dx, dy, 1.32 + dz), "#d9302c", outline=0.008)
for i in range(6):
    x, y = -3.6 + i * 1.45, 3.4 + (i % 2) * 0.6
    box(f"stall{i}", (1.1, 0.6, 0.8), (x, y, 0.4), "#9a6a42", outline=0.015)
    umbrella(f"umb{i}", (x, y, 1.9), COLORS[i % 5])
for i, (x, w, h, c) in enumerate([(-3.8, 2.0, 4.5, "#cbb594"), (-1.4, 2.2, 3.4, "#d8c3a2"), (1.2, 2.0, 5.0, "#bfa580"), (3.6, 2.4, 3.8, "#cbb594")]):
    box(f"bldg{i}", (w, 1.6, h), (x, 7.5, h / 2), c, outline=0.02)
    for wy in range(2):
        for wx in (-0.45, 0.45):
            box(f"win{i}{wy}{wx}", (0.4, 0.02, 0.5), (x + wx, 6.69, h - 0.9 - wy * 1.1), "#7fa6c9", outline=0.008)

# ================= set 2: the market street he walks down (around x = 20) =================
SX = 20.0
bpy.ops.mesh.primitive_plane_add(size=1, location=(SX, 8, 0.005)); road = bpy.context.object
road.scale = (2.6, 24, 1); finish(road, toon("road", "#b99467"), outline=0)
for k in range(14):
    yy = -1 + k * 1.6
    for side in (-1, 1):
        if (k + (side > 0)) % 2 == 0:
            box(f"sstall{k}{side}", (1.2, 1.0, 0.8), (SX + side * 2.4, yy, 0.4), "#9a6a42", outline=0.015)
            umbrella(f"sumb{k}{side}", (SX + side * 2.4, yy, 2.0), COLORS[(k + (side > 0)) % 5], r=0.8)
            for j in range(4):
                ball(f"fruit{k}{side}{j}", 0.09, (SX + side * 2.4 - 0.35 + j * 0.23, yy - 0.3, 0.88), COLORS[(k + j) % 5], outline=0.006)
        else:
            box(f"bld{k}{side}", (1.6, 1.4, 3.2 + (k % 3) * 0.7), (SX + side * 3.6, yy, 1.6 + (k % 3) * 0.35), ["#cbb594", "#d8c3a2", "#bfa580"][k % 3], outline=0.02)
for k in range(30):
    bpy.ops.mesh.primitive_circle_add(radius=0.05 + (k % 3) * 0.02, fill_type="NGON", location=(SX - 1.0 + (k * 0.71) % 2.0, (k * 1.37) % 20, 0.012))
    finish(bpy.context.object, toon(f"pebble{k}", "#a8835a"), outline=0)
# his legs: 3D toon trousers and trainers under the flat upper body, swinging from the hips
HIP = 0.95
legs = {}
for side in (-1, 1):
    bpy.ops.object.empty_add(location=(0, 0, 0)); hip = bpy.context.object; hip.name = f"hip{side}"
    tr = cyl(f"trouser{side}", 0.115, 0.95, (0, 0, -0.47), "#24304f", outline=0.012)
    sh = ball(f"shoe{side}", 0.12, (0, -0.07, -0.9), "#f5f7fb", scale=(0.9, 1.55, 0.55), outline=0.01)
    so = box(f"sole{side}", (0.21, 0.37, 0.035), (0, -0.07, -0.94), "#2557d6", outline=0.006)
    for o in (tr, sh, so):
        o.parent = hip
    legs[side] = hip


def place_legs(x, y, swing):
    for side in (-1, 1):
        legs[side].location = (x + side * 0.14, y, HIP)
        legs[side].rotation_euler = (swing * side, 0, 0)


# ================= Tolu: one flat cut-out whose picture is swapped per frame =================
POSES = {f[:-4]: bpy.data.images.load(os.path.join(HERE, "poses", f)) for f in os.listdir(os.path.join(HERE, "poses")) if f.endswith(".png")}
aspect = 1040 / 1200
TH = 2.2
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0))
tolu = bpy.context.object; tolu.name = "tolu"
tolu.scale = (TH * aspect, TH, 1); tolu.rotation_euler = (math.pi / 2, 0, 0)
bpy.ops.object.transform_apply(scale=True, rotation=True)
for v in tolu.data.vertices:
    v.co.z += TH / 2
tm = bpy.data.materials.new("tolu"); tm.use_nodes = True
nt = tm.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial")
TEX = nt.nodes.new("ShaderNodeTexImage"); TEX.image = POSES["smile"]
emit = nt.nodes.new("ShaderNodeEmission"); transp = nt.nodes.new("ShaderNodeBsdfTransparent"); mix = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(TEX.outputs["Color"], emit.inputs["Color"]); nt.links.new(TEX.outputs["Alpha"], mix.inputs["Fac"])
nt.links.new(transp.outputs[0], mix.inputs[1]); nt.links.new(emit.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs["Surface"])
if hasattr(tm, "surface_render_method"):
    tm.surface_render_method = "BLENDED"
tolu.data.materials.append(tm)
HEAD_Z = TH * (1 - 175 / 1200)          # head centre height on the cut-out (rig head at 175 px of 1200)
TEAR_X = -62 * 2 / 1040 * TH * aspect   # tear sits 62 rig units left of the head centre

# ================= camera and light =================
bpy.ops.object.camera_add(location=(0, -5, 1.6)); cam = bpy.context.object; S.camera = cam; cam.data.lens = 36
lt = tolu.constraints.new("LOCKED_TRACK"); lt.target = cam; lt.track_axis = "TRACK_NEGATIVE_Y"; lt.lock_axis = "LOCK_Z"
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(48), 0, math.radians(-35)))
sun = bpy.context.object; sun.data.energy = 3.6; sun.data.color = (1.0, 0.92, 0.8); sun.data.angle = math.radians(4)
sun.data.use_shadow = False   # the toon steps come from the sun direction; soft shadows cost too much on software GL
world = bpy.data.worlds.new("sky"); S.world = world; world.use_nodes = True
bg = world.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = hexc("#9fd0f5"); bg.inputs["Strength"].default_value = 1.0


# ================= the performance, as a function of time =================
def smooth(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


def look_at(pos, target, roll=0.0):
    cam.location = pos
    d = (target[0] - pos[0], target[1] - pos[1], target[2] - pos[2])
    pitch = math.atan2(d[2], math.hypot(d[0], d[1]))
    cam.rotation_euler = (math.pi / 2 + pitch, roll, math.atan2(-d[0], d[1]))


def shake(t, amp):
    f = math.floor(t * 20)
    h = lambda n: (math.sin(n * 127.1 + f * 311.7) * 43758.5453) % 1 - 0.5
    return h(1) * amp, h(2) * amp, h(3) * amp * 0.25


def env(t):
    i = int((t - T["S"]) * 30)
    return MOUTH[max(0, min(len(MOUTH) - 1, i))] if i >= 0 else 0


def pose_at(t):
    if t < T["FACE"]:
        return "smile"
    if t < T["GASP"]:
        return "stare"
    if t < T["T1"]:
        return "gasp"
    if t < T["T3_END"]:
        m = env(t); lv = "1" if m < 0.35 else ("2" if m < 0.7 else "3")
        if T["EGBA"] <= t < T["T3"]:
            return "head_" + lv
        squeeze = (T["T1"] <= t < T["T1_END"]) or (T["T2"] <= t < T["T2_END"]) or t >= T["T3"]
        return ("sq_palm_" if squeeze else "wide_palm_") + lv
    if T["TEAR"] <= t < T["TEAR"] + 1.4:
        k = (t - T["TEAR"]) / 1.4
        if k < 0.12: return "tear_0"
        if k < 0.25: return "tear_1"
        if k < 0.78: return "tear_2"
        if k < 0.9: return "tear_1"
        return "tear_0"
    return "after"


def walking_phase(t):
    return math.pi * (t - 0.25) / 0.46


CANOPY = [o for o in bpy.data.objects if o.name.startswith(("roof", "scallop"))]


def set_frame(t):
    TEX.image = POSES[pose_at(t)]
    # in his face close-ups the canopy would be overhead, out of shot
    for o in CANOPY:
        o.hide_render = t >= T["FACE"]
    amp = 0.0
    # ---- the feet: trainers stepping along the street toward us
    if t < T["WALK_A_END"]:
        y = lerp(11.5, 9.6, t / T["WALK_A_END"])
        ph = walking_phase(t)
        place_legs(SX, y, math.sin(ph) * 0.38)
        tolu.location = (SX, y, 0.9 + abs(math.cos(ph)) * 0.04)
        look_at((SX + 0.7, y - 2.9, 0.55), (SX, y, 0.72))
        cam.data.lens = 30
        return 0.0
    cam.data.lens = 36
    if t < T["WALK_END"]:
        # ---- walking toward us down the market street, camera tracking back ahead of him
        y = lerp(9.4, 5.2, (t - T["WALK_A_END"]) / (T["WALK_END"] - T["WALK_A_END"]))
        ph = walking_phase(t)
        place_legs(SX, y, math.sin(ph) * 0.38)
        tolu.location = (SX, y, 0.9 + abs(math.cos(ph)) * 0.04)
        look_at((SX + 0.6, y - 4.6, 1.7), (SX + 0.05, y, 1.5))
        return 0.0
    if t < T["RICE"]:
        # ---- he walks into the stall shot and stops at the counter
        k = smooth((t - T["WALK_END"]) / (T["STOP"] - T["WALK_END"]))
        ph = walking_phase(t)
        bob = abs(math.cos(ph)) * 0.04 * (1 - k)
        tx = lerp(-2.6, -0.2, k)
        tolu.location = (tx, 0.55, 0.9 + bob)
        place_legs(tx, 0.55, math.sin(ph) * 0.38 * (1 - k))
        kk = (t - T["WALK_END"]) / (T["RICE"] - T["WALK_END"])
        look_at((lerp(0.55, 0.45, kk), lerp(-6.2, -5.8, kk), 1.9), (0.1, 0.3, 1.7))
        return 0.0
    tolu.location = (-0.2, 0.55, 0.9)
    place_legs(-0.2, 0.55, 0.0)
    if t < T["FACE"]:
        # ---- his point of view: the rice and its tag, the price climbing tick by tick
        k = 0
        if t >= T["RISE"]:
            while k + 1 < len(RISE_T) and t - T["RISE"] >= RISE_T[k + 1]:
                k += 1
        price.data.body = "N" + f"{RISE_V[k]:,}"
        price.data.materials[0] = RED_PRICE if k == len(RISE_T) - 1 else INK_PRICE
        bump = 0.0
        for i, rt in enumerate(RISE_T[1:]):
            d = t - (T["RISE"] + rt)
            if 0 <= d < 0.1:
                bump = math.sin(d / 0.1 * math.pi) * (0.012 + i * 0.003)
        tag.location.z = bump; price.location.z = 1.31 + bump
        kk = smooth((t - T["RICE"]) / (T["FACE"] - T["RICE"]))
        look_at((lerp(1.0, 0.86, kk), lerp(-1.7, -1.2, kk), lerp(1.62, 1.5, kk)), (0.78, -0.27, 1.42))
        return 0.0
    tag.location.z = 0.0
    # ---- his face, closer with every scream; hands-on-head shot wider; the tear up close
    hx, hy, hz = -0.2, 0.55, 0.9 + HEAD_Z
    d, aim_dz, aim_dx = 1.75, -0.05, 0.0
    d = lerp(1.9, 1.6, smooth((t - T["FACE"]) / (T["T1"] - T["FACE"])))
    if t >= T["HAA"] and t < T["HAA"] + 0.25:
        tolu.location.z += 0.05 * math.sin((t - T["HAA"]) / 0.25 * math.pi)
    if t >= T["T1"]:
        d = lerp(2.9, 2.6, smooth((t - T["T1"]) / (T["T2"] - T["T1"]))); aim_dz = -0.25; amp = 0.04
    if t >= T["T2"]:
        d = lerp(1.6, 1.4, smooth((t - T["T2"]) / (T["EGBA"] - T["T2"]))); aim_dz = -0.05; amp = 0.05
    if t >= T["EGBA"]:
        d = lerp(3.3, 3.1, smooth((t - T["EGBA"]) / (T["T3"] - T["EGBA"]))); aim_dz = -0.2; amp = 0.02
    if t >= T["T3"]:
        d = lerp(1.5, 1.05, smooth((t - T["T3"]) / (T["T3_END"] - T["T3"]))); aim_dz = -0.05; amp = 0.07
    in_scream = (T["T1"] <= t < T["T1_END"]) or (T["T2"] <= t < T["T2_END"]) or (T["T3"] <= t < T["T3_END"])
    if not in_scream:
        amp *= 0.3
    if t >= T["T3_END"]:
        amp = 0.0
    if t >= T["T3_END"] + 0.3:
        d = lerp(0.95, 0.85, smooth((t - T["T3_END"] - 0.3) / 2)); aim_dx = TEAR_X; aim_dz = -0.02
    sx, sy, sr = shake(t, amp)
    look_at((hx + aim_dx + 0.05 + sx, hy - d, hz + aim_dz + 0.03 + sy), (hx + aim_dx, hy, hz + aim_dz), roll=sr)
    return amp


def render(t, path):
    S.frame_set(1)
    set_frame(t)
    bpy.context.view_layer.update()
    S.render.filepath = path
    bpy.ops.render.render(write_still=True)


bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "tinubu-25d.blend"))

STILLS = [float(x) for x in args[1:]] if MODE == "stills" and len(args) > 1 else [0.7, 3.0, 5.0, 6.5, 9.6, 10.4, 13.3, 15.6, 17.4, 19.6, 22.0]
if MODE == "stills":
    os.makedirs(os.path.join(HERE, "stills"), exist_ok=True)
    for t in (STILLS if "STILLS" in globals() else [0.7, 3.0, 5.0, 6.5, 9.6, 10.4, 13.3, 15.6, 17.4, 19.6, 22.0]):
        render(t, os.path.join(HERE, "stills", f"s_{t:05.2f}.png"))
        print("still", t, flush=True)
elif MODE == "anim":
    # Blender's own animation render, with each frame set up by a frame-change handler
    a = int(args[1]) if len(args) > 1 else 0
    b = int(args[2]) if len(args) > 2 else LAST
    S.frame_start, S.frame_end = a, b
    def _on_frame(scene, *_):
        set_frame(scene.frame_current / FPS)
    bpy.app.handlers.frame_change_pre.append(_on_frame)
    os.makedirs(os.path.join(HERE, "frames"), exist_ok=True)
    S.render.filepath = os.path.join(HERE, "frames", "f_")
    S.render.use_overwrite = False
    S.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
    print("frames done", a, b)
else:
    a = int(args[1]) if len(args) > 1 else 0
    b = int(args[2]) if len(args) > 2 else LAST
    os.makedirs(os.path.join(HERE, "frames"), exist_ok=True)
    for f in range(a, b + 1):
        p = os.path.join(HERE, "frames", f"f_{f:04d}.png")
        if os.path.exists(p):
            continue
        render(f / FPS, p)
        if f % 24 == 0:
            print("frame", f, flush=True)
    print("frames done", a, b)
