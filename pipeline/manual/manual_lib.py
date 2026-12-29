#!/usr/bin/env python3
"""Shared GEOMETRY PRIMITIVES for manual bespoke NRHP models.

Not a generator: no massing/fenestration decisions live here. Each
pipeline/manual/<ref>.py hand-specifies its building from nomination
Section 7 + Photos PDF, using these primitives (adapted from the
04001085 prototype Builder) and the glTF writer in build_nrhp_models.
Plan coords x=east, y=north (m, footprint centroid origin);
glTF [x, height, -y]. No photo textures.
"""
import io, json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_nrhp_models as bm
import footprints
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]

def footprint(gers):
    footprints.ensure("montana", gers)
    cache = json.loads((ROOT / ".cache-nrhp-match/overture-montana.json").read_text())
    b = [x for x in cache["buildings"] if x["id"] == gers][0]
    raw = bytes.fromhex(b["geometry_wkb_hex"])
    e = "<" if raw[0] == 1 else ">"
    assert struct.unpack_from(e + "I", raw, 1)[0] == 3, "polygon WKB expected"
    off = 5
    nr = struct.unpack_from(e + "I", raw, off)[0]; off += 4
    rings = []
    for _ in range(nr):
        n = struct.unpack_from(e + "I", raw, off)[0]; off += 4
        rings.append([struct.unpack_from(e + "dd", raw, off + i * 16) for i in range(n)])
        off += n * 16
    ring = rings[0][:-1]
    # area centroid (translate first: raw lon/lat cross products cancel catastrophically)
    ox, oy = ring[0]
    A = cx = cy = 0.0
    for i in range(len(ring)):
        x0, y0 = ring[i][0] - ox, ring[i][1] - oy
        x1, y1 = ring[(i + 1) % len(ring)][0] - ox, ring[(i + 1) % len(ring)][1] - oy
        cr = x0 * y1 - x1 * y0; A += cr; cx += (x0 + x1) * cr; cy += (y0 + y1) * cr
    lon0, lat0 = ox + cx / (3 * A), oy + cy / (3 * A)
    pts = [[(lon - lon0) * 111320 * math.cos(math.radians(lat0)), (lat - lat0) * 110540]
           for lon, lat in ring]
    return pts, b

def plain_texture(kind):
    """Material texture (brick courses / clapboard / ashlar / stucco), no windows."""
    def make(color):
        base = tuple(int(c * 255) for c in color[:3])
        img = Image.new("RGB", (128, 128), base)
        d = ImageDraw.Draw(img)
        dark = tuple(max(0, int(c * 0.72)) for c in base)
        if kind == "brick":
            for y in range(0, 128, 10):
                d.line([(0, y), (128, y)], fill=dark, width=1)
            for row, y in enumerate(range(0, 128, 10)):
                for x in range((row % 2) * 16, 128, 32):
                    d.line([(x, y), (x, y + 10)], fill=dark, width=1)
        elif kind == "clapboard":
            for y in range(0, 128, 9):
                d.line([(0, y), (128, y)], fill=dark, width=2)
        elif kind == "ashlar":
            for y in range(0, 128, 32):
                d.line([(0, y), (128, y)], fill=dark, width=1)
            for row, y in enumerate(range(0, 128, 32)):
                for x in range((row % 2) * 32, 128, 64):
                    d.line([(x, y), (x, y + 32)], fill=dark, width=1)
        elif kind == "stone":
            for y in range(0, 128, 21):
                d.line([(0, y), (128, y)], fill=dark, width=2)
            for row, y in enumerate(range(0, 128, 21)):
                for x in range((row % 2) * 21, 128, 42):
                    d.line([(x, y), (x, y + 21)], fill=dark, width=2)
        buf = io.BytesIO(); img.save(buf, "JPEG", quality=72); return buf.getvalue()
    return make

def P(p, h): return [p[0], h, -p[1]]

