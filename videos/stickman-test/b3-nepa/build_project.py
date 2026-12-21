"""Author project.json for the B3 'NEPA took light' test (9:16, design plane 1280 x 2275.56).

Run from this folder: python3 build_project.py
All artwork is original: featureless white figures with round joints, grey props, a dark field.
"""
import json

caps = json.load(open("captions.json"))
caps = caps if isinstance(caps, list) else caps["captions"]
WHITE, LIGHT, MID, DARK, SCREEN = "#e7e9eb", "#b9bdc3", "#858990", "#55585e", "#1c1d21"


def figure(fid, x, y, s=1.0, keys=None, motion=None, sit=False):
    """A featureless round-headed figure (head, body, arms, legs) as one group."""
    k = lambda v: v * s
    kids = [
        {"type": "ellipse", "x": k(-46), "y": k(-210), "w": k(92), "h": k(92), "fill": WHITE},                 # head
        {"type": "rect", "x": k(-40), "y": k(-110), "w": k(80), "h": k(150), "radius": k(34), "fill": WHITE},   # body
        {"type": "path", "commands": [["M", k(-30), k(-80)], ["Q", k(-70), k(-20), k(-56), k(30)]], "stroke": WHITE, "lineWidth": k(26), "fill": "none"},
        {"type": "path", "commands": [["M", k(30), k(-80)], ["Q", k(70), k(-20), k(56), k(30)]], "stroke": WHITE, "lineWidth": k(26), "fill": "none"},
    ]
    if sit:
        kids += [{"type": "path", "commands": [["M", k(-22), k(30)], ["L", k(40), k(40)], ["L", k(48), k(120)]], "stroke": WHITE, "lineWidth": k(28), "fill": "none"},
                 {"type": "path", "commands": [["M", k(18), k(30)], ["L", k(70), k(40)], ["L", k(78), k(120)]], "stroke": WHITE, "lineWidth": k(28), "fill": "none"}]
    else:
        kids += [{"type": "path", "commands": [["M", k(-18), k(30)], ["L", k(-24), k(150)]], "stroke": WHITE, "lineWidth": k(28), "fill": "none"},
                 {"type": "path", "commands": [["M", k(18), k(30)], ["L", k(24), k(150)]], "stroke": WHITE, "lineWidth": k(28), "fill": "none"}]
    g = {"type": "group", "id": fid, "x": x, "y": y, "pivotX": 0, "pivotY": k(40), "children": kids}
    if keys:
        g["keys"] = keys
    if motion:
        g["motion"] = motion
    return g


def room(prefix):
    """Back wall line, sofa, TV on its stand."""
    return [
        {"type": "rect", "id": f"{prefix}-floor", "x": 0, "y": 1360, "w": 1280, "h": 6, "fill": DARK},
        {"type": "rect", "id": f"{prefix}-sofa", "x": 120, "y": 1150, "w": 460, "h": 200, "radius": 40, "fill": DARK},
        {"type": "rect", "id": f"{prefix}-tvstand", "x": 760, "y": 1170, "w": 340, "h": 190, "radius": 14, "fill": DARK},
        {"type": "rect", "id": f"{prefix}-tv", "x": 700, "y": 760, "w": 460, "h": 330, "radius": 22, "fill": MID},
        {"type": "rect", "id": f"{prefix}-screen", "x": 726, "y": 784, "w": 408, "h": 282, "radius": 10, "fill": SCREEN},
        {"type": "rect", "id": f"{prefix}-tvneck", "x": 905, "y": 1090, "w": 50, "h": 80, "fill": MID},
    ]


def portrait(intent, bg, regions):
    return {"intent": intent, "background_ids": bg, "regions": regions}


shots = []

