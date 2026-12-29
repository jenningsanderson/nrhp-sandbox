#!/usr/bin/env python3
"""Appleton House No. 13, 2200 Cannon, Helena. Evidence (index): 2.5-story Shingle Style, principal facades south+east, granite foundation/full basement, staggerbutt shingles 2nd/3rd+gables; SW rounded bay, balcony atop corner turret; 3-sided chamfered bays east+west; square 2nd-story dormer above front porch with 3rd-story balcony; three gabled dormers below roof apex; double front doors, art-glass transom, mid-south; engaged porch tucked 9ft under house, roof overhang on two granite columns; three short brick chimneys, west double-stack straddling ridge. Photo: shingle upper, stone ground floor, sweeping roof over porch, corner turret/bay. FOOTPRINT SIMPLIFIED rectangle; bays/porch proud, flagged. South porch eave 4.35, north eave 7.1, ridge 11.3.

REBUILD FROM SCRATCH (tranche B, Lewis & Clark): new bespoke sculpting
script; old pipeline/manual/<ref>.py was read as evidence (docstring)
only, no geometry copied. Evidence below is from the county index
(models/montana/lewis_and_clark/index.yaml) synthesis/photo record.
Stages: 1 massing, 2 openings/features, 3 refinement. Running this
script writes iteration-1/2/3.png (via pipeline/render_gltf_png.py)
and candidate.gltf in this directory. It does NOT touch
models-by-gers/ or index.yaml. No generic generator, no photo textures.
Plan coords x=east, y=north (m); glTF [x, height, -y]. Local frame:
u at -21.8 deg from east, v = u rotated +90 deg. Sculpt origin =
footprint ring vertex-mean = anchor (-112.0694712, 46.6064619) (models/model-anchors.json),
never the NRHP locator point.
"""
import json, math, struct, sys
from pathlib import Path