class Builder:
    def __init__(self, pts):
        self.g = bm.Geometry(); self.pts = pts
        self.c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    def outward(self, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
        n = [dy / L, -dx / L]; mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
        if (mid[0] - self.c[0]) * n[0] + (mid[1] - self.c[1]) * n[1] < 0: n = [-n[0], -n[1]]
        return n, L
    def wall(self, a, b, h, mat="wall", h0=0.0, off=0.0):
        n, L = self.outward(a, b)
        a2 = [a[0] + n[0] * off, a[1] + n[1] * off]; b2 = [b[0] + n[0] * off, b[1] + n[1] * off]
        self.g.quad(mat, P(a2, h0), P(b2, h0), P(b2, h), P(a2, h),
                    u=max(0.5, L / 2.2), v=max(0.4, (h - h0) / 2.2), normal=[n[0], 0, -n[1]])
    def strip(self, a, b, h0, h1, mat, off): self.wall(a, b, h1, mat, h0, off)
    def poly(self, a, b, t, width, outline, mat, off=0.07):
        n, L = self.outward(a, b); d = [(b[0] - a[0]) / L, (b[1] - a[1]) / L]
        cx = a[0] + (b[0] - a[0]) * t + n[0] * off; cy = a[1] + (b[1] - a[1]) * t + n[1] * off
        pts3 = [[cx + d[0] * u * width, h, -(cy + d[1] * u * width)] for u, h in outline]
        cen = [sum(p[i] for p in pts3) / len(pts3) for i in range(3)]
        for i in range(len(pts3)):
            self.g.triangle(mat, cen, pts3[i], pts3[(i + 1) % len(pts3)], normal=[n[0], 0, -n[1]])
    def rect(self, a, b, t, w, h0, h1, mat="accent", trim=True, mullions=1):
        if trim:
            self.poly(a, b, t, w + 0.18, [(-.5, h0 - .06), (.5, h0 - .06), (.5, h1 + .06), (-.5, h1 + .06)], "trim", 0.055)
        self.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, 0.075)
        n, L = self.outward(a, b)
        for k in range(mullions):
            tt = t + (k - (mullions - 1) / 2) * (w / max(mullions, 1)) / L
            self.poly(a, b, tt, 0.07, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.09)
        self.poly(a, b, t, w, [(-.5, (h0 + h1) / 2 - .035), (.5, (h0 + h1) / 2 - .035),
                                (.5, (h0 + h1) / 2 + .035), (-.5, (h0 + h1) / 2 + .035)], "trim", 0.09)
    def arch(self, a, b, t, w, h0, h1, mat="accent", keystone=False, rosette=False):
        def outline(wid, hh0, hh1):
            r = wid / 2; spring = hh1 - r; o = [(-.5, hh0), (.5, hh0), (.5, spring)]
            for i in range(1, 9):
                ang = math.pi * i / 8
                o.append((0.5 * math.cos(ang), spring + r * math.sin(ang)))
            o.append((-.5, spring)); return o
        self.poly(a, b, t, w + 0.3, outline(w + 0.3, h0 - 0.05, h1 + 0.15), "trim", 0.055)
        self.poly(a, b, t, w, outline(w, h0, h1), mat, 0.075)
        self.poly(a, b, t, 0.07, [(-.5, h0), (.5, h0), (.5, h1 - w * .3), (-.5, h1 - w * .3)], "trim", 0.09)
        self.poly(a, b, t, w + 0.24, [(-.5, h0 - .14), (.5, h0 - .14), (.5, h0 - .02), (-.5, h0 - .02)], "trim", 0.09)
        if keystone:
            self.poly(a, b, t, 0.22, [(-.5, h1 - .05), (.5, h1 - .05), (.5, h1 + .34), (-.5, h1 + .34)], "trim", 0.1)
        if rosette:
            self.disc(a, b, t, 0.3, h1 + 0.32, "trim", 0.09, seg=10)
    def gothic(self, a, b, t, w, h0, h1, mat="accent"):
        o = [(-.5, h0), (.5, h0), (.5, h1 - w * .55), (0, h1), (-.5, h1 - w * .55)]
        self.poly(a, b, t, w + 0.28, [(u * (w + .28) / w, h - .04 if i < 2 else h + .12) for i, (u, h) in enumerate(o)], "trim", 0.055)
        self.poly(a, b, t, w, o, mat, 0.075)
        self.poly(a, b, t, 0.07, [(-.5, h0), (.5, h0), (.5, h1 - w * .4), (-.5, h1 - w * .4)], "trim", 0.09)
    def disc(self, a, b, t, diam, hc, mat="accent", off=0.08, ring=False, seg=16):
        if ring: self.disc(a, b, t, diam + 0.34, hc, "trim", off - 0.02, seg=seg)
        o = [(0.5 * math.cos(2 * math.pi * i / seg), hc + diam / 2 * math.sin(2 * math.pi * i / seg)) for i in range(seg)]
        self.poly(a, b, t, diam, o, mat, off)
    def door(self, a, b, t, w=1.1, h0=0.9, h1=3.1, double=False, transom=True):
        if transom:
            self.rect(a, b, t, w, h1 + 0.06, h1 + 0.55)
        self.poly(a, b, t, w + 0.2, [(-.5, h0 - .04), (.5, h0 - .04), (.5, h1 + .08), (-.5, h1 + .08)], "trim", 0.055)
        self.poly(a, b, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.075)
        if double:
            self.poly(a, b, t, 0.08, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.09)
        # glazed upper panel
        self.poly(a, b, t, w * 0.62, [(-.5, h1 - .85), (.5, h1 - .85), (.5, h1 - .18), (-.5, h1 - .18)], "trim", 0.085)
    def steps(self, a, b, t, w=2.0, top=0.9, n=4):
        nn, L = self.outward(a, b)
        cx = a[0] + (b[0] - a[0]) * t; cy = a[1] + (b[1] - a[1]) * t
        yaw = math.atan2(-(b[1] - a[1]) / L, (b[0] - a[0]) / L)
        for i in range(n):
            hh = top * (n - i) / n; off = 0.3 + i * 0.32
            self.g.box("trim", [cx + nn[0] * off, hh / 2, -(cy + nn[1] * off)], [w, hh, 0.34], yaw=yaw)
    def column(self, x, y, h0, h1, r=0.11, mat="trim", square=False):
        if square:
            self.g.box(mat, [x, (h0 + h1) / 2, -y], [r * 2, h1 - h0, r * 2])
        else:
            self.g.cylinder(mat, [x, h0, -y], r, h1 - h0, segments=10)
            self.g.box(mat, [x, h1 - 0.07, -y], [r * 2.7, 0.14, r * 2.7])
            self.g.box(mat, [x, h0 + 0.07, -y], [r * 2.5, 0.14, r * 2.5])
    def box(self, mat, x0, x1, y0, y1, h0, h1):
        self.g.box(mat, [(x0 + x1) / 2, (h0 + h1) / 2, -(y0 + y1) / 2], [x1 - x0, h1 - h0, y1 - y0])
    def roof_quad(self, mat, a, b, c, d):
        # a,b eave edge (plan,h); c,d upper edge; normals auto
        self.g.quad(mat, P(a[0], a[1]), P(b[0], b[1]), P(c[0], c[1]), P(d[0], d[1]), u=3, v=2)
    def hip(self, x0, x1, y0, y1, eave, top, inset, mat="roof", over=0.25):
        # hipped roof over rectangle, ridge along longer axis
        x0 -= over; x1 += over; y0 -= over; y1 += over
        if (x1 - x0) >= (y1 - y0):
            ry = (y0 + y1) / 2; rx0, rx1 = x0 + inset, x1 - inset
            self.roof_quad(mat, ([x0, y0], eave), ([x1, y0], eave), ([rx1, ry], top), ([rx0, ry], top))
            self.roof_quad(mat, ([x1, y1], eave), ([x0, y1], eave), ([rx0, ry], top), ([rx1, ry], top))
            self.g.triangle(mat, P([x1, y0], eave), P([x1, y1], eave), P([rx1, ry], top))
            self.g.triangle(mat, P([x0, y1], eave), P([x0, y0], eave), P([rx0, ry], top))
        else:
            rx = (x0 + x1) / 2; ry0, ry1 = y0 + inset, y1 - inset
            self.roof_quad(mat, ([x1, y0], eave), ([x1, y1], eave), ([rx, ry1], top), ([rx, ry0], top))
            self.roof_quad(mat, ([x0, y1], eave), ([x0, y0], eave), ([rx, ry0], top), ([rx, ry1], top))
            self.g.triangle(mat, P([x0, y1], eave), P([x1, y1], eave), P([rx, ry1], top))
            self.g.triangle(mat, P([x1, y0], eave), P([x0, y0], eave), P([rx, ry0], top))
    def gable(self, x0, x1, y0, y1, eave, top, axis="x", mat="roof", over=0.3, gable_mat="wall"):
        x0 -= over; x1 += over; y0 -= over; y1 += over
        if axis == "x":  # ridge along x, gable faces E/W
            ry = (y0 + y1) / 2
            self.roof_quad(mat, ([x0, y0], eave), ([x1, y0], eave), ([x1, ry], top), ([x0, ry], top))
            self.roof_quad(mat, ([x1, y1], eave), ([x0, y1], eave), ([x0, ry], top), ([x1, ry], top))
            for x in (x0 + over, x1 - over):
                self.g.triangle(gable_mat, P([x, y0 + over], eave), P([x, y1 - over], eave), P([x, ry], top))
        else:  # ridge along y, gable faces N/S
            rx = (x0 + x1) / 2
            self.roof_quad(mat, ([x1, y0], eave), ([x1, y1], eave), ([rx, y1], top), ([rx, y0], top))
            self.roof_quad(mat, ([x0, y1], eave), ([x0, y0], eave), ([rx, y0], top), ([rx, y1], top))
            for y in (y0 + over, y1 - over):
                self.g.triangle(gable_mat, P([x0 + over, y], eave), P([x1 - over, y], eave), P([rx, y], top))
    def mansard_rect(self, x0, x1, y0, y1, eave, top, inset, mat="roof", bell=False):
        # steep mansard frustum over rectangle + flat cap; bell = 2-stage curve
        stages = [(eave, 0.0), ((eave + top) / 2, inset * 0.45), (top, inset)] if bell else [(eave, 0.0), (top, inset)]
        for (h0, i0), (h1, i1) in zip(stages, stages[1:]):
            a = [(x0 + i0, y0 + i0), (x1 - i0, y0 + i0), (x1 - i0, y1 - i0), (x0 + i0, y1 - i0)]
            b = [(x0 + i1, y0 + i1), (x1 - i1, y0 + i1), (x1 - i1, y1 - i1), (x0 + i1, y1 - i1)]
            for k in range(4):
                self.roof_quad(mat, (list(a[k]), h0), (list(a[(k + 1) % 4]), h0),
                               (list(b[(k + 1) % 4]), h1), (list(b[k]), h1))
        self.box(mat, x0 + inset, x1 - inset, y0 + inset, y1 - inset, top - 0.08, top)
    def mansard_poly(self, pts, eave, top, inset, mat="roof", bell=False):
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
        def shrunk(d):
            out = []
            for p in pts:
                vx, vy = p[0] - cx, p[1] - cy; L = math.hypot(vx, vy) or 1
                out.append([p[0] - vx / L * d, p[1] - vy / L * d])
            return out
        stages = [(eave, 0.0), ((eave + top) / 2, inset * 0.4), (top, inset)] if bell else [(eave, 0.0), (top, inset)]
        for (h0, i0), (h1, i1) in zip(stages, stages[1:]):
            a, b = shrunk(i0), shrunk(i1)
            for k in range(len(pts)):
                self.roof_quad(mat, (a[k], h0), (a[(k + 1) % len(pts)], h0),
                               (b[(k + 1) % len(pts)], h1), (b[k], h1))
        cap = shrunk(inset)
        for k in range(len(cap)):
            self.g.triangle(mat, P([cx, cy], top), P(cap[k], top), P(cap[(k + 1) % len(cap)], top))
        return cap
    def chimney(self, x, y, h0, h1, w=0.7, mat="wall"):
        self.box(mat, x - w / 2, x + w / 2, y - w / 2, y + w / 2, h0, h1)
        self.box("trim", x - w / 2 - .08, x + w / 2 + .08, y - w / 2 - .08, y + w / 2 + .08, h1 - .12, h1)

def write_model(ref, name, gers, B, wall, roof, accent, eave, total, note, texture="brick"):
    bm.facade_texture = plain_texture(texture)
    bm.OUT = ROOT / "public/models/montana"
    model = {"slug": ref, "name": name, "nrhpRef": ref, "buildingId": gers,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": wall, "roofColor": roof, "accentColor": accent,
             "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    result = bm.write_gltf(model, B.g, b"")
    print(ref, result)
    return result