# ---- shot 0: saving — coins drop into a jar that fills (cues 0-1)
s0 = {"start": 0.0, "end": 3.5, "layers": [
    {"type": "rect", "id": "s0-floor", "x": 0, "y": 1360, "w": 1280, "h": 6, "fill": DARK},
    {"type": "rect", "id": "s0-table", "x": 330, "y": 1180, "w": 620, "h": 40, "radius": 12, "fill": DARK},
    {"type": "rect", "id": "s0-jar", "x": 520, "y": 860, "w": 240, "h": 320, "radius": 36, "fill": "none", "stroke": LIGHT, "lineWidth": 10},
    {"type": "group", "id": "s0-jarfill", "x": 532, "y": 1168, "pivotX": 0, "pivotY": 0,
     "motion": {"role": "information", "reason": "The jar fills as he saves for months"},
     "keys": [{"t": 0.4, "scaleY": 0.03}, {"t": 3.1, "scaleY": 1}],
     "children": [{"type": "rect", "x": 0, "y": -248, "w": 216, "h": 248, "radius": 18, "fill": MID}]},
    {"type": "ellipse", "id": "s0-coin1", "x": 612, "y": 520, "w": 56, "h": 56, "fill": WHITE,
     "motion": {"role": "prop", "reason": "A coin drops into the jar"},
     "keys": [{"t": 0.3, "y": 520, "alpha": 1}, {"t": 1.0, "y": 1020, "alpha": 1}, {"t": 1.08, "y": 1040, "alpha": 0}]},
    {"type": "ellipse", "id": "s0-coin2", "x": 612, "y": 520, "w": 56, "h": 56, "fill": WHITE,
     "motion": {"role": "prop", "reason": "Another coin drops in later"},
     "keys": [{"t": 1.5, "y": 520, "alpha": 0}, {"t": 1.55, "y": 540, "alpha": 1}, {"t": 2.2, "y": 960, "alpha": 1}, {"t": 2.28, "y": 980, "alpha": 0}]},
    figure("s0-tolu", 300, 1110, 1.0),
    {"type": "text", "id": "s0-label", "text": "MATCH FUND", "x": 510, "y": 790, "size": 44, "bold": True, "color": LIGHT},
], "b3_semantics": {"events": [
    {"id": "save-up", "cue_index": 0, "kind": "state_change", "layer_ids": ["s0-coin1", "s0-coin2", "s0-jarfill"], "start": 0.3, "end": 3.1,
     "before": "An empty jar labelled MATCH FUND", "after": "The jar is nearly full of savings",
     "purpose": "Show months of saving for the match"}],
    "graphics": []},
    "portrait": portrait("The filling jar is the focus above the caption band; Tolu stands beside it.", ["s0-floor", "s0-table"],
                         [{"id": "s0-jar-region", "role": "prop", "layer_ids": ["s0-jar", "s0-jarfill", "s0-coin1", "s0-coin2"],
                           "region": {"x": 480, "y": 480, "w": 330, "h": 720}, "intent": "Frame the coins' fall and the jar's rising level"}])}
shots.append(s0)

# ---- shot 1: snacks, fan, phone (cues 2-4)
fan_blades = {"type": "group", "id": "s1-fanblades", "x": 520, "y": 600, "pivotX": 0, "pivotY": 0,
              "motion": {"role": "prop", "reason": "The fan switches on and spins"},
              "keys": [{"t": 1.2, "angle": 0}, {"t": 3.3, "angle": 18.0}],
              "children": [{"type": "ellipse", "x": -20, "y": -120, "w": 40, "h": 120, "fill": LIGHT},
                           {"type": "ellipse", "x": -20, "y": 0, "w": 40, "h": 120, "fill": LIGHT},
                           {"type": "ellipse", "x": -120, "y": -20, "w": 120, "h": 40, "fill": LIGHT},
                           {"type": "ellipse", "x": 0, "y": -20, "w": 120, "h": 40, "fill": LIGHT}]}
