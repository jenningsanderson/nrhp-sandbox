#!/usr/bin/env python3
"""Cathedral of Saint Helena, 530 N. Ewing St. Evidence (index): tawny Bedford Indiana limestone, steeply pitched red-tile roof, cruciform plan, twin transepts, semi-circular apse, two tiers tall wide windows aisle+clerestory, matched spires 250ft, life-size statuary west front; twin front towers dark spires+crosses, transept gable, low side aisles, ~5 tall arched nave windows. Heights: clerestory eave 20.45, nave ridge ~27.5 photo ratio, spires 76.2 (250ft Section 7; earlier note 230ft/70.1m conflict flagged).

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at -29.4 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0336073, 46.5901208) (models/model-anchors.json),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "80004270"; NAME = "Cathedral of Saint Helena"; GERS = "81c86880-c260-408f-b350-f28b7233e6cc"
ANG = -29.4; EAVE = 20.45; TOTAL = 76.2
WALL = [0.76, 0.68, 0.52, 1]; ROOF = [0.55, 0.22, 0.16, 1]; ACCENT = [0.2, 0.28, 0.45, 1]; TEXTURE = "ashlar"
ANCHOR = (-112.0336073, 46.5901208)
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
import manual_lib as ml
import build_nrhp_models as bm
import render_gltf_png

def footprint_pts():
    """manual_lib.footprint (Overture cache) if present, else the anchor
    registry WKB; either way re-rooted at the ring vertex-mean anchor."""
    try:
        pts, _b = ml.footprint(GERS)
        pts = [[float(x), float(y)] for x, y in pts]
        # re-root area-centroid frame at registry anchor (ring vertex-mean
        # incl. closing vertex, as in pipeline/model_anchors.py)
        n = len(pts)
        mx = (sum(p[0] for p in pts) + pts[0][0]) / (n + 1)
        my = (sum(p[1] for p in pts) + pts[0][1]) / (n + 1)
        return [[p[0] - mx, p[1] - my] for p in pts]
    except Exception:
        anchors = json.loads((ROOT / "models/model-anchors.json").read_text())["anchors"]
        e = anchors[GERS]; raw = bytes.fromhex(e["footprintWkbHex"])
        en = "<" if raw[0] == 1 else ">"
        nr = struct.unpack_from(en + "I", raw, 5)[0]; off = 9; ring = []
        for _ in range(nr):
            n = struct.unpack_from(en + "I", raw, off)[0]; off += 4
            ring = [struct.unpack_from(en + "dd", raw, off + i * 16) for i in range(n)]
            off += n * 16
        ring = ring[:-1]; lon0, lat0 = e["lon"], e["lat"]
        kx = 111320 * math.cos(math.radians(lat0))
        pts = [[(lon - lon0) * kx, (lat - lat0) * 110540] for lon, lat in ring]
    return pts  # already relative to the anchor lon/lat

PTS = footprint_pts()
_th = math.radians(ANG); _U = (math.cos(_th), math.sin(_th)); _V = (-math.sin(_th), math.cos(_th))
def T(u, v): return [u * _U[0] + v * _V[0], u * _U[1] + v * _V[1]]
_loc = [(p[0] * _U[0] + p[1] * _U[1], p[0] * _V[0] + p[1] * _V[1]) for p in PTS]
U0, U1 = min(p[0] for p in _loc), max(p[0] for p in _loc)
V0, V1 = min(p[1] for p in _loc), max(p[1] for p in _loc)

class S:
    """Bespoke sculptor helpers over manual_lib.Builder (primitives only;
    every mass/opening decision is hand-specified in build() below)."""
    def __init__(self):
        self.B = ml.Builder(PTS)
    def seg(self, p, q, h0, h1, mat="wall", off=0.0):
        self.B.wall(T(*p), T(*q), h1, mat, h0, off)
    def walls(self, u0, u1, v0, v1, h0, h1, mat="wall", sides="NESW"):
        if "N" in sides: self.seg((u0, v1), (u1, v1), h0, h1, mat)
        if "S" in sides: self.seg((u1, v0), (u0, v0), h0, h1, mat)
        if "E" in sides: self.seg((u1, v0), (u1, v1), h0, h1, mat)
        if "W" in sides: self.seg((u0, v1), (u0, v0), h0, h1, mat)
    def band(self, u0, u1, v0, v1, h0, h1, mat="trim", off=0.06):
        for p, q in [((u0, v1), (u1, v1)), ((u1, v0), (u0, v0)),
                     ((u1, v0), (u1, v1)), ((u0, v1), (u0, v0))]:
            n = max(1, int(math.hypot(q[0]-p[0], q[1]-p[1]) / 1.8))
            for i in range(n):
                a = (p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n)
                b = (p[0]+(q[0]-p[0])*(i+1)/n, p[1]+(q[1]-p[1])*(i+1)/n)
                self.B.strip(T(*a), T(*b), h0, h1, mat, off)
    def win(self, seg, t, w, h0, h1, kind="rect", mat="accent"):
        a, b = T(*seg[0]), T(*seg[1])
        if kind == "arch": self.B.arch(a, b, t, w, h0, h1, mat, keystone=True)
        elif kind == "gothic": self.B.gothic(a, b, t, w, h0, h1, mat)
        elif kind == "door": self.B.door(a, b, t, w, h0, h1, double=(w > 1.3))
        elif kind == "disc": self.B.disc(a, b, t, w, (h0 + h1) / 2, mat, ring=True)
        else: self.B.rect(a, b, t, w, h0, h1, mat, mullions=2 if w > 1.2 else 1)
    def roof_gable(self, u0, u1, v0, v1, eave, ridge, axis="u", over=0.3,
                   mat="roof", gable="wall"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if axis == "u":
            vm = (v0 + v1) / 2
            self.B.roof_quad(mat, (T(u0, v0), eave), (T(u1, v0), eave), (T(u1, vm), ridge), (T(u0, vm), ridge))
            self.B.roof_quad(mat, (T(u1, v1), eave), (T(u0, v1), eave), (T(u0, vm), ridge), (T(u1, vm), ridge))
            for u in (u0 + over, u1 - over):
                self.B.g.triangle(gable, ml.P(T(u, v0 + over), eave), ml.P(T(u, v1 - over), eave), ml.P(T(u, vm), ridge))
        else:
            um = (u0 + u1) / 2
            self.B.roof_quad(mat, (T(u1, v0), eave), (T(u1, v1), eave), (T(um, v1), ridge), (T(um, v0), ridge))
            self.B.roof_quad(mat, (T(u0, v1), eave), (T(u0, v0), eave), (T(um, v0), ridge), (T(um, v1), ridge))
            for v in (v0 + over, v1 - over):
                self.B.g.triangle(gable, ml.P(T(u0 + over, v), eave), ml.P(T(u1 - over, v), eave), ml.P(T(um, v), ridge))
    def roof_hip(self, u0, u1, v0, v1, eave, ridge, inset, over=0.3, mat="roof"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1 - u0) >= (v1 - v0):
            vm = (v0 + v1) / 2; a, b = u0 + inset, u1 - inset
            self.B.roof_quad(mat, (T(u0, v0), eave), (T(u1, v0), eave), (T(b, vm), ridge), (T(a, vm), ridge))
            self.B.roof_quad(mat, (T(u1, v1), eave), (T(u0, v1), eave), (T(a, vm), ridge), (T(b, vm), ridge))
            self.B.g.triangle(mat, ml.P(T(u1, v0), eave), ml.P(T(u1, v1), eave), ml.P(T(b, vm), ridge))
            self.B.g.triangle(mat, ml.P(T(u0, v1), eave), ml.P(T(u0, v0), eave), ml.P(T(a, vm), ridge))
        else:
            um = (u0 + u1) / 2; a, b = v0 + inset, v1 - inset
            self.B.roof_quad(mat, (T(u1, v0), eave), (T(u1, v1), eave), (T(um, b), ridge), (T(um, a), ridge))
            self.B.roof_quad(mat, (T(u0, v1), eave), (T(u0, v0), eave), (T(um, a), ridge), (T(um, b), ridge))
            self.B.g.triangle(mat, ml.P(T(u0, v1), eave), ml.P(T(u1, v1), eave), ml.P(T(um, b), ridge))
            self.B.g.triangle(mat, ml.P(T(u1, v0), eave), ml.P(T(u0, v0), eave), ml.P(T(um, a), ridge))
    def roof_shed_v(self, u0, u1, v0, v1, h_v0, h_v1, over=0.25, mat="roof"):
        n = max(1, int(abs(u1-u0) / 1.8))
        for i in range(n):
            a = u0 + (u1-u0)*i/n; b = u0 + (u1-u0)*(i+1)/n
            self.B.roof_quad(mat, (T(a-over, v0-over), h_v0), (T(b+over, v0-over), h_v0),
                             (T(b+over, v1+over), h_v1), (T(a-over, v1+over), h_v1))
        for u in (u0, u1):
            self.B.g.triangle("wall", ml.P(T(u, v0), h_v0), ml.P(T(u, v1), h_v1), ml.P(T(u, v1), h_v0))
    def roof_shed_u(self, u0, u1, v0, v1, h_u0, h_u1, over=0.25, mat="roof"):
        n = max(1, int(abs(v1-v0) / 1.8))
        for i in range(n):
            a = v0 + (v1-v0)*i/n; b = v0 + (v1-v0)*(i+1)/n
            self.B.roof_quad(mat, (T(u0-over, b+over), h_u0), (T(u0-over, a-over), h_u0),
                             (T(u1+over, a-over), h_u1), (T(u1+over, b+over), h_u1))
        for v in (v0, v1):
            self.B.g.triangle("wall", ml.P(T(u0, v), h_u0), ml.P(T(u1, v), h_u1), ml.P(T(u1, v), h_u0))
    def pyramid(self, cu, cv, hu, hv, eave, top, mat="roof"):
        c = [(cu - hu, cv - hv), (cu + hu, cv - hv), (cu + hu, cv + hv), (cu - hu, cv + hv)]
        for i in range(4):
            self.B.g.triangle(mat, ml.P(T(*c[i]), eave), ml.P(T(*c[(i + 1) % 4]), eave), ml.P(T(cu, cv), top))
    def cone(self, u, v, r, h0, h1, mat="roof", seg=8):
        x, y = T(u, v); self.B.g.cone(mat, [x, h0, -y], r, h1 - h0, segments=seg)
    def cyl(self, u, v, r, h0, h1, mat="wall", seg=12):
        x, y = T(u, v); self.B.g.cylinder(mat, [x, h0, -y], r, h1 - h0, segments=seg)
    def box(self, u0, u1, v0, v1, h0, h1, mat="trim"):
        x, y = T((u0 + u1) / 2, (v0 + v1) / 2)
        self.B.g.box(mat, [x, (h0 + h1) / 2, -y], [abs(u1 - u0), h1 - h0, abs(v1 - v0)], yaw=-_th)
    def prism(self, pts, h0, h1, mat="wall", cap=None):
        for i in range(len(pts)):
            self.seg(pts[i], pts[(i + 1) % len(pts)], h0, h1, mat)
        if cap:
            cu = sum(p[0] for p in pts) / len(pts); cv = sum(p[1] for p in pts) / len(pts)
            for i in range(len(pts)):
                self.B.g.triangle(cap, ml.P(T(cu, cv), h1), ml.P(T(*pts[i]), h1),
                                  ml.P(T(*pts[(i + 1) % len(pts)]), h1))
    def chimney(self, u, v, h0, h1, w=0.7, mat="wall"):
        self.box(u - w / 2, u + w / 2, v - w / 2, v + w / 2, h0, h1, mat)
        self.box(u - w / 2 - 0.09, u + w / 2 + 0.09, v - w / 2 - 0.09, v + w / 2 + 0.09, h1 - 0.14, h1, "trim")
    def column(self, u, v, h0, h1, r=0.11, mat="trim"):
        x, y = T(u, v); self.B.column(x, y, h0, h1, r, mat)
    def dormer(self, u, v, face, h_base, w=1.0, h=1.5, depth=1.3):
        # face = side the dormer window faces ('S' front at v, body extends +v)
        if face in "SN":
            sgn = 1 if face == "S" else -1
            v1 = v + sgn * depth
            self.walls(u - w / 2, u + w / 2, min(v, v1), max(v, v1), h_base, h_base + h,
                       sides="EW" + ("S" if face == "S" else "N"))
            self.roof_gable(u - w / 2, u + w / 2, min(v, v1), max(v, v1),
                            h_base + h, h_base + h + w * 0.55, axis="v", over=0.12)
            seg = ((u - w / 2, v), (u + w / 2, v))
        else:
            sgn = 1 if face == "W" else -1
            u1 = u + sgn * depth
            self.walls(min(u, u1), max(u, u1), v - w / 2, v + w / 2, h_base, h_base + h,
                       sides="NS" + ("W" if face == "W" else "E"))
            self.roof_gable(min(u, u1), max(u, u1), v - w / 2, v + w / 2,
                            h_base + h, h_base + h + w * 0.55, axis="u", over=0.12)
            seg = ((u, v - w / 2), (u, v + w / 2))
        self.win(seg, 0.5, w * 0.62, h_base + 0.25, h_base + h - 0.15)
    def steps(self, seg, t, w=2.0, top=0.9, n=4):
        self.B.steps(T(*seg[0]), T(*seg[1]), t, w, top, n)
    def rail(self, seg, h0, h1, n=9):
        a, b = seg
        self.B.poly(T(*a), T(*b), 0.5, math.hypot(b[0] - a[0], b[1] - a[1]),
                    [(-.5, h1 - .07), (.5, h1 - .07), (.5, h1), (-.5, h1)], "trim", 0.05)
        for i in range(n):
            t = (i + 0.5) / n
            self.B.poly(T(*a), T(*b), t, 0.06, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.05)
    def brackets(self, seg, h, n=8):
        a, b = seg
        for i in range(n):
            t = (i + 0.5) / n; u = a[0] + (b[0] - a[0]) * t; v = a[1] + (b[1] - a[1]) * t
            self.box(u - 0.09, u + 0.09, v - 0.09, v + 0.09, h - 0.42, h, "trim")

def build(stage):
    s = S(); vc = 0.9  # nave centreline in v
    # twin west towers
    for v0, v1 in [(6.2, 13.1), (-12.7, -5.5)]:
        s.walls(U0, -22.2, v0, v1, 0, 38.0)
        s.walls(U0+0.35, -22.55, v0+0.35, v1-0.35, 38.0, 48.0)  # belfry stage
        s.cone(-27.45, (v0+v1)/2, 5.3, 48.0, 74.2, mat="roof", seg=8)  # octagonal spire
    s.walls(U0, -22.2, -5.5, 6.2, 0, 29.0, sides="NSW")  # west front block
    s.roof_gable(U0, -20.5, -5.5, 6.2, 29.0, 35.5, axis="u", over=0.3)
    s.walls(-22.2, 14.0, vc-5.1, vc+5.1, 0, EAVE, sides="NS")  # clerestory nave
    s.roof_gable(-22.2, 14.0, vc-5.1, vc+5.1, EAVE, 27.5, axis="u", over=0.35)
    for v0, v1 in [(-9.84, vc-5.1), (vc+5.1, 11.9)]:  # side aisles
        s.walls(-22.2, 0.0, v0, v1, 0, 9.5, sides="NS")
        s.roof_shed_v(-22.2, 0.0, v0, v1, 9.5 if v0 < vc else 12.5, 12.5 if v0 < vc else 9.5)
    s.walls(-1.0, 15.0, V0+0.4, V1-0.4, 0, EAVE, sides="NSEW")  # transept block
    s.roof_gable(-1.0, 15.0, V0+0.4, V1-0.4, EAVE, 27.5, axis="v", over=0.35)
    apse = [(14.0, vc-5.5), (20.5, vc-5.0), (23.8, vc-1.8), (23.8, vc+3.6), (20.5, vc+6.8), (14.0, vc+6.5)]
    s.prism(apse, 0, 16.0)
    s.cone(17.6, vc+0.5, 6.4, 16.0, 24.5, mat="roof", seg=10)  # apse conical roof approx
    for v0, v1 in [(-14.7, -6.0), (8.0, 17.1)]:  # side chapels flanking apse
        s.walls(16.0, 25.7, v0, v1, 0, 10.0, sides="NSE")
        s.roof_hip(16.0, 25.7, v0, v1, 10.0, 14.5, inset=3.2)
    if stage >= 2:
        west = ((U0, -5.5), (U0, 6.2))
        s.win(west, 0.5, 5.6, 17.5, 23.1, "disc")  # rose window
        for t in (0.22, 0.5, 0.78):
            s.win(west, t, 2.1, 0.2, 8.6, "gothic")  # three portals
        for v0, v1 in [(6.2, 13.1), (-12.7, -5.5)]:  # paired lancet belfries, west faces
            seg = ((U0+0.35, v0+0.35), (U0+0.35, v1-0.35))
            for t in (0.32, 0.68): s.win(seg, t, 1.5, 39.5, 46.8, "gothic")
            seg2 = ((U0, v0), (U0, v1))
            for t in (0.32, 0.68): s.win(seg2, t, 1.6, 12.0, 24.0, "gothic")
        for seg, h0, h1 in [(((-22.2, vc-5.1), (0.0, vc-5.1)), 12.8, 19.6),
                            (((0.0, vc+5.1), (-22.2, vc+5.1)), 12.8, 19.6),
                            (((-22.2, -9.84), (0.0, -9.84)), 1.8, 8.6),
                            (((0.0, 11.9), (-22.2, 11.9)), 1.8, 8.6)]:  # two tiers, 5 bays
            for i in range(5): s.win(seg, (i+0.5)/5, 2.3, h0, h1, "gothic")
        for seg in [((15.0, V0+0.4), (-1.0, V0+0.4)), ((-1.0, V1-0.4), (15.0, V1-0.4))]:
            s.win(seg, 0.5, 6.4, 4.0, 17.5, "gothic")   # transept great window
            s.win(seg, 0.5, 3.0, 18.6, 21.6, "disc")    # small rose
            s.win(seg, 0.5, 2.2, 0.2, 3.8, "gothic")    # transept portal
        for seg in [(apse[1], apse[2]), (apse[2], apse[3]), (apse[3], apse[4])]:
            s.win(seg, 0.5, 1.9, 3.0, 13.5, "gothic")
    if stage >= 3:
        for v0, v1 in [(6.2, 13.1), (-12.7, -5.5)]:  # pinnacles + crosses
            for cu, cv in [(U0+0.5, v0+0.5), (U0+0.5, v1-0.5), (-22.7, v0+0.5), (-22.7, v1-0.5)]:
                s.cyl(cu, cv, 0.55, 46.0, 50.5, mat="wall", seg=8)
                s.cone(cu, cv, 0.72, 50.5, 54.5, mat="roof", seg=8)
            cu, cv = -27.45, (v0+v1)/2
            s.box(cu-0.14, cu+0.14, cv-0.14, cv+0.14, 74.2, TOTAL, mat="trim")
            s.box(cu-0.85, cu+0.85, cv-0.14, cv+0.14, TOTAL-1.15, TOTAL-0.85, mat="trim")
        for i in range(6):  # aisle buttresses between bays
            u = -22.2 + i * 4.44
            s.box(u-0.55, u+0.55, -11.0, -9.7, 0, 10.5, mat="wall")
            s.box(u-0.55, u+0.55, 11.75, 13.05, 0, 10.5, mat="wall")
        west = ((U0, -5.5), (U0, 6.2))
        for t in (0.1, 0.36, 0.64, 0.9):  # statuary niches, simplified figures
            u = U0; v = -5.5 + 11.7 * t
            s.box(u-0.45, u, v-0.42, v+0.42, 9.2, 13.4, mat="trim")
            s.cyl(u-0.22, v, 0.3, 13.4, 14.15, mat="trim", seg=8)
        for k in range(6):  # rose spokes
            a = math.radians(k * 30)
            s.box(U0-0.18, U0, vc-2.75*math.sin(a)-0.16, vc-2.75*math.sin(a)+0.16,
                  20.3+2.75*math.cos(a)-0.16, 20.3+2.75*math.cos(a)+0.16, mat="trim")
        s.band(U0, -22.2, -12.7, 13.1, 37.4, 38.15, mat="trim", off=0.1)
    if stage >= 4:  # JUDGE largest fix: two-tier nave windows proud + tower side lancets + west gablet
        for seg, h0, h1 in [(((-22.2, vc-5.18), (0.0, vc-5.18)), 12.6, 19.9),
                            (((0.0, vc+5.18), (-22.2, vc+5.18)), 12.6, 19.9),
                            (((-22.2, -9.92), (0.0, -9.92)), 1.6, 8.8),
                            (((0.0, 11.98), (-22.2, 11.98)), 1.6, 8.8)]:
            for i in range(5): s.win(seg, (i+0.5)/5, 2.6, h0, h1, "gothic")
        for v0, v1 in [(6.2, 13.1), (-12.7, -5.5)]:  # tower flank lancets
            seg = ((U0, v0), (-22.2, v0)) if v0 > 0 else ((U0, v1), (-22.2, v1))
            for t in (0.35, 0.7): s.win(seg, t, 1.7, 14.0, 30.0, "gothic")
        s.pyramid(U0+0.4, vc, 1.2, 3.2, 29.0, 37.5)  # west-front gablet over rose
    return s

def write_stage(stage, slug):
    s = build(stage)
    bm.facade_texture = ml.plain_texture(TEXTURE)
    bm.OUT = HERE
    model = {"slug": slug, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF (index evidence)",
             "photoPage": "", "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF,
             "accentColor": ACCENT, "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": "Clerestory eave 20.45 (Overture/index), nave ridge 27.5 photo ratio, spire total 76.2=250ft Section 7; 230ft conflict flagged."}
    return bm.write_gltf(model, s.B.g, b"")

def main():
    print(REF, NAME, "anchor", ANCHOR, "u", round(U0, 2), round(U1, 2), "v", round(V0, 2), round(V1, 2))
    for stage in (1, 2, 3):
        r = write_stage(stage, f"iteration-{stage}")
        tris = render_gltf_png.render(HERE / f"iteration-{stage}.gltf",
                                      HERE / f"iteration-{stage}.png",
                                      f"{REF} {NAME} iteration {stage}")
        (HERE / f"iteration-{stage}.gltf").unlink()
        print(" stage", stage, r, "render tris", tris)
    r4 = write_stage(4, "iteration-4-judge")
    tris = render_gltf_png.render(HERE / "iteration-4-judge.gltf",
                                  HERE / "iteration-4-judge.png",
                                  f"{REF} {NAME} iteration 4 (judge)")
    (HERE / "iteration-4-judge.gltf").unlink()
    print(" stage 4 judge", r4, "render tris", tris)
    print(" candidate", write_stage(4, "candidate"))

if __name__ == "__main__":
    main()
