#!/usr/bin/env python3
"""Haight-Bridgwater House, 502 Peosta, Helena. TEXT-ONLY: Photos PDF not-yet-digitized placeholder (index). Evidence: 24ft wide x 42ft deep (7.32x12.80m), wood clapboard, asphalt hipped roof topped with gabled peak, gable-roofed kitchen extension north, enclosed entry 8.5x6ft off-center west on south facade, narrow hipped enclosed back porch in ell north end east elevation with shingled half-walls + ribbons of 1/1 fixed windows, boxed eaves, single metal stovepipe high on kitchen west slope. FOOTPRINT FLAG: polygon L/triangle merges house+garage/yard; evidence form along footprint axes, garage omitted.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at 65.5 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0415897, 46.6024976) (models/model-anchors.json),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "14000080"; NAME = "Haight-Bridgwater House"; GERS = "8f990fb3-1e94-41f3-8054-5dd0283e3ccc"
ANG = 65.5; EAVE = 3.15; TOTAL = 5.55
WALL = [0.8, 0.78, 0.7, 1]; ROOF = [0.32, 0.3, 0.29, 1]; ACCENT = [0.17, 0.21, 0.23, 1]; TEXTURE = "clapboard"
ANCHOR = (-112.0415897, 46.6024976)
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
    s = S(); u0 = U0; u1 = u0 + 12.8; v0 = V0; v1 = v0 + 7.32  # u NNE depth, v WNW width
    s.walls(u0, u1, v0, v1, 0, EAVE)
    s.roof_hip(u0, u1, v0, v1, EAVE, 4.9, inset=2.3, over=0.42)
    s.roof_gable(u0+2.6, u1-1.6, v0+2.15, v1-2.15, 4.25, TOTAL, axis="u", over=0.15)  # gabled peak
    s.walls(u1, U1, v0+1.8, v1, 0, EAVE-0.15, sides="NES")  # kitchen extension north
    s.roof_gable(u1-0.4, U1, v0+1.8, v1, EAVE-0.15, 5.0, axis="u", over=0.35)
    if stage >= 2:
        # enclosed entry off-center west on south facade (u=u0 face)
        s.walls(u0-1.83, u0, v1-2.6, v1, 0, 2.65, sides="SW")
        s.roof_shed_u(u0-1.83, u0, v1-2.6, v1, 2.65, 3.1)
        s.win(((u0-1.83, v1), (u0-1.83, v1-2.6)), 0.5, 1.05, 0.25, 2.35, "door")
        s.win(((u0-1.83, v1), (u0-1.83, v1-2.6)), 0.14, 0.62, 0.95, 2.2)
        s.win(((u0-1.83, v1), (u0-1.83, v1-2.6)), 0.86, 0.62, 0.95, 2.2)
        south = ((u0, v1), (u0, v0))
        s.win(south, 0.82, 0.92, 0.85, 2.55)  # SE tall 1/1
        east = ((u0, v0), (u1, v0)); west = ((u1, v1), (u0, v1))
        for t in (0.3, 0.62): s.win(east, t, 0.92, 0.85, 2.55)
        for t in (0.32, 0.66): s.win(west, t, 0.92, 0.85, 2.55)
        s.win(west, 0.88, 0.62, 1.45, 2.35)  # small bath window
        # enclosed back porch in ell, north end of east elevation
        s.walls(u1-2.6, u1+0.6, v0-1.45, v0, 0, 1.05, sides="NSE")  # shingled half-walls
        s.walls(u1-2.6, u1+0.6, v0-1.45, v0, 1.05, 2.55, sides="NSE")
        s.roof_hip(u1-2.6, u1+0.6, v0-1.45, v0, 2.55, 3.35, inset=0.75, over=0.3)
        porch_e = ((u1-2.6, v0-1.45), (u1+0.6, v0-1.45))
        for t in (0.22, 0.5, 0.78): s.win(porch_e, t, 0.82, 1.2, 2.4)  # ribbon 1/1 fixed
        s.win(((u1-2.6, v0), (u1-2.6, v0-1.45)), 0.5, 0.95, 0.25, 2.3, "door")
        s.steps(((u1-2.6, v0), (u1-2.6, v0-1.45)), 0.5, w=1.5, top=0.42, n=2)
        north = ((U1, v1), (U1, v0+1.8))
        s.win(north, 0.68, 0.92, 0.85, 2.5)   # kitchen window off-center west
        s.win(north, 0.5, 0.62, 3.55, 4.25)   # louvered vent near peak
    if stage >= 3:
        s.band(u0, u1, v0, v1, EAVE-0.3, EAVE, mat="trim", off=0.1)  # boxed eaves
        s.band(u0, u1, v0, v1, 0, 0.42, mat="trim", off=0.05)
        east = ((u0, v0), (u1, v0)); west = ((u1, v1), (u0, v1))
        for seg, sgn in [(east, -1), (west, 1)]:  # shingle awnings at 45deg over windows
            for t in (0.3, 0.62) if sgn < 0 else (0.32, 0.66):
                u = seg[0][0] + (seg[1][0]-seg[0][0])*t; v = seg[0][1]
                s.roof_shed_v(u-0.62, u+0.62, min(v, v+sgn*0.62), max(v, v+sgn*0.62),
                              2.62 if sgn > 0 else 3.18, 3.18 if sgn > 0 else 2.62, over=0.03)
        s.cyl(u1+1.15, v1-0.85, 0.1, 4.15, 5.6, mat="accent", seg=8)  # stovepipe, kitchen west slope
        s.rail(((u0-1.83, v1-2.6), (u0-1.83, v1)), 0.0, 0.02, n=1)
    if stage >= 4:  # JUDGE largest fix: enclosed entry + back-porch ribbon windows (text-only)
        s.win(((u0-1.83, v1), (u0-1.83, v1-2.6)), 0.5, 1.1, 0.25, 2.4, "door")
        for seg in [((u0-1.83, v1-2.6), (u0, v1-2.6)), ((u0, v1), (u0-1.83, v1))]:
            s.win(seg, 0.5, 0.85, 0.95, 2.25)  # entry side pair
        porch_e = ((u1-2.6, v0-1.53), (u1+0.6, v0-1.53))
        for t in (0.22, 0.5, 0.78): s.win(porch_e, t, 0.88, 1.15, 2.45)  # ribbon, proud
        s.win(((u1+0.6, v0-1.45), (u1+0.6, v0)), 0.5, 0.8, 1.2, 2.4)
        south = ((u0-0.06, v1), (u0-0.06, v0))
        s.win(south, 0.82, 0.95, 0.85, 2.6)  # SE tall 1/1 proud
        s.band(u0, u1, v0, v1, 1.02, 1.14, mat="trim", off=0.06)  # porch half-wall cap line
    return s

def write_stage(stage, slug):
    s = build(stage)
    bm.facade_texture = ml.plain_texture(TEXTURE)
    bm.OUT = HERE
    model = {"slug": slug, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF (index evidence)",
             "photoPage": "", "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF,
             "accentColor": ACCENT, "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": "Eave 3.15/gabled peak 5.55 one-story form; Overture ML 4.41m not used as eave, flagged."}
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