s1 = {"start": 3.5, "end": 6.85, "layers": room("s1") + [
    {"type": "rect", "id": "s1-fanpole", "x": 510, "y": 600, "w": 20, "h": 550, "fill": MID},
    {"type": "ellipse", "id": "s1-fanhub", "x": 495, "y": 575, "w": 50, "h": 50, "fill": WHITE},
    fan_blades,
    figure("s1-tolu", 340, 1090, 1.0, sit=True),
    {"type": "group", "id": "s1-bowl", "x": 560, "y": 1300, "pivotX": 0, "pivotY": 0,
     "motion": {"role": "prop", "reason": "The snack bowl is set down, ready"},
     "keys": [{"t": 0.1, "scaleX": 0.2, "scaleY": 0.2, "alpha": 0}, {"t": 0.6, "scaleX": 1, "scaleY": 1, "alpha": 1}],
     "children": [{"type": "path", "commands": [["M", -90, 0], ["Q", 0, 90, 90, 0], ["Z"]], "fill": MID, "stroke": "none", "lineWidth": 2},
                  {"type": "ellipse", "x": -60, "y": -36, "w": 40, "h": 40, "fill": WHITE}, {"type": "ellipse", "x": -14, "y": -46, "w": 40, "h": 40, "fill": LIGHT},
                  {"type": "ellipse", "x": 30, "y": -34, "w": 40, "h": 40, "fill": WHITE}]},
    {"type": "rect", "id": "s1-phone", "x": 140, "y": 560, "w": 170, "h": 300, "radius": 24, "fill": MID},
    {"type": "group", "id": "s1-phonebar", "x": 170, "y": 830, "pivotX": 0, "pivotY": 0,
     "motion": {"role": "information", "reason": "The phone battery charges to full"},
     "keys": [{"t": 2.1, "scaleY": 0.13}, {"t": 3.0, "scaleY": 1}],
     "children": [{"type": "rect", "x": 0, "y": -230, "w": 110, "h": 230, "radius": 8, "fill": WHITE}]},
], "b3_semantics": {"events": [
    {"id": "snacks", "cue_index": 2, "kind": "state_change", "layer_ids": ["s1-bowl"], "start": 3.6, "end": 4.1,
     "before": "No snacks on the floor by the sofa", "after": "A full snack bowl sits ready", "purpose": "Snacks are ready"},
    {"id": "fan", "cue_index": 3, "kind": "action", "layer_ids": ["s1-fanblades"], "start": 4.7, "end": 6.8,
     "before": "The fan blades are still", "after": "The fan is spinning", "purpose": "The fan is on"},
    {"id": "phone", "cue_index": 4, "kind": "state_change", "layer_ids": ["s1-phonebar"], "start": 5.6, "end": 6.5,
     "before": "The phone battery is nearly empty", "after": "The battery bar is full", "purpose": "The phone is charged"}],
    "graphics": []},
    "portrait": portrait("Three preparations read in order: snacks by the sofa, the standing fan behind the sofa, the phone up on the left.", ["s1-floor", "s1-sofa", "s1-tvstand"],
                         [{"id": "s1-bowl-region", "role": "prop", "layer_ids": ["s1-bowl"], "region": {"x": 440, "y": 1200, "w": 260, "h": 180}, "intent": "The bowl lands"},
                          {"id": "s1-fan-region", "role": "prop", "layer_ids": ["s1-fanblades"], "region": {"x": 380, "y": 460, "w": 280, "h": 280}, "intent": "The fan blades start spinning"},
                          {"id": "s1-phone-region", "role": "prop", "layer_ids": ["s1-phone", "s1-phonebar"], "region": {"x": 120, "y": 540, "w": 220, "h": 340}, "intent": "The phone battery fills up"}])}
shots.append(s1)

