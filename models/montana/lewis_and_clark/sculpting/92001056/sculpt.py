#!/usr/bin/env python3
"""Herman Kemna House, 635 First St., Helena. Evidence (index): two stories, distinct masses, multi-planed roof combining gambrel/gable/shed/hip; entirely square-butt wood shingles originally unpainted; large open semicircular veranda spans north side on round columns; gabled second-floor balcony with elliptical opening centered above; square towers set diagonally at NE/NW corners, pyramidal roofs, engaged shingled corner columns; NE tower taller, circular balcony opening, NW shorter no openings; two-story gambrel mass dominates east; eyebrow dormer over tripartite 9-over-1 windows; south planar gable. Photo: dark shingle, tower left, veranda behind shrubs. Footprint plain rectangle, provisional match; towers/veranda within/from text+photos. Eave 6.7, tower cap 10.2.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at 0 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0298918, 46.5798152) (models/model-anchors.json),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "92001056"; NAME = "Kemna, Herman, House"; GERS = "4c914a5f-25e8-4450-9dac-70df0496e1a3"
ANG = 0; EAVE = 6.7; TOTAL = 10.2
WALL = [0.3, 0.24, 0.18, 1]; ROOF = [0.22, 0.19, 0.16, 1]; ACCENT = [0.18, 0.24, 0.3, 1]; TEXTURE = "clapboard"
ANCHOR = (-112.0298918, 46.5798152)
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
    s = S(); vf = 6.6  # north wall behind veranda/towers
    s.walls(U0+0.6, 5.2, V0, vf, 0, EAVE)                 # central/west block
    s.walls(5.2, U1-0.4, V0, vf, 0, EAVE, sides="NES")    # east gambrel mass
    s.band(U0+0.6, U1-0.4, V0, vf, 0, 0.9, mat="trim", off=0.05)
    s.roof_gable(U0+0.6, 5.2, V0, vf, EAVE, 9.6, axis="v", over=0.4)  # front gable center
    # east gambrel: steep lower slopes + shallow upper gable (axis v)
    for sgn in (-1, 1):
        ue = 6.7 + sgn * 1.85; ub = 6.7 + sgn * 1.05
        s.B.roof_quad("roof", (T(ue, V0-0.3), EAVE), (T(ue, vf+0.3), EAVE),
                      (T(ub, vf+0.3), 8.55), (T(ub, V0-0.3), 8.55))
    s.roof_gable(5.65, 7.75, V0, vf, 8.55, 9.45, axis="v", over=0.1)
    towers = [(7.55, 7.15, 8.55, TOTAL), (-4.65, 7.15, 7.95, 9.55)]  # NE taller, NW shorter
    for cu, cv, top, cap in towers:  # square towers set diagonally
        r = 1.95
        pts = [(cu+r, cv), (cu, cv+r), (cu-r, cv), (cu, cv-r)]
        s.prism(pts, 0, top)
        s.cone(cu, cv, r+0.28, top, cap, mat='roof', seg=4)
    if stage >= 2:
        s.cyl(0.6, vf, 3.55, 0, 0.42, mat="trim", seg=20)       # semicircular veranda deck
        s.cyl(0.6, vf, 3.75, 3.42, 3.72, mat="roof", seg=20)    # veranda roof/entablature
        for k in range(7):
            a = math.radians(15 + k * 25)
            s.column(0.6 + 3.35*math.cos(a), vf + 3.35*math.sin(a), 0.42, 3.42, 0.13)
        front = ((U0+0.6, vf), (5.2, vf))
        s.win(front, 0.52, 1.25, 0.45, 3.15, "door")
        for t in (0.24, 0.8): s.win(front, t, 0.95, 0.9, 3.1)
        s.win(front, 0.52, 1.7, 4.15, 6.35, "arch")  # elliptical balcony opening (arch approx)
        for t in (0.22, 0.82): s.win(front, t, 0.9, 4.2, 6.3)
        s.win(((7.55-1.95, 7.15), (7.55, 7.15+1.95)), 0.5, 1.05, 4.5, 6.6, "disc")  # NE circular
        s.win(((7.55, 7.15+1.95), (7.55+1.95, 7.15)), 0.5, 1.15, 1.1, 3.3)
        east = ((U1-0.4, V0), (U1-0.4, vf))
        for t in (0.32, 0.62): s.win(east, t, 0.95, 0.9, 3.1)
        s.dormer(U1-0.4, 1.2, "E", 6.15, w=2.3, h=1.15, depth=0.85)  # eyebrow dormer
        south = ((5.2, V0), (U0+0.6, V0))
        for t in (0.38, 0.62): s.win(south, t, 0.9, 4.2, 6.3)
        s.win(south, 0.5, 1.1, 0.45, 3.0, "door")
        west = ((U0+0.6, vf), (U0+0.6, V0))
        for t in (0.35, 0.7): s.win(west, t, 0.9, 1.0, 3.1); s.win(west, t, 0.9, 4.2, 6.3)
    if stage >= 3:
        s.rail(((-2.75, vf+3.35), (3.95, vf+3.35)), 0.42, 1.3, n=13)
        s.steps((( -2.9, vf+3.5), (4.1, vf+3.5)), 0.5, w=2.6, top=0.42, n=3)
        for cu, cv, top, cap in towers:  # engaged shingled corner columns
            for du, dv in [(1.95,0),(-1.95,0),(0,1.95),(0,-1.95)]:
                s.column(cu+du, cv+dv, 0, top, 0.17, mat="wall")
        s.chimney(U0+1.15, -1.2, 6.2, 9.3, 0.85, mat="trim")  # west stone chimney
        s.win(((U0+0.6, vf), (5.2, vf)), 0.1, 0.72, 1.7, 2.6, "disc")  # oval stained glass
        s.dormer(U0+0.6, 2.6, "W", 6.3, w=1.5, h=1.0, depth=0.9)      # west shed dormer approx
        s.band(U0+0.6, U1-0.4, V0, vf, 6.45, 6.68, mat="trim", off=0.07)
    if stage >= 4:  # JUDGE largest fix: principal-facade openings - elliptical balcony, tripartite, tower lights
        front = ((U0+0.6, vf+0.06), (5.2, vf+0.06))
        s.win(front, 0.52, 2.3, 4.0, 6.45, "arch")  # elliptical opening, enlarged
        for t in (0.38, 0.52, 0.66): s.win(front, t, 0.72, 0.85, 3.25)  # tripartite under balcony
        s.win(((7.55-1.95, 7.15), (7.55, 7.15+1.95)), 0.5, 1.35, 1.0, 3.4)  # NE tower large square light
        s.win(((-4.65, 7.15+1.95), (-4.65+1.95, 7.15)), 0.5, 1.35, 1.0, 3.4)  # NW tower light
        east = ((U1-0.34, V0), (U1-0.34, vf))
        for t in (0.32, 0.62): s.win(east, t, 0.95, 4.2, 6.3)  # east gambrel upper pair
        s.win(front, 0.9, 0.72, 1.7, 2.6, "disc")  # east oval stained glass
    return s

def write_stage(stage, slug):
    s = build(stage)
    bm.facade_texture = ml.plain_texture(TEXTURE)
    bm.OUT = HERE
    model = {"slug": slug, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF (index evidence)",
             "photoPage": "", "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF,
             "accentColor": ACCENT, "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": "Eave 6.7/central ridge ~9.6/NE tower 10.2 from ceilings+photo; Overture ML 4.73m not an eave, flagged."}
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
