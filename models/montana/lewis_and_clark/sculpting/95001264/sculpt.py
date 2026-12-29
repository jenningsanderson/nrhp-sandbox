#!/usr/bin/env python3
"""Appleton House No. 9, 1999 Euclid Ave., Helena. Evidence (index): 2.5-story Queen Anne, brick first floor, staggered-butt shingles upper; steep gable across central core, lower cross gable rear; primary facade two-story octagonal bay to conical peak, second-floor balcony enframed by bay (later glass-enclosed); wooden porch lattice/bentwood arched openings wraps northwest corner, central pediment scrollwork; east low-relief gabled masses + narrow stair bay; west bay octagonal base/square above; south rear cross-gable, exterior chimney. Photo: central octagonal bay, three arched porch openings, conical cap. Footprint plain rectangle; bay/porch proud.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at -20.3 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0652587, 46.6056141) (models/model-anchors.json),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "95001264"; NAME = "Appleton House No. 9"; GERS = "8408b94a-c28c-47ba-ae8c-987bad422fa6"
ANG = -20.3; EAVE = 6.0; TOTAL = 9.2
WALL = [0.62, 0.38, 0.28, 1]; ROOF = [0.28, 0.24, 0.22, 1]; ACCENT = [0.17, 0.21, 0.25, 1]; TEXTURE = "brick"
ANCHOR = (-112.0652587, 46.6056141)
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
    s = S(); vf = V1  # north front on Euclid
    s.walls(U0, U1, V0, vf, 0, EAVE)
    _gable = "trim" if stage >= 5 else "wall"  # stage 5: gables are shingle (pale), not brick
    s.roof_gable(U0, U1, V0+2.2, vf, EAVE, TOTAL, axis="u", over=0.45, gable=_gable)
    s.roof_gable(-1.6, 3.6, V0, V0+5.4, EAVE-0.55, 8.2, axis="v", over=0.35, gable=_gable)  # rear cross gable
    cu = 1.0  # central octagonal bay
    pts = [(cu-1.75, vf-0.2), (cu-1.75, vf+0.8), (cu-0.9, vf+1.65),
           (cu+0.9, vf+1.65), (cu+1.75, vf+0.8), (cu+1.75, vf-0.2)]
    s.prism(pts, 0, 7.45)
    s.cone(cu, vf+0.55, 2.05, 7.45, 9.65, mat="roof", seg=8)  # conical peak above roof slope
    s.walls(U1, U1+0.85, 0.6, 3.4, 0, 6.6, sides="NSE")   # east stair bay
    s.roof_gable(U1, U1+0.85, 0.6, 3.4, 6.6, 7.7, axis="v", over=0.2, gable=_gable)
    wpts = [(U0, 0.4), (U0-0.95, 1.25), (U0-0.95, 3.15), (U0, 4.0)]  # west bay
    s.prism(wpts, 0, 3.25); s.walls(U0-0.8, U0, 1.05, 3.35, 3.25, 6.35, sides="NSW")
    if stage >= 2:
        s.box(U0-0.55, U1+0.55, vf, vf+1.75, 0, 0.48, mat="trim")       # porch deck front
        s.box(U0-1.75, U0, 3.6, vf+1.75, 0, 0.48, mat="trim")           # wrap NW corner
        s.roof_shed_v(U0-0.7, U1+0.7, vf-0.3, vf+1.95, 3.75, 3.28)
        s.roof_shed_u(U0-1.95, U0+0.3, 3.6, vf+1.95, 3.28, 3.75)
        for px in (U0-0.35, -1.55, 3.55, U1+0.35):
            s.column(px, vf+1.6, 0.48, 3.28, 0.11)
        for py in (4.2, 6.6):
            s.column(U0-1.6, py, 0.48, 3.28, 0.11)
        porch_front = ((U0-0.55, vf+1.75), (U1+0.55, vf+1.75))
        for t in (0.2, 0.5, 0.8):  # three broad bentwood arches (openings)
            s.win(porch_front, t, 2.15, 0.55, 3.2, "arch", mat="accent")
        bay_front = ((cu-0.9, vf+1.65), (cu+0.9, vf+1.65))
        s.win(bay_front, 0.5, 1.45, 0.85, 3.05)       # parlor bay window
        s.win(bay_front, 0.5, 1.45, 3.95, 6.55)       # glass-enclosed balcony
        front = ((U0, vf), (U1, vf))
        s.win(front, 0.14, 1.1, 0.6, 2.95, "door")
        for t in (0.14, 0.88): s.win(front, t, 0.92, 3.95, 5.75)
        east = ((U1, V0), (U1, vf)); west = ((U0, vf), (U0, V0))
        for seg in (east, west):
            for t in (0.22, 0.48, 0.78):
                s.win(seg, t, 0.9, 0.9, 2.85); s.win(seg, t, 0.9, 3.95, 5.75)
        s.win(((U1+0.85, 0.6), (U1+0.85, 3.4)), 0.5, 0.85, 3.7, 6.1, "arch")  # stair bay
        rear = ((U1, V0), (U0, V0))
        for t in (0.3, 0.68): s.win(rear, t, 0.9, 0.9, 2.85); s.win(rear, t, 0.9, 3.95, 5.6)
        s.win(rear, 0.5, 1.05, 0.45, 2.8, "door")
        s.steps(rear, 0.5, w=1.8, top=0.45, n=3)
    if stage >= 3:
        s.band(U0, U1, V0, vf, 3.18, 3.42, mat="trim", off=0.07)  # brick/shingle storey divide (two-tone band removed: painter slash)
        s.band(U0-0.7, U1+0.7, vf-0.3, vf+1.95, 3.02, 3.3, mat="trim", off=0.06)  # lattice frieze
        s.pyramid(cu, vf+1.95, 1.35, 0.5, 3.28, 4.35)  # central porch pediment
        s.rail(((U0-0.55, vf+1.75), (-1.55, vf+1.75)), 0.48, 1.35)
        s.rail(((3.55, vf+1.75), (U1+0.55, vf+1.75)), 0.48, 1.35)
        s.chimney(-2.35, V0-0.35, 0, 8.85, 0.85)  # exterior rear chimney, offset west
        s.dormer(-2.6, V0+0.4, "S", 6.15, w=1.0, h=1.25, depth=1.1)
        s.brackets(((U0, vf), (U1, vf)), EAVE, n=9)
    if stage == 4:  # JUDGE largest fix: upper-storey staggered shingle courses over brick first floor
        for h in [3.5 + 0.42*i for i in range(6)]:
            s.band(U0, U1, V0, vf, h, h+0.2, mat="roof", off=0.055)
        front = ((U0, vf+0.1), (U1, vf+0.1))  # upper front windows proud of shingle courses
        for t in (0.14, 0.88): s.win(front, t, 0.95, 3.95, 5.8)
        bay_front = ((cu-0.9, vf+1.73), (cu+0.9, vf+1.73))
        s.win(bay_front, 0.5, 1.5, 3.95, 6.6)
        for seg in [((U1+0.1, V0), (U1+0.1, vf)), ((U0-0.1, vf), (U0-0.1, V0))]:
            for t in (0.22, 0.48, 0.78): s.win(seg, t, 0.92, 3.95, 5.8)
    if stage >= 5:  # FIX LOOP stage 5 (JUDGE held: upper storey still brick-toned)
        # Two-material storeys within writer's 4 materials: wall=brick texture
        # (1st floor), trim=cream/pale staggered-butt shingle cladding solid
        # over the whole upper storey (photo: pale shingles vs red-orange
        # brick), roof=dark shingle roof + thin course lines, accent=glass.
        s.band(U0, U1, V0, vf, 3.42, 6.02, mat="trim", off=0.09)
        pts5 = [(cu-1.84, vf-0.2), (cu-1.84, vf+0.86), (cu-0.95, vf+1.74),
                (cu+0.95, vf+1.74), (cu+1.84, vf+0.86), (cu+1.84, vf-0.2)]
        s.prism(pts5, 3.42, 7.45, mat="trim")  # octagonal bay upper, pale shingle
        s.walls(U0-0.89, U0+0.02, 0.98, 3.42, 3.25, 6.35, mat="trim", sides="NSW")  # west bay square upper
        s.walls(U1-0.02, U1+0.94, 0.53, 3.47, 3.42, 6.6, mat="trim", sides="NSE")  # east stair bay upper
        for h in [3.62 + 0.43*i for i in range(6)]:  # staggered course lines, thin
            s.band(U0, U1, V0, vf, h, h+0.045, mat="roof", off=0.105)
        # Upper windows re-placed proud of the shingle cladding, once only
        front = ((U0, vf+0.16), (U1, vf+0.16))
        for t in (0.14, 0.88): s.win(front, t, 0.95, 3.95, 5.8)
        s.win(((cu-0.95, vf+1.82), (cu+0.95, vf+1.82)), 0.5, 1.5, 3.95, 6.6)  # enclosed balcony
        for seg in [((U1+0.16, V0), (U1+0.16, vf)), ((U0-0.16, vf), (U0-0.16, V0)),
                    ((U1, V0-0.16), (U0, V0-0.16))]:
            for t in (0.22, 0.48, 0.78) if seg[0][1] != seg[1][1] else (0.3, 0.68):
                s.win(seg, t, 0.92, 3.95, 5.8)
        s.win(((U1+1.0, 0.6), (U1+1.0, 3.4)), 0.5, 0.85, 3.7, 6.1, "arch")  # stair bay
    return s

def write_stage(stage, slug):
    s = build(stage)
    bm.facade_texture = ml.plain_texture(TEXTURE)
    bm.OUT = HERE
    model = {"slug": slug, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF (index evidence)",
             "photoPage": "", "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF,
             "accentColor": ACCENT, "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": "Eave 6.0/ridge 9.2 from Design No.521 story heights+photo; Overture ML 5.09m near eave, flagged."}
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
    r5 = write_stage(5, "iteration-5")
    tris = render_gltf_png.render(HERE / "iteration-5.gltf",
                                  HERE / "iteration-5.png",
                                  f"{REF} {NAME} iteration 5 (fix loop)")
    (HERE / "iteration-5.gltf").unlink()
    print(" stage 5 fix", r5, "render tris", tris)
    print(" candidate", write_stage(5, "candidate"))

if __name__ == "__main__":
    main()