# ---- shot 2: kick-off countdown on the TV (cues 5-8)
s2 = {"start": 6.85, "end": 11.5, "layers": room("s2") + [
    {"type": "rect", "id": "s2-glow", "x": 726, "y": 784, "w": 408, "h": 282, "radius": 10, "fill": "#f2f4f6", "pivotX": 204, "pivotY": 141,
     "motion": {"role": "information", "reason": "The TV comes on for the match"},
     "keys": [{"t": 0.1, "alpha": 0.9, "scaleY": 0.04}, {"t": 0.5, "alpha": 0.9, "scaleY": 1}]},
    {"type": "group", "id": "s2-pitch", "x": 930, "y": 925, "children": [
        {"type": "rect", "x": -170, "y": -110, "w": 340, "h": 220, "radius": 6, "fill": "none", "stroke": MID, "lineWidth": 5},
        {"type": "rect", "x": -2, "y": -110, "w": 4, "h": 220, "fill": MID},
        {"type": "ellipse", "x": -40, "y": -40, "w": 80, "h": 80, "fill": "none", "stroke": MID, "lineWidth": 5}],
     "keys": [{"t": 0.1, "alpha": 0}, {"t": 0.5, "alpha": 1}]},
    {"type": "text", "id": "s2-n10", "text": "10", "x": 865, "y": 868, "size": 110, "bold": True, "color": "#1c1d21", "from": 2.0, "to": 2.88,
     "motion": {"role": "information", "reason": "The countdown shows ten"}, "pivotX": 33, "pivotY": 55,
     "keys": [{"t": 2.0, "scaleX": 1.5, "scaleY": 1.5}, {"t": 2.12, "scaleX": 1, "scaleY": 1}]},
    {"type": "text", "id": "s2-n9", "text": "9", "x": 897, "y": 868, "size": 110, "bold": True, "color": "#1c1d21", "from": 2.88, "to": 3.68,
     "motion": {"role": "information", "reason": "The countdown shows nine"}, "pivotX": 33, "pivotY": 55,
     "keys": [{"t": 2.88, "scaleX": 1.5, "scaleY": 1.5}, {"t": 3.0, "scaleX": 1, "scaleY": 1}]},
    {"type": "text", "id": "s2-n8", "text": "8", "x": 897, "y": 868, "size": 110, "bold": True, "color": "#1c1d21", "from": 3.68,
     "motion": {"role": "information", "reason": "The countdown shows eight"}, "pivotX": 33, "pivotY": 55,
     "keys": [{"t": 3.68, "scaleX": 1.5, "scaleY": 1.5}, {"t": 3.8, "scaleX": 1, "scaleY": 1}]},
    figure("s2-tolu", 340, 1090, 1.0, sit=True,
           keys=[{"t": 2.0, "angle": 0}, {"t": 4.3, "angle": 0.22}],
           motion={"role": "actor", "reason": "He leans toward the TV as the count drops"}),
], "b3_semantics": {"events": [
    {"id": "tv-on", "cue_index": 5, "kind": "signal_state", "layer_ids": ["s2-glow", "s2-pitch"], "start": 6.95, "end": 7.35,
     "before": "The TV screen is dark", "after": "The TV glows with the football pitch", "purpose": "The match is about to start"},
    {"id": "count-10", "cue_index": 6, "kind": "signal_state", "layer_ids": ["s2-n10", "s2-tolu"], "start": 8.85, "end": 9.68,
     "before": "No number on the screen, Tolu sitting back", "after": "10 on the screen, Tolu starting to lean", "purpose": "Ten seconds to kick-off"},
    {"id": "count-9", "cue_index": 7, "kind": "signal_state", "layer_ids": ["s2-n9", "s2-tolu"], "start": 9.7, "end": 10.55,
     "before": "10 on the screen", "after": "9 on the screen, Tolu leaning further", "purpose": "Nine seconds to kick-off"},
    {"id": "count-8", "cue_index": 8, "kind": "signal_state", "layer_ids": ["s2-n8", "s2-tolu"], "start": 10.58, "end": 11.15,
     "before": "9 on the screen, Tolu upright", "after": "8 on the screen, Tolu leaning in", "purpose": "The tension builds to kick-off"}],
    "graphics": []},
    "portrait": portrait("The lit TV and its countdown are the focus; Tolu leans toward it from the sofa.", ["s2-floor", "s2-sofa", "s2-tvstand"],
                         [{"id": "s2-tv-region", "role": "information", "layer_ids": ["s2-glow", "s2-pitch", "s2-n10", "s2-n9", "s2-n8"], "region": {"x": 690, "y": 750, "w": 480, "h": 350}, "intent": "The countdown on the screen"},
                          {"id": "s2-tolu-region", "role": "actor", "layer_ids": ["s2-tolu"], "region": {"x": 200, "y": 860, "w": 320, "h": 380}, "intent": "Tolu leans forward toward the countdown"}])}
shots.append(s2)

