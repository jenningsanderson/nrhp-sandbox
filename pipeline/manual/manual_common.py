#!/usr/bin/env python3
"""Shared primitives for MANUAL bespoke NRHP models (not a generator).

Each pipeline/manual/<ref>.py contains the building-specific massing,
fenestration and landmark features decided by an agent that read the
nomination Section 7 and viewed the Photos PDF. This module only provides
geometry helpers (adapted from prototype 04001085.py Builder), WKB footprint
parsing (no shapely in this environment), plain material texture (no photo
textures, no baked windows), glTF writing via build_nrhp_models.write_gltf,
and a z-buffer review renderer (adapted from render_review.py, parameterized
target/distance/colors). It does NOT choose heights, bays or features.
Plan coords: x=east, y=north (m, centroid origin); glTF [x, height, -y].
"""
import base64, io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
import footprints
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]

def plain_material(color, mortar=(105, 92, 80)):
    """Brick-course texture in the wall color only; windows are geometry."""
    img = Image.new("RGB", (128, 128), tuple(int(c * 255) for c in color[:3]))
    d = ImageDraw.Draw(img)
    for y in range(0, 128, 10):
        d.line([(0, y), (128, y)], fill=mortar, width=1)
    for row, y in enumerate(range(0, 128, 10)):
        for x in range((row % 2) * 16, 128, 32):
            d.line([(x, y), (x, y + 10)], fill=mortar, width=1)
    buf = io.BytesIO(); img.save(buf, "JPEG", quality=72); return buf.getvalue()

def _parse_wkb(hexs):
    b = bytes.fromhex(hexs); e = '<' if b[0] == 1 else '>'
    typ = struct.unpack_from(e + 'I', b, 1)[0] % 1000; off = 5
    if typ == 3:
        nr = struct.unpack_from(e + 'I', b, off)[0]; off += 4; rings = []
        for _ in range(nr):
            n = struct.unpack_from(e + 'I', b, off)[0]; off += 4
            rings.append([struct.unpack_from(e + 'dd', b, off + 16 * i) for i in range(n)])
            off += 16 * n
        return rings
    raise ValueError(f"unsupported WKB type {typ}")

def footprint(gers):
    """Overture footprint ring as local plan metres about polygon centroid."""
    footprints.ensure("montana", gers)
    cache = json.loads((ROOT / ".cache-nrhp-match/overture-montana.json").read_text())
    b = [x for x in cache["buildings"] if x["id"] == gers][0]
    ring = _parse_wkb(b["geometry_wkb_hex"])[0][:-1]
    # polygon centroid (shoelace on coords translated to first vertex;
    # raw lon/lat shoelace suffers catastrophic cancellation)
    ox, oy = ring[0]
    loc = [(x - ox, y - oy) for x, y in ring]
    a = cx = cy = 0.0
    for i in range(len(loc)):
        x1, y1 = loc[i]; x2, y2 = loc[(i + 1) % len(loc)]
        f = x1 * y2 - x2 * y1; a += f; cx += (x1 + x2) * f; cy += (y1 + y2) * f
    a /= 2; lon0, lat0 = ox + cx / (6 * a), oy + cy / (6 * a)
    pts = [[(lon - lon0) * 111320 * math.cos(math.radians(lat0)),
            (lat - lat0) * 110540] for lon, lat in ring]
    return pts, b

def P(p, h):
    return [p[0], h, -p[1]]