REF = "82000593"; NAME = "Appleton House No. 13"; GERS = "4be19ac7-b0fa-476a-8d40-9d6b9a27ad06"
ANG = -21.8; EAVE = 7.1; TOTAL = 11.3
WALL = [0.42, 0.34, 0.26, 1]; ROOF = [0.25, 0.22, 0.2, 1]; ACCENT = [0.16, 0.2, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-112.0694712, 46.6064619)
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
            n = max(1, int((u1 - u0) / 1.4))
            for i in range(n):
                a = u0 + (u1 - u0) * i / n; b = u0 + (u1 - u0) * (i + 1) / n
                self.B.roof_quad(mat, (T(a, v0), eave), (T(b, v0), eave), (T(b, vm), ridge), (T(a, vm), ridge))
                self.B.roof_quad(mat, (T(b, v1), eave), (T(a, v1), eave), (T(a, vm), ridge), (T(b, vm), ridge))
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
        n = max(1, int(abs(u1-u0) / 0.9))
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
    s = S(); vf = V0  # south front
    s.walls(U0, U1, V0, V1, 0, EAVE)
    s.band(U0, U1, V0, V1, 0, 2.7, mat="trim", off=0.04)  # granite/stone ground floor
    s.cyl(U0+0.55, vf+0.55, 1.75, 0, 7.7, mat="wall", seg=14)  # SW rounded bay/turret
    for cx, sgn in [(U1, 1), (U0, -1)]:  # chamfered east/west bays
        pts = [(cx, 0.2), (cx+sgn*1.05, 1.1), (cx+sgn*1.05, 3.1), (cx, 4.0)]
        s.prism(pts, 0, 6.4)
    s.roof_gable(U0, U1, V0+1.6, V1, EAVE, TOTAL, axis="u", over=0.45)
    if stage >= 5:  # stage-5 roof rework: sweeping slope meets main eave (pitch change at 2nd/3rd beltline), not 8.6 m burying dormers
        s.roof_shed_v(U0-0.4, U1+0.4, vf-1.5, V0+1.6, 4.35, 7.35)
    else:
        s.roof_shed_v(U0-0.4, U1+0.4, vf-1.5, V0+2.4, 4.35, 8.6)  # sweeping south slope over porch
    if stage >= 2:
        front = ((U0, vf), (U1, vf))
        s.win(front, 0.52, 1.7, 0.55, 3.15, "door")
        s.win(front, 0.52, 1.7, 3.3, 3.95)  # art-glass transom
        s.win(front, 0.82, 2.0, 0.8, 3.2)   # plate glass + transom
        s.win(front, 0.82, 2.0, 3.35, 3.95)
        for cu in (0.2, 4.6): s.column(cu, vf-1.25, 0, 4.35, 0.24, mat="trim")  # granite
        s.box(U0, U1, vf-1.5, vf+0.4, 0, 0.5, mat="trim")  # porch deck
        s.steps(front, 0.52, w=2.2, top=0.55, n=3)
        for t in (0.25, 0.52, 0.8):
            s.win(front, t, 0.95, 4.6, 6.7)
        east = ((U1, V0), (U1, V1)); west = ((U0, V1), (U0, V0))
        for seg in (east, west):
            for t in (0.3, 0.55, 0.82):
                s.win(seg, t, 0.9, 1.0, 3.1); s.win(seg, t, 0.9, 4.4, 6.6)
        if stage < 5:  # stage 5 replaces (not duplicates) all dormers below
            s.dormer(1.1, vf+0.9, "S", 5.1, w=1.7, h=1.9, depth=1.5)  # square porch dormer
            for cu in (-2.2, 1.1, 4.4):  # three gabled dormers below apex, south slope
                s.dormer(cu, 2.1, "S", 8.15, w=1.05, h=1.55, depth=1.25)
        rear = ((U1, V1), (U0, V1))
        for t in (0.3, 0.62): s.win(rear, t, 0.9, 4.4, 6.6)
        s.win(rear, 0.46, 1.1, 0.55, 3.0, "door")
    if stage >= 3:
        s.cyl(U0+0.55, vf+0.55, 1.85, 7.7, 7.88, mat="trim", seg=14)  # turret balcony deck
        s.rail(((U0-1.2, vf-1.15), (U0+2.3, vf-1.15)), 7.88, 8.8, n=11)
        if stage < 5:
            s.box(0.05, 2.15, vf-0.15, vf+0.95, 7.0, 7.18, mat="trim")  # dormer balcony
            s.rail(((0.05, vf-0.15), (2.15, vf-0.15)), 7.18, 8.05)
        s.band(U0, U1, V0, V1, 3.55, 3.78, mat="trim", off=0.07)  # beltlines
        s.band(U0, U1, V0, V1, 6.85, 7.08, mat="trim", off=0.07)
        if stage < 5:
            s.chimney(U0+1.0, 4.4, 9.2, 11.75, 0.85); s.chimney(U0+1.95, 4.4, 9.2, 11.75, 0.85)
            s.chimney(3.4, 4.4, 9.6, 11.9, 0.8); s.chimney(5.3, 5.6, 8.4, 10.9, 0.75)
        s.roof_shed_v(2.6, 5.4, V1, V1+1.5, 3.6, 3.0)  # rear north porch
        for cu in (2.8, 5.2): s.column(cu, V1+1.35, 0, 3.0, 0.1)
    if stage == 4:  # JUDGE largest fix: 3 gabled dormers were buried north of ridge; re-place proud on south slope
        for cu in (-2.2, 1.1, 4.4):
            s.dormer(cu, -1.7, "S", 7.35, w=1.25, h=1.8, depth=1.5)
        s.dormer(1.1, -3.1, "S", 5.0, w=1.9, h=2.0, depth=1.6)  # square porch dormer, proud
        for t in (0.25, 0.52, 0.8):  # south 2nd-story windows under sweeping roof, proud of wall
            s.win(((U0, vf-0.06), (U1, vf-0.06)), t, 0.95, 4.6, 6.7)
    if stage >= 5:  # FIX LOOP stage 5 (JUDGE held: dormers buried, chimneys oversized/tall)
        # Three gabled dormers just below apex: front face downslope with sill at
        # main-roof surface (roof h~8.8 at v=-1.35), cheeks running upslope to
        # near ridge (v~2.0); tall 4'1"x6' windows fully proud of the slope.
        for cu in (-2.2, 1.1, 4.4):
            s.dormer(cu, -1.35, "S", 8.45, w=1.15, h=1.7, depth=2.7)
        # Square 2nd-story porch dormer projecting through sweeping slope,
        # sill at shed-roof surface at its front face, balcony atop it.
        s.dormer(1.1, -4.7, "S", 5.6, w=1.7, h=1.65, depth=2.0)
        s.box(0.15, 2.05, -4.8, -3.9, 7.25, 7.4, mat="trim")  # balcony atop square dormer
        s.rail(((0.15, -4.8), (2.05, -4.8)), 7.4, 8.2)
        # Three SHORT brick chimneys: west double-stack straddling ridge
        # (v~2.0), two single stacks; brick tops only ~0.25 m over local roof,
        # thin cylindrical metal extensions above (nomination wording).
        for cu, cv, top in [(U0+1.0, 2.0, 11.55), (U0+1.62, 2.0, 11.55),
                            (3.4, 2.0, 11.55), (5.3, 3.8, 10.55)]:
            s.box(cu-0.27, cu+0.27, cv-0.27, cv+0.27, top-1.5, top, mat="roof")
            s.box(cu-0.33, cu+0.33, cv-0.33, cv+0.33, top-0.1, top, mat="trim")
            s.column(cu, cv, top, top+0.42, 0.085, mat="accent")
        for t in (0.25, 0.52, 0.8):  # south 2nd-story windows proud, once only
            s.win(((U0, vf-0.06), (U1, vf-0.06)), t, 0.95, 4.6, 6.7)
    return s

def write_stage(stage, slug):
    s = build(stage)
    bm.facade_texture = ml.plain_texture(TEXTURE)
    bm.OUT = HERE
    model = {"slug": slug, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF (index evidence)",
             "photoPage": "", "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF,
             "accentColor": ACCENT, "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": "Porch eave 4.35/north eave 7.1/ridge 11.3 by stories+photo; Overture 6.02m is neither, flagged."}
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