# ---- shot 3: NEPA takes the light (cue 9)
s3 = {"start": 11.5, "end": 13.6, "layers": room("s3") + [
    {"type": "rect", "id": "s3-glow", "x": 726, "y": 784, "w": 408, "h": 282, "radius": 10, "fill": "#f2f4f6", "pivotX": 204, "pivotY": 141,
     "motion": {"role": "information", "reason": "The TV dies when the power goes"},
     "keys": [{"t": 0, "alpha": 0.9, "scaleY": 1}, {"t": 0.88, "alpha": 0.9, "scaleY": 1}, {"t": 0.94, "alpha": 0.9, "scaleY": 0.03}, {"t": 1.0, "alpha": 0, "scaleY": 0.03}]},
    figure("s3-tolu", 340, 1090, 1.0, sit=True,
           keys=[{"t": 0, "angle": 0.22, "y": 1090}, {"t": 0.9, "angle": 0.22, "y": 1090}, {"t": 1.05, "angle": -0.12, "y": 1050}, {"t": 1.4, "angle": -0.05, "y": 1070}],
           motion={"role": "actor", "reason": "He jolts back as the light goes"}),
    {"type": "rect", "id": "s3-dark", "x": 0, "y": 0, "w": 1280, "h": 2276, "fill": "#050506",
     "keys": [{"t": 0, "alpha": 0}, {"t": 0.88, "alpha": 0}, {"t": 0.95, "alpha": 0.82}]},
], "b3_semantics": {"events": [
    {"id": "blackout", "cue_index": 9, "kind": "state_change", "layer_ids": ["s3-glow", "s3-dark", "s3-tolu"], "start": 12.38, "end": 12.9,
     "before": "The TV is lit and the room is visible", "after": "The TV is dead and the room is dark; Tolu has jolted back",
     "purpose": "The power cut ruins the moment"}],
    "graphics": []},
    "portrait": portrait("The lit TV going dead is the turning point; Tolu's jolt reads against it.", ["s3-floor", "s3-sofa", "s3-tvstand", "s3-dark"],
                         [{"id": "s3-tv-region", "role": "information", "layer_ids": ["s3-glow"], "region": {"x": 690, "y": 750, "w": 480, "h": 350}, "intent": "The screen dies"},
                          {"id": "s3-tolu-region", "role": "actor", "layer_ids": ["s3-tolu"], "region": {"x": 200, "y": 820, "w": 320, "h": 420}, "intent": "Tolu jolts up as the screen dies"}])}
shots.append(s3)

# ---- shot 4: the whole street screams (cues 10-11)
houses, windows, people = [], [], []
for i, (x, h) in enumerate([(84, 420), (354, 520), (624, 460), (894, 500)]):
    houses.append({"type": "rect", "id": f"s4-house{i}", "x": x, "y": 1360 - h, "w": 230, "h": h, "radius": 8, "fill": DARK})
    t_off = 0.3 + i * 0.25
    windows.append({"type": "rect", "id": f"s4-win{i}", "x": x + 60, "y": 1360 - h + 80, "w": 110, "h": 90, "radius": 6, "fill": "#f2f4f6",
                    "pivotX": 55, "pivotY": 45,
                    "motion": {"role": "information", "reason": "This house's light goes out"},
                    "keys": [{"t": 0, "alpha": 1, "scaleX": 1, "scaleY": 1}, {"t": t_off, "alpha": 1, "scaleX": 1, "scaleY": 1},
                             {"t": t_off + 0.08, "alpha": 0, "scaleX": 0.6, "scaleY": 0.6}]})
    people.append(figure(f"s4-p{i}", x + 115, 1270, 0.42,
                         keys=[{"t": 1.6 + i * 0.12, "y": 1270, "alpha": 0}, {"t": 1.7 + i * 0.12, "y": 1270, "alpha": 1},
                               {"t": 1.95 + i * 0.12, "y": 1200, "alpha": 1}, {"t": 2.2 + i * 0.12, "y": 1270, "alpha": 1},
                               {"t": 2.45 + i * 0.12, "y": 1205, "alpha": 1}, {"t": 2.7 + i * 0.12, "y": 1270, "alpha": 1}],
                         motion={"role": "actor", "reason": "Neighbours burst out and jump in frustration"}))
s4 = {"start": 13.6, "end": 17.61, "layers": [
    {"type": "rect", "id": "s4-road", "x": 0, "y": 1360, "w": 1280, "h": 8, "fill": DARK}] + houses + windows + people + [
    {"type": "text", "id": "s4-scream", "text": "AAAAAAH!", "x": 300, "y": 700, "size": 120, "bold": True, "color": WHITE,
     "motion": {"role": "information", "reason": "The street's shout appears"},
     "keys": [{"t": 1.7, "alpha": 0, "scaleX": 0.6, "scaleY": 0.6}, {"t": 2.0, "alpha": 1, "scaleX": 1, "scaleY": 1}]},
], "b3_semantics": {"events": [
    {"id": "street-dark", "cue_index": 10, "kind": "state_change", "layer_ids": [f"s4-win{i}" for i in range(4)], "start": 13.9, "end": 14.71,
     "before": "Every house on the street has a lit window", "after": "Every window is dark", "purpose": "The power cut hits the whole street"},
    {"id": "street-scream", "cue_index": 10, "kind": "action", "layer_ids": [f"s4-p{i}" for i in range(4)] + ["s4-scream"], "start": 15.2, "end": 16.66,
     "before": "Empty dark doorways", "after": "Neighbours outside every house, jumping and shouting", "purpose": "Everyone screams at the same moment"}],
    "graphics": []},
    "portrait": portrait("A row of four houses fills the frame; their lights go out left to right, then neighbours appear in front.", ["s4-road"] + [f"s4-house{i}" for i in range(4)],
                         [{"id": "s4-windows", "role": "information", "layer_ids": [f"s4-win{i}" for i in range(4)], "region": {"x": 100, "y": 900, "w": 1020, "h": 260}, "intent": "Lights out in order"},
                          {"id": "s4-people", "role": "actor", "layer_ids": [f"s4-p{i}" for i in range(4)] + ["s4-scream"], "region": {"x": 100, "y": 620, "w": 1020, "h": 720}, "intent": "Neighbours jump and shout"}])}