class Builder:
    def __init__(self, pts):
        self.g = bm.Geometry(); self.pts = pts
        self.c = (sum(p[0] for p in pts) / len(pts),
                  sum(p[1] for p in pts) / len(pts))
    def outward(self, a, b, ref=None):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy)
        n = [dy / L, -dx / L]; mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
        c = ref if ref is not None else self.c
        if (mid[0] - c[0]) * n[0] + (mid[1] - c[1]) * n[1] < 0:
            n = [-n[0], -n[1]]
        return n, L
    def wall(self, a, b, h, mat="wall", h0=0.0, off=0.0, ref=None):
        n, L = self.outward(a, b, ref)
        a2 = [a[0] + n[0] * off, a[1] + n[1] * off]
        b2 = [b[0] + n[0] * off, b[1] + n[1] * off]
        self.g.quad(mat, P(a2, h0), P(b2, h0), P(b2, h), P(a2, h),
                    u=max(0.5, L / 2.2), v=max(0.4, (h - h0) / 2.2),
                    normal=[n[0], 0, -n[1]])
    def strip(self, a, b, h0, h1, mat, off, ref=None):
        self.wall(a, b, h1, mat, h0, off, ref)
    def poly_on_face(self, a, b, t_center, width_m, outline, mat, off=0.07, ref=None):
        n, L = self.outward(a, b, ref)
        d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        cx = a[0] + (b[0] - a[0]) * t_center + n[0] * off
        cy = a[1] + (b[1] - a[1]) * t_center + n[1] * off
        pts3 = [[cx + d[0] * u * width_m, h, -(cy + d[1] * u * width_m)]
                for u, h in outline]
        cen = [sum(p[i] for p in pts3) / len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i + 1) % len(pts3)],
                            normal=[n[0], 0, -n[1]])
    def rect(self, a, b, t, w, h0, h1, mat, off=0.07, ref=None):
        self.poly_on_face(a, b, t, w,
                          [(-0.5, h0), (0.5, h0), (0.5, h1), (-0.5, h1)],
                          mat, off, ref)
    def window(self, a, b, t, w, h0, h1, mat="accent", trim=True,
               mullions=0, transom=False, ref=None):
        if trim:
            self.rect(a, b, t, w + 0.16, h0 - 0.05, h1 + 0.05, "trim", 0.055, ref)
        self.rect(a, b, t, w, h0, h1, mat, 0.075, ref)
        n, L = self.outward(a, b, ref)
        for i in range(mullions):
            tt = t + ((i + 1) / (mullions + 1) - 0.5) * w / L
            self.rect(a, b, tt, 0.07, h0, h1, "trim", 0.09, ref)
        if transom:
            self.rect(a, b, t, w, h1 - 0.45, h1 - 0.38, "trim", 0.09, ref)
        # sill
        self.rect(a, b, t, w + 0.22, h0 - 0.14, h0 - 0.03, "trim", 0.085, ref)
    def arch(self, a, b, t, w, h0, h1, mat="accent", trim=True, ref=None,
              mullion=False):
        def outline(wid, hh0, hh1):
            r = wid / 2; spring = hh1 - r
            o = [(-0.5, hh0), (0.5, hh0), (0.5, spring)]
            for i in range(1, 9):
                ang = math.pi * i / 8
                o.append((0.5 * math.cos(ang), spring + r * math.sin(ang)))
            o.append((-0.5, spring)); return o
        if trim:
            self.poly_on_face(a, b, t, w + 0.3, outline(w + 0.3, h0 - 0.05, h1 + 0.15),
                              "trim", 0.055, ref)
        self.poly_on_face(a, b, t, w, outline(w, h0, h1), mat, 0.075, ref)
        if mullion:
            self.rect(a, b, t, 0.08, h0, h1 - w * 0.3, "trim", 0.09, ref)
        self.rect(a, b, t, w + 0.26, h0 - 0.15, h0 - 0.03, "trim", 0.09, ref)
    def disc(self, a, b, t, diam, h_center, mat="accent", off=0.08, seg=14, ref=None):
        o = [(0.5 * math.cos(2 * math.pi * i / seg),
              h_center + diam / 2 * math.sin(2 * math.pi * i / seg))
             for i in range(seg)]
        self.poly_on_face(a, b, t, diam, o, mat, off, ref)
    def door(self, a, b, t, w=1.0, h0=0.15, h1=2.35, mat="accent", ref=None,
             transom_h=0.0):
        self.rect(a, b, t, w + 0.18, h0 - 0.03, h1 + transom_h + 0.06, "trim", 0.055, ref)
        self.rect(a, b, t, w, h0, h1, mat, 0.075, ref)
        if w > 1.3:  # paired leaves
            self.rect(a, b, t, 0.07, h0, h1, "trim", 0.09, ref)
        if transom_h:
            self.rect(a, b, t, w, h1 + 0.06, h1 + transom_h, "accent", 0.075, ref)
    def steps(self, a, b, t, w=2.0, top=0.45, nsteps=3, ref=None):
        n, L = self.outward(a, b, ref)
        cx = a[0] + (b[0] - a[0]) * t; cy = a[1] + (b[1] - a[1]) * t
        yaw = math.atan2(-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
        for i in range(nsteps):
            hh = top * (nsteps - i) / nsteps; off = 0.22 + i * 0.3
            self.g.box("trim", [cx + n[0] * off, hh / 2, -(cy + n[1] * off)],
                       [w, hh, 0.32], yaw=yaw)
    def pilaster(self, a, b, t, w, h0, h1, mat="wall", off=0.14, ref=None,
                 capital=True):
        self.rect(a, b, t, w + 0.14, h0, h1, "trim", off - 0.035, ref)
        self.rect(a, b, t, w, h0, h1, mat, off, ref)
        if capital:
            self.rect(a, b, t, w + 0.22, h1 - 0.28, h1, "trim", off + 0.03, ref)
            self.rect(a, b, t, w + 0.18, h0, h0 + 0.3, "trim", off + 0.03, ref)
    def dentils(self, a, b, h, ref=None, spacing=0.42):
        n, L = self.outward(a, b, ref)
        count = max(2, int(L / spacing))
        for i in range(count):
            self.rect(a, b, (i + 0.5) / count, 0.18, h, h + 0.22, "trim", 0.17, ref)
    def roof_slab(self, pts, h, mat="roof", inset=0.0):
        """Flat roof over polygon (ear-clip), slightly below parapet top."""
        if inset:
            cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
            pts = [[p[0] + (cx - p[0]) * inset, p[1] + (cy - p[1]) * inset] for p in pts]
        for i, j, k in bm.ear_clip([list(p) for p in pts]):
            self.g.triangle(mat, P(pts[i], h), P(pts[j], h), P(pts[k], h),
                            normal=[0, 1, 0])
    def box_at(self, center_plan, size, h_center, mat="wall", yaw=0.0):
        self.g.box(mat, [center_plan[0], h_center, -center_plan[1]], size, yaw=yaw)
    def column(self, center_plan, radius, h0, h1, mat="trim", seg=12):
        self.g.cylinder(mat, [center_plan[0], h0, -center_plan[1]],
                        radius, h1 - h0, segments=seg)

def write_model(model, builder):
    """Write glTF only. Manifest/by-GERS merge is the coordinator's job."""
    bm.facade_texture = plain_material
    bm.OUT = ROOT / "public/models/montana"
    result = bm.write_gltf(model, builder.g, b"")
    print(result)
    return result

def render(gltf_path, out_path, azimuth_deg, elev_deg=14, dist=50,
           target=(0, 3.5, 0), colors=None):
    """Z-buffer perspective render; azimuth = camera offset atan2(z,x) deg
    in glTF coords (x east, z south). NW camera = (-x,-z) => az -135."""
    import os
    if os.environ.get("NRHP_NO_RENDER"): return  # previews are slow and the parquet build discards them
    import numpy as np
    data = json.loads(Path(gltf_path).read_text())
    buf = base64.b64decode(data["buffers"][0]["uri"].split(",", 1)[1])
    tris = []
    palette = {"wall": (0.62, 0.38, 0.30), "roof": (0.42, 0.40, 0.38),
               "trim": (0.88, 0.83, 0.72), "accent": (0.16, 0.20, 0.24)}
    if colors:
        palette.update(colors)
    for prim in data["meshes"][0]["primitives"]:
        pa = data["accessors"][prim["attributes"]["POSITION"]]
        pv = data["bufferViews"][pa["bufferView"]]
        pos = struct.unpack_from(f"<{pa['count']*3}f", buf, pv.get("byteOffset", 0))
        na = data["accessors"][prim["attributes"]["NORMAL"]]
        nv = data["bufferViews"][na["bufferView"]]
        nor = struct.unpack_from(f"<{na['count']*3}f", buf, nv.get("byteOffset", 0))
        ia = data["accessors"][prim["indices"]]
        iv = data["bufferViews"][ia["bufferView"]]
        idx = struct.unpack_from(f"<{ia['count']}I", buf, iv.get("byteOffset", 0))
        mat = data["materials"][prim["material"]].get("name", "wall")
        base = palette.get(mat, (0.7, 0.7, 0.7))
        for i in range(0, len(idx), 3):
            pts = [pos[idx[i + j] * 3:idx[i + j] * 3 + 3] for j in range(3)]
            tris.append((pts, base, nor[idx[i] * 3:idx[i] * 3 + 3]))
    az, el = math.radians(azimuth_deg), math.radians(elev_deg)
    cam = [target[0] + dist * math.cos(el) * math.cos(az),
           target[1] + dist * math.sin(el),
           target[2] + dist * math.cos(el) * math.sin(az)]
    fwd = [target[i] - cam[i] for i in range(3)]
    fl = math.sqrt(sum(v * v for v in fwd)); fwd = [v / fl for v in fwd]
    right = [-fwd[2], 0, fwd[0]]
    rl = math.hypot(right[0], right[2]) or 1
    right = [right[0] / rl, 0, right[2] / rl]
    up = [right[1] * fwd[2] - right[2] * fwd[1],
          right[2] * fwd[0] - right[0] * fwd[2],
          right[0] * fwd[1] - right[1] * fwd[0]]
    light = [-0.5, 0.8, -0.6]; ll = math.sqrt(sum(v * v for v in light))
    light = [v / ll for v in light]
    W, H = 1200, 800
    img = np.tile(np.array([232, 236, 238], dtype=np.uint8), (H, W, 1))
    img[H - 120:] = [196, 200, 188]
    zbuf = np.full((H, W), 1e18)
    for pts, base, n in tris:
        sp, zs = [], []
        for p in pts:
            v = [p[i] - cam[i] for i in range(3)]
            z = sum(v[i] * fwd[i] for i in range(3)); zs.append(z)
            x = sum(v[i] * right[i] for i in range(3))
            y = sum(v[i] * up[i] for i in range(3))
            f = 1050 / max(z, 0.1)
            sp.append((W / 2 + x * f, H / 2 - y * f))
        if min(zs) < 1:
            continue
        shade = 0.55 + 0.45 * max(0, sum(n[i] * light[i] for i in range(3)))
        if abs(n[1]) > 0.7:
            shade = 0.92
        fill = np.array([min(255, int(c * 255 * shade)) for c in base], dtype=np.uint8)
        (x0, y0), (x1, y1), (x2, y2) = sp
        minx, maxx = max(0, int(min(x0, x1, x2))), min(W - 1, int(max(x0, x1, x2)) + 1)
        miny, maxy = max(0, int(min(y0, y1, y2))), min(H - 1, int(max(y0, y1, y2)) + 1)
        if maxx < minx or maxy < miny:
            continue
        ys, xs = np.mgrid[miny:maxy + 1, minx:maxx + 1]
        den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(den) < 1e-9:
            continue
        aa = ((y1 - y2) * (xs - x2) + (x2 - x1) * (ys - y2)) / den
        bb = ((y2 - y0) * (xs - x2) + (x0 - x2) * (ys - y2)) / den
        cc = 1 - aa - bb
        inside = (aa >= -0.001) & (bb >= -0.001) & (cc >= -0.001)
        if not inside.any():
            continue
        z = aa * zs[0] + bb * zs[1] + cc * zs[2]
        sub = zbuf[miny:maxy + 1, minx:maxx + 1]
        mask = inside & (z < sub)
        if mask.any():
            sub[mask] = z[mask]
            img[miny:maxy + 1, minx:maxx + 1][mask] = fill
    out = Path(out_path); out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(img).save(out)
    print(out, len(tris), "tris")
    return out
