#!/usr/bin/env python3
"""Auto-fit variant of render_review.py (same painter/zbuffer; camera fitted
to model bbox, material colors from glTF). Usage: render_fit.py model out az elev
Azimuth = camera offset atan2(z,x) in glTF coords (z=-north): E=0 NE=-45 SE=45 W=180 SW=135 NW=-135."""
import base64, io, json, math, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image
path, out = Path(sys.argv[1]), Path(sys.argv[2])
az = math.radians(float(sys.argv[3])); el = math.radians(float(sys.argv[4]) if len(sys.argv) > 4 else 14)
data = json.loads(path.read_text())
buf = base64.b64decode(data["buffers"][0]["uri"].split(",", 1)[1])
COLORS = {"wall": (0.72, 0.62, 0.5), "roof": (0.32, 0.31, 0.3), "trim": (0.9, 0.85, 0.74), "accent": (0.2, 0.24, 0.3)}
for m in data["materials"]:
    c = m.get("pbrMetallicRoughness", {}).get("baseColorFactor")
    if c: COLORS[m["name"]] = tuple(c[:3])
try:
    imgv = data["bufferViews"][data["images"][0]["bufferView"]]
    raw = buf[imgv.get("byteOffset", 0):imgv.get("byteOffset", 0) + imgv["byteLength"]]
    COLORS["wall"] = tuple(v / 255 for v in Image.open(io.BytesIO(raw)).convert("RGB").resize((1, 1)).getpixel((0, 0)))
except Exception: pass
tris = []; allpts = []
for prim in data["meshes"][0]["primitives"]:
    pa = data["accessors"][prim["attributes"]["POSITION"]]; pv = data["bufferViews"][pa["bufferView"]]
    pos = struct.unpack_from(f"<{pa['count']*3}f", buf, pv.get("byteOffset", 0))
    na = data["accessors"][prim["attributes"]["NORMAL"]]; nv = data["bufferViews"][na["bufferView"]]
    nor = struct.unpack_from(f"<{na['count']*3}f", buf, nv.get("byteOffset", 0))
    ia = data["accessors"][prim["indices"]]; iv = data["bufferViews"][ia["bufferView"]]
    idx = struct.unpack_from(f"<{ia['count']}I", buf, iv.get("byteOffset", 0))
    base = COLORS.get(data["materials"][prim["material"]].get("name", "wall"), (0.7,) * 3)
    for i in range(0, len(idx), 3):
        pts = [pos[idx[i+j]*3:idx[i+j]*3+3] for j in range(3)]
        tris.append((pts, base, nor[idx[i]*3:idx[i]*3+3])); allpts += pts
mins = [min(p[i] for p in allpts) for i in range(3)]; maxs = [max(p[i] for p in allpts) for i in range(3)]
target = [(mins[i] + maxs[i]) / 2 for i in range(3)]; target[1] = maxs[1] * 0.42
dist = max(maxs[i] - mins[i] for i in range(3)) * 1.55 + 8
cam = [target[0] + dist * math.cos(el) * math.cos(az), target[1] + dist * math.sin(el),
       target[2] + dist * math.cos(el) * math.sin(az)]
fwd = [target[i] - cam[i] for i in range(3)]; fl = math.sqrt(sum(v*v for v in fwd)); fwd = [v/fl for v in fwd]
right = [-fwd[2], 0, fwd[0]]; rl = math.hypot(right[0], right[2]) or 1; right = [right[0]/rl, 0, right[2]/rl]
up = [right[1]*fwd[2]-right[2]*fwd[1], right[2]*fwd[0]-right[0]*fwd[2], right[0]*fwd[1]-right[1]*fwd[0]]
light = [-0.5, 0.8, -0.6]; ll = math.sqrt(sum(v*v for v in light)); light = [v/ll for v in light]
W, H = 1200, 800
img_arr = np.tile(np.array([232, 236, 238], dtype=np.uint8), (H, W, 1)); img_arr[H-110:] = [196, 200, 188]
zbuf = np.full((H, W), 1e18)
for pts, base, n in tris:
    sp = []; zs = []
    for p in pts:
        v = [p[i] - cam[i] for i in range(3)]
        z = sum(v[i]*fwd[i] for i in range(3)); zs.append(z)
        x = sum(v[i]*right[i] for i in range(3)); y = sum(v[i]*up[i] for i in range(3))
        f = 1050 / max(z, 0.1); sp.append((W/2 + x*f, H/2 - y*f))
    if min(zs) < 1: continue
    shade = 0.55 + 0.45 * max(0, sum(n[i]*light[i] for i in range(3)))
    if abs(n[1]) > 0.7: shade = 0.92
    fill = np.array([min(255, int(c*255*shade)) for c in base], dtype=np.uint8)
    (x0, y0), (x1, y1), (x2, y2) = sp
    minx, maxx = max(0, int(min(x0, x1, x2))), min(W-1, int(max(x0, x1, x2))+1)
    miny, maxy = max(0, int(min(y0, y1, y2))), min(H-1, int(max(y0, y1, y2))+1)
    if maxx < minx or maxy < miny: continue
    ys, xs = np.mgrid[miny:maxy+1, minx:maxx+1]
    den = (y1-y2)*(x0-x2) + (x2-x1)*(y0-y2)
    if abs(den) < 1e-9: continue
    a = ((y1-y2)*(xs-x2) + (x2-x1)*(ys-y2)) / den; b = ((y2-y0)*(xs-x2) + (x0-x2)*(ys-y2)) / den; c = 1-a-b
    inside = (a >= -0.001) & (b >= -0.001) & (c >= -0.001)
    if not inside.any(): continue
    z = a*zs[0] + b*zs[1] + c*zs[2]; sub = zbuf[miny:maxy+1, minx:maxx+1]; mask = inside & (z < sub)
    if mask.any(): sub[mask] = z[mask]; img_arr[miny:maxy+1, minx:maxx+1][mask] = fill
out.parent.mkdir(parents=True, exist_ok=True); Image.fromarray(img_arr).save(out)
print(out, len(tris), "tris bbox", [round(v, 1) for v in mins], [round(v, 1) for v in maxs])