shots.append(s4)

def name_parts(layers, prefix):
    """Give every nested part a unique id (the portrait checks need one per layer)."""
    for i, L in enumerate(layers):
        if not L.get("id"):
            L["id"] = f"{prefix}-part{i}"
        if L.get("children"):
            name_parts(L["children"], L["id"])


def bbox(L, ox=0.0, oy=0.0):
    """Rough design-plane bounds of a layer, over all its keyed positions."""
    xs = [L.get("x", 0)] + [kk["x"] for kk in L.get("keys", []) if "x" in kk]
    ys = [L.get("y", 0)] + [kk["y"] for kk in L.get("keys", []) if "y" in kk]
    boxes = []
    for x in xs:
        for y in ys:
            bx, by = ox + x, oy + y
            t = L["type"]
            if t == "group":
                boxes += [bbox(c, bx, by) for c in L.get("children", [])]
            elif t in ("rect", "ellipse"):
                boxes.append((bx, by, bx + L["w"], by + L["h"]))
            elif t == "text":
                sz = L.get("size", 40)
                boxes.append((bx - 10, by - 0.2 * sz, bx + 0.8 * sz * len(L["text"]) + 10, by + 1.3 * sz))
            elif t == "path":
                pts = [c[i:i + 2] for c in L["commands"] for i in range(1, len(c) - 1, 2)]
                lw = L.get("lineWidth", 0) / 2
                boxes.append((bx + min(q[0] for q in pts) - lw, by + min(q[1] for q in pts) - lw,
                              bx + max(q[0] for q in pts) + lw, by + max(q[1] for q in pts) + lw))
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


# Portrait safe stage for 1080x1920 with the default margins, above the caption band.
SAFE = (77, 183, 1126, 1679)


def cover_remaining(sh):
    """Add a native region for every top-level layer not already in one."""
    reg = sh["portrait"]["regions"]
    used = {i for r in reg for i in r["layer_ids"]} | set(sh["portrait"]["background_ids"])
    for L in sh["layers"]:
        if L["id"] in used or L.get("type") == "group" and not L.get("motion") and False:
            continue
        x0, y0, x1, y1 = bbox(L)
        x0, y0, x1, y1 = x0 - 24, y0 - 24, x1 + 24, y1 + 24   # ink, line caps and the CRT pass bleed past the shape
        x0, y0 = max(x0, SAFE[0]), max(y0, SAFE[1])
        x1, y1 = min(x1, SAFE[2]), min(y1, SAFE[3])
        if x1 - x0 < 8 or y1 - y0 < 8:
            x0, y0, x1, y1 = SAFE  # full-frame overlays (blackout) get the whole stage
        role = "actor" if "tolu" in L["id"] or "nb" in L["id"] else ("information" if L["type"] == "text" else "prop")
        reg.append({"id": f"{L['id']}-keep", "role": role, "layer_ids": [L["id"]],
                    "region": {"x": round(x0, 1), "y": round(y0, 1), "w": round(x1 - x0, 1), "h": round(y1 - y0, 1)},
                    "intent": f"Keep {L['id']} fully visible inside the portrait stage"})


def shift(sh, dx, from_x=600):
    """Slide the right-hand props (TV, fan) left so they sit inside the safe stage."""
    for L in sh["layers"]:
        if L.get("x", 0) < from_x:
            continue
        L["x"] += dx
        for kk in L.get("keys", []):
            if "x" in kk:
                kk["x"] += dx
    for r in sh["portrait"]["regions"]:
        if r["region"]["x"] >= from_x:
            r["region"]["x"] += dx


for sh in shots[1:4]:
    shift(sh, -60)


def lower(sh, dy):
    """Drop the whole set toward the caption band so the 9:16 frame is not top-heavy."""
    for L in sh["layers"]:
        if L.get("h", 0) >= 2000:          # full-frame lighting overlay stays put
            continue
        L["y"] = L.get("y", 0) + dy
        for kk in L.get("keys", []):
            if "y" in kk:
                kk["y"] += dy
    for r in sh["portrait"]["regions"]:
        r["region"]["y"] += dy


for sh in shots:
    lower(sh, 220)

def wrap_moving_text(layers):
    """Text may not carry motion itself, so a moving word rides inside a group."""
    out = []
    for L in layers:
        if L["type"] == "text" and L.get("motion"):
            g = {"type": "group", "id": L.pop("id"), "x": L.pop("x"), "y": L.pop("y"), "motion": L.pop("motion"), "keys": L.pop("keys")}
            for key in ("pivotX", "pivotY", "from", "to"):
                if key in L:
                    g[key] = L.pop(key)
            L["x"], L["y"], L["id"] = 0, 0, g["id"] + "-word"
            g["children"] = [L]
            out.append(g)
        else:
            out.append(L)
    return out


# captions.json was re-split into single-line cues; map the original cue numbers onto it.
CUE_MAP = {k: k + 1 for k in range(2, 10)}  # the opening line became three cues, the street line three
for sh in shots:
    for ev in sh["b3_semantics"]["events"]:
        ev["cue_index"] = {"street-dark": 11, "street-scream": 12}.get(ev["id"], CUE_MAP.get(ev["cue_index"], ev["cue_index"]))

for k, sh in enumerate(shots):
    sh["layers"] = wrap_moving_text(sh["layers"])
    sh["id"] = f"shot-{k}"
    name_parts(sh["layers"], f"s{k}")
    cover_remaining(sh)

project = json.load(open("project.json"))
project.update({
    "captions": caps,
    "shots": shots,
    "sfx": [{"kind": "file", "path": "sfx/pop.wav", "time": 3.62, "gain": 0.35},
            {"kind": "file", "path": "sfx/click.wav", "time": 4.72, "gain": 0.4},
            {"kind": "file", "path": "sfx/ping.wav", "time": 6.45, "gain": 0.25},
            {"kind": "file", "path": "sfx/impact-bass-1.wav", "time": 12.36, "gain": 0.5}],
    "ambience": [{"path": "room-bed.wav", "start": 0.0, "end": 12.38, "gain": 0.05, "loop": False, "fadeIn": 0.3},
                 {"path": "street-bed.wav", "start": 13.6, "end": 17.61, "gain": 0.05, "loop": False, "fadeIn": 0.2, "fadeOut": 0.4}],
    "audio_cuts": [{"start": 12.38, "end": 13.6, "reason": "The power cut kills the fan and TV hum: the room falls silent",
                    "return_trigger": "Cut to the street outside, where the night air returns"}],
    "portrait": {"safe_area": {"left": 0.06, "right": 0.12, "top": 0.08, "bottom": 0.18}},
    "voice": {"path": "narration.wav", "lead": 0, "tail": 0},
    "metadata": {"working_note": "Test-only simulation. Narration: Gemini TTS gemini-2.5-flash-preview-tts, voice Fenrir, exact script, no direction. Word times estimated from pauses."},
    "reference_review": {"author_id": "claude-code-session", "capability": {
        "mode": "limited",
        "environment": "Claude Code cloud container: headless, no audio playback, no forced aligner",
        "limitations": [
            {"capability": "listen to the encoded sound", "observed": "this environment has no audio playback; only levels can be measured", "impact": "sound and voice review stays pending"},
            {"capability": "forced word alignment", "observed": "Whisper models cannot download here and Gemini transcription returned 503", "impact": "word times are estimated from pauses inside each phrase"},
            {"capability": "private B3 original for comparison", "observed": "not available", "impact": "compared only against the bundled public samples"}]}},
})
json.dump(project, open("project.json", "w"), indent=1)
print("shots", len(shots), "captions", len(caps))
