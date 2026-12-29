#!/usr/bin/env python3
"""Reusable sculpting components for handbuilt NRHP models.

NOT a procedural generator. This module contains only geometry, frame,
material, render and write primitives extracted verbatim (arithmetic and
geometry order preserved) from the Lewis & Clark bespoke sculpt.py scripts.
It makes no massing, bay, roof-form, height or feature decisions: every
building's sculpt.py remains the individual handbuilt specification, written
from its nomination text/photos, and calls these components with explicit
dimensions. If a detail is not in the building script, it is not modelled.

Components:
  Frame / install_panelization  local u/v frame, walls/caps/roofs/openings
  UVSculptor                    u/v sculptor over manual_lib.Builder
  FaceSculptor                  face-based sculptor (walls/roofs/openings)
  RectHelpers                   rectangle-plan helpers bound to a Builder
  polygon_walls/cap/onion_dome  polygon-plan primitives
  footprint_*                   Overture footprint -> local metres
  ModelSpec/write_model         materials + glTF write + extras
  cli_main/run_*_stages         stage render/write drivers
Plan coords x=east, y=north (m, sculpt-origin); glTF [x, height, -y].
No photo textures.
"""
import argparse, json, math, struct, subprocess, sys
from dataclasses import dataclass
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent / "manual"))
import build_nrhp_models as bm
import manual_lib as ml
from manual_lib import Builder, plain_texture, P

__all__ = ["Builder", "plain_texture", "P", "Frame", "install_panelization",
           "UVSculptor", "FaceSculptor", "RectHelpers", "rect_helpers",
           "polygon_walls", "polygon_cap", "rect_pts", "onion_dome",
           "footprint_anchor", "footprint_cached_or_anchor", "uv_transform",
           "ModelSpec", "write_model", "cli_main", "run_frame_stages",
           "run_uv_stages", "run_rect_stages", "face_transform", "face_e", "face_w", "face_n",
           "face_s"]

# ---------------------------------------------------------------- footprint
def footprint_anchor(repo, gers, anchor=None):
    """Overture footprint ring (m, x=east/y=north) about the sculpt origin:
    WKB + anchor from models/model-anchors.json (in-repo, reproducible)."""
    e = json.loads((repo / "models/model-anchors.json").read_text())["anchors"][gers]
    raw = bytes.fromhex(e["footprintWkbHex"]); n = struct.unpack_from("<I", raw, 9)[0]
    ll = [struct.unpack_from("<dd", raw, 13 + i * 16) for i in range(n)][:-1]
    lon0, lat0 = e["lon"], e["lat"]
    if anchor is not None:
        assert abs(lon0 - anchor[0]) < 1e-9 and abs(lat0 - anchor[1]) < 1e-9
    return [[(lon - lon0) * 111320 * math.cos(math.radians(lat0)), (lat - lat0) * 110540]
            for lon, lat in ll]

def footprint_cached_or_anchor(root, gers):
    """manual_lib.footprint (Overture cache) if present, else the anchor
    registry WKB; either way re-rooted at the ring vertex-mean anchor."""
    try:
        pts, _b = ml.footprint(gers)
        pts = [[float(x), float(y)] for x, y in pts]
        n = len(pts)
        mx = (sum(p[0] for p in pts) + pts[0][0]) / (n + 1)
        my = (sum(p[1] for p in pts) + pts[0][1]) / (n + 1)
        return [[p[0] - mx, p[1] - my] for p in pts]
    except Exception:
        anchors = json.loads((root / "models/model-anchors.json").read_text())["anchors"]
        e = anchors[gers]; raw = bytes.fromhex(e["footprintWkbHex"])
        en = "<" if raw[0] == 1 else ">"
        nr = struct.unpack_from(en + "I", raw, 5)[0]; off = 9; ring = []
        for _ in range(nr):
            n = struct.unpack_from(en + "I", raw, off)[0]; off += 4
            ring = [struct.unpack_from(en + "dd", raw, off + i * 16) for i in range(n)]
            off += n * 16
        ring = ring[:-1]; lon0, lat0 = e["lon"], e["lat"]
        kx = 111320 * math.cos(math.radians(lat0))
        pts = [[(lon - lon0) * kx, (lat - lat0) * 110540] for lon, lat in ring]
    return pts

def uv_transform(angle_deg):
    """Return (T, theta): T(u, v) -> plan [x, y], u at angle_deg from east."""
    th = math.radians(angle_deg); U = (math.cos(th), math.sin(th)); V = (-math.sin(th), math.cos(th))
    def T(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
    return T, th

# ------------------------------------------------------------------- frame
class Frame:
    """Bespoke local frame: u along principal facade, v inward/depth (m)."""
    def __init__(s, ox, oy, deg, panel=None):
        # panel=None: plain planes. panel=[enabled, max_panel_m]: panelized
        # planes when enabled (renderer sorting / bay-rhythm read).
        s.o = (ox, oy); s.deg = deg; s.panel = panel; a = math.radians(deg)
        s.eu = (math.cos(a), math.sin(a)); s.ev = (-math.sin(a), math.cos(a))
    def T(s, u, v): return [s.o[0]+u*s.eu[0]+v*s.ev[0], s.o[1]+u*s.eu[1]+v*s.ev[1]]
    def seg(s, u0, v0, u1, v1): return (s.T(u0, v0), s.T(u1, v1))
    def walls(s, B, u0, u1, v0, v1, h, mat="wall", h0=0.0):
        for a, b in [s.seg(u0, v0, u1, v0), s.seg(u1, v0, u1, v1),
                     s.seg(u1, v1, u0, v1), s.seg(u0, v1, u0, v0)]:
            B.wall(a, b, h, mat, h0, 0)
    def cap(s, B, u0, u1, v0, v1, h, mat="roof"):
        if s.panel is None:
            a, b, c, d = s.T(u0, v0), s.T(u1, v0), s.T(u1, v1), s.T(u0, v1)
            B.g.quad(mat, P(a, h), P(b, h), P(c, h), P(d, h), u=3, v=2, normal=[0, 1, 0])
            return
        nu = max(1, math.ceil(abs(u1-u0)/s.panel[1])) if s.panel[0] else 1
        nv = max(1, math.ceil(abs(v1-v0)/s.panel[1])) if s.panel[0] else 1
        for i in range(nu):
            for j in range(nv):
                a = s.T(u0+(u1-u0)*i/nu, v0+(v1-v0)*j/nv)
                b = s.T(u0+(u1-u0)*(i+1)/nu, v0+(v1-v0)*j/nv)
                c = s.T(u0+(u1-u0)*(i+1)/nu, v0+(v1-v0)*(j+1)/nv)
                d = s.T(u0+(u1-u0)*i/nu, v0+(v1-v0)*(j+1)/nv)
                B.g.quad(mat, P(a, h), P(b, h), P(c, h), P(d, h), u=3, v=2, normal=[0, 1, 0])
    def slab(s, B, u0, u1, v0, v1, h0, h1, mat="wall"):
        s.walls(B, u0, u1, v0, v1, h1, mat, h0); s.cap(B, u0, u1, v0, v1, h1, mat)
    def tri(s, B, p1, p2, p3, mat="wall"):
        def pt(p): return P(s.T(p[0], p[1]), p[2])
        if s.panel is None or not s.panel[0]:
            B.g.triangle(mat, pt(p1), pt(p2), pt(p3)); return
        n = max(1, math.ceil(max(math.dist(p1, p2), math.dist(p2, p3),
                                 math.dist(p3, p1))/s.panel[1]))
        def mix(i, j):  # barycentric grid point, i+j<=n
            k = n-i-j
            return pt(tuple((p1[q]*k+p2[q]*i+p3[q]*j)/n for q in range(3)))
        for i in range(n):
            for j in range(n-i):
                B.g.triangle(mat, mix(i, j), mix(i+1, j), mix(i, j+1))
                if i+j < n-1:
                    B.g.triangle(mat, mix(i+1, j), mix(i+1, j+1), mix(i, j+1))
    def quad3(s, B, pts, mat="roof"):
        if s.panel is None or not s.panel[0]:
            B.g.quad(mat, *[P(s.T(u, v), h) for u, v, h in pts], u=3, v=2); return
        nu = max(1, math.ceil(max(math.dist(pts[0], pts[1]),
                                  math.dist(pts[3], pts[2]))/s.panel[1]))
        nv = max(1, math.ceil(max(math.dist(pts[1], pts[2]),
                                  math.dist(pts[0], pts[3]))/s.panel[1]))
        def mix(i, j):
            a, b = i/nu, j/nv
            return P(s.T(*[pts[0][q]*(1-a)*(1-b)+pts[1][q]*a*(1-b)
                           + pts[2][q]*a*b+pts[3][q]*(1-a)*b for q in (0, 1)]),
                     pts[0][2]*(1-a)*(1-b)+pts[1][2]*a*(1-b)
                     + pts[2][2]*a*b+pts[3][2]*(1-a)*b)
        for i in range(nu):
            for j in range(nv):
                B.g.quad(mat, mix(i, j), mix(i+1, j), mix(i+1, j+1), mix(i, j+1),
                         u=3, v=2)
    def gable(s, B, u0, u1, v0, v1, eave, ridge, axis="u", mat="roof", gmat="wall", over=0.3):
        if axis == "u":  # ridge along u, gable faces at u ends
            vm = (v0+v1)/2
            s.quad3(B, [(u0-over, v0-over, eave), (u1+over, v0-over, eave),
                        (u1+over, vm, ridge), (u0-over, vm, ridge)], mat)
            s.quad3(B, [(u1+over, v1+over, eave), (u0-over, v1+over, eave),
                        (u0-over, vm, ridge), (u1+over, vm, ridge)], mat)
            s.tri(B, (u0, v0, eave), (u0, v1, eave), (u0, vm, ridge), gmat)
            s.tri(B, (u1, v1, eave), (u1, v0, eave), (u1, vm, ridge), gmat)
        else:  # ridge along v, gable faces at v ends
            um = (u0+u1)/2
            s.quad3(B, [(u1+over, v0-over, eave), (u1+over, v1+over, eave),
                        (um, v1+over, ridge), (um, v0-over, ridge)], mat)
            s.quad3(B, [(u0-over, v1+over, eave), (u0-over, v0-over, eave),
                        (um, v0-over, ridge), (um, v1+over, ridge)], mat)
            s.tri(B, (u0, v0, eave), (u1, v0, eave), (um, v0, ridge), gmat)
            s.tri(B, (u1, v1, eave), (u0, v1, eave), (um, v1, ridge), gmat)
    def hip(s, B, u0, u1, v0, v1, eave, top, inset, mat="roof", over=0.25):
        u0, u1, v0, v1 = u0-over, u1+over, v0-over, v1+over
        if (u1-u0) >= (v1-v0):
            vm = (v0+v1)/2; a, b = u0+inset, u1-inset
            s.quad3(B, [(u0, v0, eave), (u1, v0, eave), (b, vm, top), (a, vm, top)], mat)
            s.quad3(B, [(u1, v1, eave), (u0, v1, eave), (a, vm, top), (b, vm, top)], mat)
            s.tri(B, (u1, v0, eave), (u1, v1, eave), (b, vm, top), mat)
            s.tri(B, (u0, v1, eave), (u0, v0, eave), (a, vm, top), mat)
        else:
            um = (u0+u1)/2; a, b = v0+inset, v1-inset
            s.quad3(B, [(u1, v0, eave), (u1, v1, eave), (um, b, top), (um, a, top)], mat)
            s.quad3(B, [(u0, v1, eave), (u0, v0, eave), (um, a, top), (um, b, top)], mat)
            s.tri(B, (u0, v1, eave), (u1, v1, eave), (um, b, top), mat)
            s.tri(B, (u1, v0, eave), (u0, v0, eave), (um, a, top), mat)
    def shed(s, B, u0, u1, v0, v1, h0, h1, mat="roof", over=0.25):
        s.quad3(B, [(u0-over, v0-over, h0), (u1+over, v0-over, h0),
                    (u1+over, v1+over, h1), (u0-over, v1+over, h1)], mat)
    def box_at(s, B, u, v, w, d, h0, h1, mat="trim"):
        x, y = s.T(u, v)
        B.g.box(mat, [x, (h0+h1)/2, -y], [w, h1-h0, d], yaw=-math.radians(s.deg))
    def col(s, B, u, v, h0, h1, r=0.14, mat="trim", square=False):
        x, y = s.T(u, v); B.column(x, y, h0, h1, r, mat, square)
    def chimney(s, B, u, v, h0, h1, w=0.8, mat="accent"):
        s.box_at(B, u, v, w, w, h0, h1, mat)
        s.box_at(B, u, v, w+0.18, w+0.18, h1-0.14, h1, "trim")
    def band(s, B, u0, u1, v0, v1, h0, h1, mat="trim", off=0.06):
        for a, b in [s.seg(u0, v0, u1, v0), s.seg(u1, v0, u1, v1),
                     s.seg(u1, v1, u0, v1), s.seg(u0, v1, u0, v0)]:
            B.strip(a, b, h0, h1, mat, off)

def install_panelization(builder_cls, panel):
    """Panelize Builder.wall/poly large planes when panel[0] is enabled.
    Painter/centroid-sorted renderers mis-sort single-quad walls/roofs;
    panels also read as bay rhythm / coursing. Geometry order preserved
    from the Lewis & Clark round-6 scripts that introduced it."""
    _orig_wall, _orig_poly = builder_cls.wall, builder_cls.poly
    def _panel_wall(self, a, b, h, mat="wall", h0=0.0, off=0.0):
        if not panel[0]: return _orig_wall(self, a, b, h, mat, h0, off)
        off = off*1.8+0.03 if off else off
        L = math.hypot(b[0]-a[0], b[1]-a[1])
        n = max(1, math.ceil(L/panel[1])); m = max(1, math.ceil(abs(h-h0)/panel[1]))
        for i in range(n):
            aa = [a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n]
            bb = [a[0]+(b[0]-a[0])*(i+1)/n, a[1]+(b[1]-a[1])*(i+1)/n]
            for j in range(m):
                _orig_wall(self, aa, bb, h0+(h-h0)*(j+1)/m, mat, h0+(h-h0)*j/m, off)
    builder_cls.wall = _panel_wall
    def _panel_poly(self, a, b, t, width, outline, mat, off=0.07):
        if not panel[0]:
            return _orig_poly(self, a, b, t, width, outline, mat, off)
        off = off*2.2+0.04
        if width <= panel[1] or len(outline) != 4:
            return _orig_poly(self, a, b, t, width, outline, mat, off)
        L = math.hypot(b[0]-a[0], b[1]-a[1]) or 1; k = math.ceil(width/panel[1])
        for i in range(k):
            _orig_poly(self, a, b, t+((i+0.5)/k-0.5)*width/L, width/k, outline, mat, off)
    builder_cls.poly = _panel_poly
    return panel

# --------------------------------------------------------------- UV sculptor
class UVSculptor:
    """Bespoke sculptor helpers over manual_lib.Builder (primitives only;
    every mass/opening decision is hand-specified in build() below)."""
    def __init__(self, pts, transform, yaw=0.0, gable_panel_step=None,
                 shed_v_step=1.8):
        self.B = ml.Builder(pts); self.T = transform; self.yaw = yaw
        self.gable_panel_step = gable_panel_step; self.shed_v_step = shed_v_step
    def seg(self, p, q, h0, h1, mat="wall", off=0.0):
        self.B.wall(self.T(*p), self.T(*q), h1, mat, h0, off)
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
                self.B.strip(self.T(*a), self.T(*b), h0, h1, mat, off)
    def win(self, seg, t, w, h0, h1, kind="rect", mat="accent"):
        a, b = self.T(*seg[0]), self.T(*seg[1])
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
            if self.gable_panel_step:
                n = max(1, int((u1 - u0) / self.gable_panel_step))
                for i in range(n):
                    a = u0 + (u1 - u0) * i / n; b = u0 + (u1 - u0) * (i + 1) / n
                    self.B.roof_quad(mat, (self.T(a, v0), eave), (self.T(b, v0), eave), (self.T(b, vm), ridge), (self.T(a, vm), ridge))
                    self.B.roof_quad(mat, (self.T(b, v1), eave), (self.T(a, v1), eave), (self.T(a, vm), ridge), (self.T(b, vm), ridge))
            else:
                self.B.roof_quad(mat, (self.T(u0, v0), eave), (self.T(u1, v0), eave), (self.T(u1, vm), ridge), (self.T(u0, vm), ridge))
                self.B.roof_quad(mat, (self.T(u1, v1), eave), (self.T(u0, v1), eave), (self.T(u0, vm), ridge), (self.T(u1, vm), ridge))
            for u in (u0 + over, u1 - over):
                self.B.g.triangle(gable, P(self.T(u, v0 + over), eave), P(self.T(u, v1 - over), eave), P(self.T(u, vm), ridge))
        else:
            um = (u0 + u1) / 2
            self.B.roof_quad(mat, (self.T(u1, v0), eave), (self.T(u1, v1), eave), (self.T(um, v1), ridge), (self.T(um, v0), ridge))
            self.B.roof_quad(mat, (self.T(u0, v1), eave), (self.T(u0, v0), eave), (self.T(um, v0), ridge), (self.T(um, v1), ridge))
            for v in (v0 + over, v1 - over):
                self.B.g.triangle(gable, P(self.T(u0 + over, v), eave), P(self.T(u1 - over, v), eave), P(self.T(um, v), ridge))
    def roof_hip(self, u0, u1, v0, v1, eave, ridge, inset, over=0.3, mat="roof"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1 - u0) >= (v1 - v0):
            vm = (v0 + v1) / 2; a, b = u0 + inset, u1 - inset
            self.B.roof_quad(mat, (self.T(u0, v0), eave), (self.T(u1, v0), eave), (self.T(b, vm), ridge), (self.T(a, vm), ridge))
            self.B.roof_quad(mat, (self.T(u1, v1), eave), (self.T(u0, v1), eave), (self.T(a, vm), ridge), (self.T(b, vm), ridge))
            self.B.g.triangle(mat, P(self.T(u1, v0), eave), P(self.T(u1, v1), eave), P(self.T(b, vm), ridge))
            self.B.g.triangle(mat, P(self.T(u0, v1), eave), P(self.T(u0, v0), eave), P(self.T(a, vm), ridge))
        else:
            um = (u0 + u1) / 2; a, b = v0 + inset, v1 - inset
            self.B.roof_quad(mat, (self.T(u1, v0), eave), (self.T(u1, v1), eave), (self.T(um, b), ridge), (self.T(um, a), ridge))
            self.B.roof_quad(mat, (self.T(u0, v1), eave), (self.T(u0, v0), eave), (self.T(um, a), ridge), (self.T(um, b), ridge))
            self.B.g.triangle(mat, P(self.T(u0, v1), eave), P(self.T(u1, v1), eave), P(self.T(um, b), ridge))
            self.B.g.triangle(mat, P(self.T(u1, v0), eave), P(self.T(u0, v0), eave), P(self.T(um, a), ridge))
    def roof_shed_v(self, u0, u1, v0, v1, h_v0, h_v1, over=0.25, mat="roof"):
        n = max(1, int(abs(u1-u0) / self.shed_v_step))
        for i in range(n):
            a = u0 + (u1-u0)*i/n; b = u0 + (u1-u0)*(i+1)/n
            self.B.roof_quad(mat, (self.T(a-over, v0-over), h_v0), (self.T(b+over, v0-over), h_v0),
                             (self.T(b+over, v1+over), h_v1), (self.T(a-over, v1+over), h_v1))
        for u in (u0, u1):
            self.B.g.triangle("wall", P(self.T(u, v0), h_v0), P(self.T(u, v1), h_v1), P(self.T(u, v1), h_v0))
    def roof_shed_u(self, u0, u1, v0, v1, h_u0, h_u1, over=0.25, mat="roof"):
        n = max(1, int(abs(v1-v0) / 1.8))
        for i in range(n):
            a = v0 + (v1-v0)*i/n; b = v0 + (v1-v0)*(i+1)/n
            self.B.roof_quad(mat, (self.T(u0-over, b+over), h_u0), (self.T(u0-over, a-over), h_u0),
                             (self.T(u1+over, a-over), h_u1), (self.T(u1+over, b+over), h_u1))
        for v in (v0, v1):
            self.B.g.triangle("wall", P(self.T(u0, v), h_u0), P(self.T(u1, v), h_u1), P(self.T(u1, v), h_u0))
    def pyramid(self, cu, cv, hu, hv, eave, top, mat="roof"):
        c = [(cu - hu, cv - hv), (cu + hu, cv - hv), (cu + hu, cv + hv), (cu - hu, cv + hv)]
        for i in range(4):
            self.B.g.triangle(mat, P(self.T(*c[i]), eave), P(self.T(*c[(i + 1) % 4]), eave), P(self.T(cu, cv), top))
    def cone(self, u, v, r, h0, h1, mat="roof", seg=8):
        x, y = self.T(u, v); self.B.g.cone(mat, [x, h0, -y], r, h1 - h0, segments=seg)
    def cyl(self, u, v, r, h0, h1, mat="wall", seg=12):
        x, y = self.T(u, v); self.B.g.cylinder(mat, [x, h0, -y], r, h1 - h0, segments=seg)
    def box(self, u0, u1, v0, v1, h0, h1, mat="trim"):
        x, y = self.T((u0 + u1) / 2, (v0 + v1) / 2)
        self.B.g.box(mat, [x, (h0 + h1) / 2, -y], [abs(u1 - u0), h1 - h0, abs(v1 - v0)], yaw=-self.yaw)
    def prism(self, pts, h0, h1, mat="wall", cap=None):
        for i in range(len(pts)):
            self.seg(pts[i], pts[(i + 1) % len(pts)], h0, h1, mat)
        if cap:
            cu = sum(p[0] for p in pts) / len(pts); cv = sum(p[1] for p in pts) / len(pts)
            for i in range(len(pts)):
                self.B.g.triangle(cap, P(self.T(cu, cv), h1), P(self.T(*pts[i]), h1),
                                  P(self.T(*pts[(i + 1) % len(pts)]), h1))
    def chimney(self, u, v, h0, h1, w=0.7, mat="wall"):
        self.box(u - w / 2, u + w / 2, v - w / 2, v + w / 2, h0, h1, mat)
        self.box(u - w / 2 - 0.09, u + w / 2 + 0.09, v - w / 2 - 0.09, v + w / 2 + 0.09, h1 - 0.14, h1, "trim")
    def column(self, u, v, h0, h1, r=0.11, mat="trim"):
        x, y = self.T(u, v); self.B.column(x, y, h0, h1, r, mat)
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
        self.B.steps(self.T(*seg[0]), self.T(*seg[1]), t, w, top, n)
    def rail(self, seg, h0, h1, n=9):
        a, b = seg
        self.B.poly(self.T(*a), self.T(*b), 0.5, math.hypot(b[0] - a[0], b[1] - a[1]),
                    [(-.5, h1 - .07), (.5, h1 - .07), (.5, h1), (-.5, h1)], "trim", 0.05)
        for i in range(n):
            t = (i + 0.5) / n
            self.B.poly(self.T(*a), self.T(*b), t, 0.06, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.05)
    def brackets(self, seg, h, n=8):
        a, b = seg
        for i in range(n):
            t = (i + 0.5) / n; u = a[0] + (b[0] - a[0]) * t; v = a[1] + (b[1] - a[1]) * t
            self.box(u - 0.09, u + 0.09, v - 0.09, v + 0.09, h - 0.42, h, "trim")

# ------------------------------------------------------------- face sculptor
def face_transform(phi=0, off=(0, 0)):
    """Return (T, P3) for a face-frame: T(u,v)->plan, P3(u,v,h)->glTF."""
    def T(u, v):
        c,s=math.cos(math.radians(phi)),math.sin(math.radians(phi))
        return [off[0]+u*c-v*s, off[1]+u*s+v*c]
    def P3(u, v, h):
        x,y=T(u,v); return [x,h,-y]
    return T, P3

def face_e(u, v0, v1): return ((u, v0), (u, v1), (1, 0))
def face_w(u, v0, v1): return ((u, v1), (u, v0), (-1, 0))
def face_n(u0, u1, v): return ((u1, v), (u0, v), (0, 1))
def face_s(u0, u1, v): return ((u0, v), (u1, v), (0, -1))

class FaceSculptor:
    def __init__(self, stage, footprint, phi=0, off=(0, 0)):
        self.stage=stage; self.phi=phi; self.off=off
        self.B=Builder(footprint); self.g=self.B.g
    def T(self, u, v):
        c,s=math.cos(math.radians(self.phi)),math.sin(math.radians(self.phi))
        return [self.off[0]+u*c-v*s, self.off[1]+u*s+v*c]
    def P3(self, u, v, h):
        x,y=self.T(u,v); return [x,h,-y]
    fE=staticmethod(face_e); fW=staticmethod(face_w)
    fN=staticmethod(face_n); fS=staticmethod(face_s)
    def quad(self,mat,pts):  # pts: [(u,v,h)]*4
        p=[self.P3(*q) for q in pts]; self.g.quad(mat,p[0],p[1],p[2],p[3],u=3,v=2)
    def tri(self,mat,pts):
        p=[self.P3(*q) for q in pts]; self.g.triangle(mat,p[0],p[1],p[2])
    def wall(self,face,h0,h1,mat="wall",off=0.0):
        (a,b,o)=face
        self.quad(mat,[(a[0]+o[0]*off,a[1]+o[1]*off,h0),(b[0]+o[0]*off,b[1]+o[1]*off,h0),
                       (b[0]+o[0]*off,b[1]+o[1]*off,h1),(a[0]+o[0]*off,a[1]+o[1]*off,h1)])
    def box(self,u0,u1,v0,v1,h0,h1,mat="wall"):
        for f in (self.fE(u1,v0,v1),self.fW(u0,v0,v1),self.fN(u0,u1,v1),self.fS(u0,u1,v0)): self.wall(f,h0,h1,mat)
        self.quad(mat,[(u0,v0,h1),(u1,v0,h1),(u1,v1,h1),(u0,v1,h1)])
    def roof(self,u0,u1,v0,v1,eave,roof,over=0.28):
        kind=roof[0]; top=roof[1] if len(roof)>1 else eave
        a,b,c,d=u0-over,u1+over,v0-over,v1+over
        if kind=="flat":
            self.quad("roof",[(a,c,eave),(b,c,eave),(b,d,eave),(a,d,eave)])
            for f in (self.fE(u1,v0,v1),self.fW(u0,v0,v1),self.fN(u0,u1,v1),self.fS(u0,u1,v0)):
                self.wall(f,eave,eave+0.32,"wall",off=0.02)
        elif kind=="hip":
            inset=roof[2] if len(roof)>2 else min(b-a,d-c)/2*0.85
            if (b-a)>=(d-c):
                vm=(c+d)/2; r0,r1=a+inset,b-inset
                self.quad("roof",[(a,c,eave),(b,c,eave),(r1,vm,top),(r0,vm,top)])
                self.quad("roof",[(b,d,eave),(a,d,eave),(r0,vm,top),(r1,vm,top)])
                self.tri("roof",[(b,c,eave),(b,d,eave),(r1,vm,top)])
                self.tri("roof",[(a,d,eave),(a,c,eave),(r0,vm,top)])
            else:
                um=(a+b)/2; r0,r1=c+inset,d-inset
                self.quad("roof",[(b,c,eave),(b,d,eave),(um,r1,top),(um,r0,top)])
                self.quad("roof",[(a,d,eave),(a,c,eave),(um,r0,top),(um,r1,top)])
                self.tri("roof",[(a,d,eave),(b,d,eave),(um,r1,top)])
                self.tri("roof",[(b,c,eave),(a,c,eave),(um,r0,top)])
        elif kind in ("gable_u","gable_v"):
            if kind=="gable_u":  # ridge along u, gables at u ends
                vm=(c+d)/2
                self.quad("roof",[(a,c,eave),(b,c,eave),(b,vm,top),(a,vm,top)])
                self.quad("roof",[(b,d,eave),(a,d,eave),(a,vm,top),(b,vm,top)])
                self.tri("wall",[(u0,v0,eave),(u0,v1,eave),(u0,(v0+v1)/2,top)])
                self.tri("wall",[(u1,v1,eave),(u1,v0,eave),(u1,(v0+v1)/2,top)])
            else:
                um=(a+b)/2
                self.quad("roof",[(b,c,eave),(b,d,eave),(um,d,top),(um,c,top)])
                self.quad("roof",[(a,d,eave),(a,c,eave),(um,c,top),(um,d,top)])
                self.tri("wall",[(u0,v0,eave),(u1,v0,eave),((u0+u1)/2,v0,top)])
                self.tri("wall",[(u1,v1,eave),(u0,v1,eave),((u0+u1)/2,v1,top)])
        elif kind=="mansard":
            inset=roof[2] if len(roof)>2 else 1.1
            mid=(eave+top)/2; mi=inset*0.42
            for (h0,i0,h1,i1) in [(eave,0.0,mid,mi),(mid,mi,top,inset)]:
                A=[(u0+i0,v0+i0),(u1-i0,v0+i0),(u1-i0,v1-i0),(u0+i0,v1-i0)]
                B=[(u0+i1,v0+i1),(u1-i1,v0+i1),(u1-i1,v1-i1),(u0+i1,v1-i1)]
                for k in range(4):
                    self.quad("roof",[(A[k][0],A[k][1],h0),(A[(k+1)%4][0],A[(k+1)%4][1],h0),
                                      (B[(k+1)%4][0],B[(k+1)%4][1],h1),(B[k][0],B[k][1],h1)])
            self.box(u0+inset,u1-inset,v0+inset,v1-inset,top-0.07,top,"roof")
        elif kind=="pyramid":
            um,vm=(a+b)/2,(c+d)/2
            for q in [[(a,c,eave),(b,c,eave),(um,vm,top)],[(b,c,eave),(b,d,eave),(um,vm,top)],
                      [(b,d,eave),(a,d,eave),(um,vm,top)],[(a,d,eave),(a,c,eave),(um,vm,top)]]:
                self.tri("roof",q)
    def block(self,u0,u1,v0,v1,eave,roof=None,mat="wall",base=0.0,over=0.28):
        for f in (self.fE(u1,v0,v1),self.fW(u0,v0,v1),self.fN(u0,u1,v1),self.fS(u0,u1,v0)):
            self.wall(f,base,eave,mat)
        if roof: self.roof(u0,u1,v0,v1,eave,roof,over=over)
    def poly_block(self,pts,eave,roof_top=None,mat="wall",base=0.0):
        # pts uv polygon; walls + flat/hipped-to-centroid cap
        n=len(pts)
        for i in range(n):
            a,b=pts[i],pts[(i+1)%n]
            cx=sum(p[0] for p in pts)/n; cy=sum(p[1] for p in pts)/n
            mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
            o=(my-cy,-(mx-cx)); L=math.hypot(*o) or 1; o=(o[0]/L,o[1]/L)
            if (mx-cx)*o[0]+(my-cy)*o[1]<0: o=(-o[0],-o[1])
            self.wall((a,b,o),base,eave,mat)
        if roof_top is not None:
            cx=sum(p[0] for p in pts)/n; cy=sum(p[1] for p in pts)/n
            for i in range(n):
                a,b=pts[i],pts[(i+1)%n]
                self.tri("roof",[(a[0],a[1],eave),(b[0],b[1],eave),(cx,cy,roof_top)])
    def opening(self,face,t,w,h0,h1,mat="accent",kind="rect",trim=True):
        (a,b,o)=face; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        d=((b[0]-a[0])/L,(b[1]-a[1])/L)
        cu,cv=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
        def outline(wid,hh0,hh1,off):
            if kind=="arch":
                r=wid/2; spring=hh1-r; pts=[(-wid/2,hh0),(wid/2,hh0),(wid/2,spring)]
                for i in range(1,8):
                    ang=math.pi*i/8; pts.append((r*math.cos(ang),spring+r*math.sin(ang)))
                pts.append((-wid/2,spring))
            elif kind=="disc":
                pts=[(wid/2*math.cos(2*math.pi*i/14),(hh0+hh1)/2+wid/2*math.sin(2*math.pi*i/14)) for i in range(14)]
            else:
                pts=[(-wid/2,hh0),(wid/2,hh0),(wid/2,hh1),(-wid/2,hh1)]
            return [(cu+d[0]*x+o[0]*off,cv+d[1]*x+o[1]*off,h) for x,h in pts]
        def fan(pts,m):
            cen=(sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts),sum(p[2] for p in pts)/len(pts))
            for i in range(len(pts)): self.tri(m,[cen,pts[i],pts[(i+1)%len(pts)]])
        if trim: fan(outline(w+0.2,h0-0.07,h1+0.09,0.045),"trim")
        fan(outline(w,h0,h1,0.07),mat)
        if kind=="rect" and w>0.55:  # sash bars
            fan(outline(0.06,h0,h1,0.09),"trim")
            fan(outline(w,(h0+h1)/2-0.03,(h0+h1)/2+0.03,0.09),"trim")
    def wins(self,face,ts,w,h0,h1,kind="rect",mat="accent"):
        for t in ts: self.opening(face,t,w,h0,h1,mat,kind)
    def door(self,face,t,w=1.1,h0=0.15,h1=2.45,double=False):
        self.opening(face,t,w,h0,h1,"accent","rect")
        if double: self.opening(face,t,0.07,h0,h1,"trim","rect",trim=False)
        self.opening(face,t,w*0.8,h1+0.08,h1+0.5,"accent","rect")  # transom
    def band(self,face,h0,h1,mat="trim",off=0.05): self.wall(face,h0,h1,mat,off=off)
    def foundation(self,u0,u1,v0,v1,h):
        for f in (self.fE(u1,v0,v1),self.fW(u0,v0,v1),self.fN(u0,u1,v1),self.fS(u0,u1,v0)): self.wall(f,0,h,"trim",off=0.04)
    def porch(self,u0,u1,v0,v1,deck,roofh,edge,cols,mat="trim"):
        self.box(u0,u1,v0,v1,0,deck,"trim")  # deck/base massing (stage 1)
        # sloped porch roof slab, high at house side
        hi=roofh+0.55
        if edge=="E": self.quad("roof",[(u0,v0,hi),(u1+0.25,v0,roofh),(u1+0.25,v1,roofh),(u0,v1,hi)])
        elif edge=="W": self.quad("roof",[(u1,v1,hi),(u0-0.25,v1,roofh),(u0-0.25,v0,roofh),(u1,v0,hi)])
        elif edge=="S": self.quad("roof",[(u0,v1,hi),(u1,v1,hi),(u1,v0-0.25,roofh),(u0,v0-0.25,roofh)])
        else: self.quad("roof",[(u1,v0,hi),(u0,v0,hi),(u0,v1+0.25,roofh),(u1,v1+0.25,roofh)])
        if self.stage>=2:
            for (cu,cv) in cols:
                x,y=self.T(cu,cv); self.B.column(x,y,deck,roofh,r=0.1,mat=mat)
        if self.stage>=3:  # balustrade along column edge
            if edge in ("E","W"):
                u=u1-0.06 if edge=="E" else u0+0.06
                self.box(u-0.05,u+0.05,v0+0.1,v1-0.1,deck+0.45,deck+0.85,"trim")
            else:
                v=v0+0.06 if edge=="S" else v1-0.06
                self.box(u0+0.1,u1-0.1,v-0.05,v+0.05,deck+0.45,deck+0.85,"trim")
    def steps(self,face,t,w=1.8,top=0.8,n=4):
        (a,b,o)=face; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
        d=((b[0]-a[0])/L,(b[1]-a[1])/L)
        cu,cv=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
        for i in range(n):
            hh=top*(n-i)/n; off=0.28+i*0.3
            cx,cy=cu+o[0]*off,cv+o[1]*off
            # axis-aligned approx in uv: box spanning w along d
            pts=[(cx+d[0]*sx+o[0]*sy,cy+d[1]*sx+o[1]*sy) for sx,sy in [(-w/2,-0.16),(w/2,-0.16),(w/2,0.16),(-w/2,0.16)]]
            self.poly_block(pts,hh,roof_top=hh,mat="trim")
    def dormer(self,cu,cv,outward,w,base,top,depth=1.5,kind="gable"):
        o=outward; d=(-o[1],o[0])
        u0,u1=cu-w/2,cu+w/2
        # front wall + cheeks, in uv rect approx via poly_block rotated by outward
        front=[(cu+d[0]*w/2,cv+d[1]*w/2),(cu-d[0]*w/2,cv-d[1]*w/2),
               (cu-d[0]*w/2-o[0]*depth,cv-d[1]*w/2-o[1]*depth),(cu+d[0]*w/2-o[0]*depth,cv+d[1]*w/2-o[1]*depth)]
        self.poly_block(front,top-0.55,mat="wall",base=base)
        if kind=="gable":
            ridge_h=top
            f0,f1=front[0],front[1]; b0,b1=front[3],front[2]
            self.quad("roof",[(f0[0],f0[1],top-0.55),(cu,cv,ridge_h),(cu-o[0]*depth,cv-o[1]*depth,ridge_h),(b0[0],b0[1],top-0.55)])
            self.quad("roof",[(cu,cv,ridge_h),(f1[0],f1[1],top-0.55),(b1[0],b1[1],top-0.55),(cu-o[0]*depth,cv-o[1]*depth,ridge_h)])
            self.tri("wall",[(f0[0],f0[1],top-0.55),(f1[0],f1[1],top-0.55),(cu,cv,ridge_h)])
        else:  # shed
            self.quad("roof",[(front[0][0],front[0][1],top-0.4),(front[1][0],front[1][1],top-0.4),
                              (front[2][0],front[2][1],top),(front[3][0],front[3][1],top)])
        if self.stage>=2:
            face=((front[1][0],front[1][1]),(front[0][0],front[0][1]),o)
            self.opening(face,0.5,w*0.45,base+0.35,top-0.85)
    def chimney(self,cu,cv,h0,h1,w=0.7,mat="wall"):
        self.box(cu-w/2,cu+w/2,cv-w/2,cv+w/2,h0,h1,mat)
        if self.stage>=3: self.box(cu-w/2-0.09,cu+w/2+0.09,cv-w/2-0.09,cv+w/2+0.09,h1-0.14,h1+0.05,"trim")

# ------------------------------------------------------------- rect helpers
class RectHelpers:
    """Rectangle-plan helpers bound to the building script's Builder.
    builder_getter is called per use because scripts reassign B per stage."""
    def __init__(self, builder_getter):
        self._get = builder_getter
    @property
    def B(self): return self._get()
    def C(self,rect): return ((rect[0]+rect[1])/2,(rect[2]+rect[3])/2)
    def edge(self,face,r):
        x0,x1,y0,y1=r
        return {"S":([x0,y0],[x1,y0]),"N":([x0,y1],[x1,y1]),"W":([x0,y0],[x0,y1]),"E":([x1,y0],[x1,y1])}[face]
    def walls(self,r,h0,h1,mat="wall"):
        self.B.c=self.C(r)
        for f in "SNWE":
            a,b=self.edge(f,r); self.B.wall(a,b,h1,mat,h0)
    def band(self,r,h0,h1,mat="trim",off=0.06):
        self.B.c=self.C(r)
        for f in "SNWE":
            a,b=self.edge(f,r); self.B.strip(a,b,h0,h1,mat,off)
    def slab(self,r,h0,h1,mat="trim"): self.B.box(mat,r[0],r[1],r[2],r[3],h0,h1)
    def W(self,face,r,t,w,h0,h1,kind="rect",mull=1):
        self.B.c=self.C(r); a,b=self.edge(face,r)
        if kind=="arch": self.B.arch(a,b,t,w,h0,h1,keystone=True)
        elif kind=="gothic": self.B.gothic(a,b,t,w,h0,h1)
        elif kind=="disc": self.B.disc(a,b,t,w,(h0+h1)/2,"accent",ring=True)
        else: self.B.rect(a,b,t,w,h0,h1,mullions=mull)
    def D(self,face,r,t,w=1.1,h0=0.15,h1=2.35,double=False):
        self.B.c=self.C(r); a,b=self.edge(face,r); self.B.door(a,b,t,w,h0,h1,double=double)
    def stairs(self,face,r,t,w=2.0,top=0.6,n=3):
        self.B.c=self.C(r); a,b=self.edge(face,r); self.B.steps(a,b,t,w,top,n)
    def cyl(self,x,y,r,h0,h1,mat="wall",cone_h=0):
        self.B.g.cylinder(mat,[x,h0,-y],r,h1-h0,segments=14)
        if cone_h: self.B.g.cone("roof",[x,h1,-y],r*1.18,cone_h,segments=14)
    def porch(self,r,deck,roofh,face,posts=4,hip=False,rail=True):
        self.slab(r,0,deck,"trim")
        if hip: self.B.hip(r[0],r[1],r[2],r[3],roofh,roofh+0.9,1.2,over=0.15)
        else: self.slab((r[0]-0.15,r[1]+0.15,r[2]-0.15,r[3]+0.15),roofh,roofh+0.18,"roof")
        a,b=self.edge(face,r)
        for i in range(posts):
            t=0.06+0.88*(i/(posts-1) if posts>1 else 0.5)
            self.B.column(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,deck,roofh,0.11)
        if rail:  # balustrade: top rail + balusters along front
            self.B.c=self.C(r); self.B.strip(a,b,deck+0.72,deck+0.85,"trim",0.02)
            for i in range(13):
                t=0.05+0.9*i/12; x=a[0]+(b[0]-a[0])*t; y=a[1]+(b[1]-a[1])*t
                self.B.box("trim",x-0.035,x+0.035,y-0.035,y+0.035,deck,deck+0.72)
    def dormer(self,face,r,t,w,base,top,depth=1.1):
        a,b=self.edge(face,r); cx=a[0]+(b[0]-a[0])*t; cy=a[1]+(b[1]-a[1])*t
        n={"S":(0,-1),"N":(0,1),"W":(-1,0),"E":(1,0)}[face]
        # box centred slightly inside wall line, gabled cap facing out
        if face in "SN":
            d=(cx-w/2,cx+w/2,cy-depth/2 if face=="N" else cy-depth/2,cy+depth/2)
            self.walls(d,base,top-0.55); self.B.gable(d[0],d[1],d[2],d[3],top-0.55,top,axis="y",over=0.12)
            self.W(face,d,0.5,w*0.55,base+0.25,top-0.75)
        else:
            d=(cx-depth/2,cx+depth/2,cy-w/2,cy+w/2)
            self.walls(d,base,top-0.55); self.B.gable(d[0],d[1],d[2],d[3],top-0.55,top,axis="x",over=0.12)
            self.W(face,d,0.5,w*0.55,base+0.25,top-0.75)
    def chimney(self,x,y,h0,h1,w=0.7): self.B.chimney(x,y,h0,h1,w)

def rect_helpers(builder_getter):
    """Return (C, edge, walls, band, slab, W, D, stairs, cyl, porch,
    dormer, chimney) bound helpers for a rectangle-plan sculpt.py."""
    h = RectHelpers(builder_getter)
    return (h.C, h.edge, h.walls, h.band, h.slab, h.W, h.D, h.stairs,
            h.cyl, h.porch, h.dormer, h.chimney)

# ---------------------------------------------------------- polygon helpers
def polygon_walls(B, pts, h, mat="wall", h0=0.0):
    for i in range(len(pts)): B.wall(pts[i], pts[(i+1)%len(pts)], h, mat, h0)

def polygon_cap(B, pts, h, mat="roof"):
    cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts)
    for i in range(len(pts)):
        B.g.triangle(mat, P([cx,cy],h), P(pts[i],h), P(pts[(i+1)%len(pts)],h))

def rect_pts(x0, x1, y0, y1): return [[x0,y0],[x1,y0],[x1,y1],[x0,y1]]

def onion_dome(B, x0, x1, y0, y1, h0, h1, mat="roof"):
    B.mansard_rect(x0,x1,y0,y1,h0,h1-0.7,min(x1-x0,y1-y0)*0.34,mat=mat,bell=True)
    cx,cy=(x0+x1)/2,(y0+y1)/2
    B.g.cylinder("trim",[cx,h1-0.7,-cy],0.09,0.7,segments=8)
    B.g.cylinder("trim",[cx,h1-0.35,-cy],0.22,0.22,segments=10)


# ------------------------------------------------------------ materials/write
@dataclass
class ModelSpec:
    """Handbuilt model identity/materials, explicit in each sculpt.py."""
    ref: str; name: str; gers: str
    wall: list; roof: list; accent: list; texture: str
    eave: float; total: float; height_note: str
    photo_credit: str = "NRHP nomination Photos PDF"

def write_model(spec, geometry, out_dir, slug, stage=None,
                texture_from_stage=None, wall_color_from_stage=None,
                wall_color=None, extras=None, extras_mode="replace",
                compact=True, update_bytes=False, set_bm_root=False,
                catch_value_error=False):
    """Write one stage glTF exactly as the bespoke scripts did: plain
    material texture (light pattern + baseColorFactor from a stage when
    requested), model dict, optional extras/wall-colour post-edit."""
    if texture_from_stage is not None and stage is not None and stage >= texture_from_stage:
        bm.facade_texture = lambda color: plain_texture(spec.texture)([0.96, 0.94, 0.9, 1])
    else:
        bm.facade_texture = plain_texture(spec.texture)
    bm.OUT = out_dir
    if set_bm_root: bm.ROOT = out_dir
    model = {"slug": slug, "name": spec.name, "nrhpRef": spec.ref,
             "buildingId": spec.gers, "photoTitle": "",
             "photoCredit": spec.photo_credit, "photoPage": "",
             "photoPdfPage": 1, "wallColor": spec.wall,
             "roofColor": spec.roof, "accentColor": spec.accent,
             "eaveHeightM": spec.eave, "totalHeightM": spec.total,
             "heightNote": spec.height_note}
    try:
        res = bm.write_gltf(model, geometry, b"")
    except ValueError:
        if not catch_value_error: raise
        tris = sum(len(b["indices"])//3 for b in geometry.materials.values())
        res = {"path": str(Path(out_dir) / f"{slug}.gltf"),
               "bytes": (Path(out_dir) / f"{slug}.gltf").stat().st_size,
               "triangles": tris}
    wall_edit = (wall_color_from_stage is not None and stage is not None
                 and stage >= wall_color_from_stage)
    if extras is not None or wall_edit:
        p = Path(out_dir) / f"{slug}.gltf"; d = json.loads(p.read_text())
        if wall_edit:
            for _m in d["materials"]:
                if _m["name"] == "wall":
                    _m["pbrMetallicRoughness"]["baseColorFactor"] = (
                        spec.wall if wall_color is None else wall_color)
        if extras is not None:
            if extras_mode == "replace":
                d["extras"] = extras
            elif extras_mode == "setdefault_update":
                d.setdefault("extras", {}).update(extras)
            else:
                raise ValueError(extras_mode)
        p.write_text(json.dumps(d, separators=(",", ":")) if compact else json.dumps(d))
        if update_bytes and isinstance(res, dict):
            res = {**res, "bytes": p.stat().st_size}
    return res

def cli_main(spec, build, here, final_stage, choices=None, description=None,
             texture_from_stage=None, wall_color_from_stage=None,
             wall_color=None, extras_factory=None, held=None,
             set_bm_root=False, catch_value_error=False, compact=True):
    """--stage/--out driver; builds final_stage unless told otherwise. Raise
    final_stage when a round adds a stage: the parquet build ships it. build(stage) returns a Builder or an object
    with .B (sculptor); geometry is taken from .g / .B.g respectively."""
    ap = argparse.ArgumentParser(description=description)
    if choices:
        ap.add_argument("--stage", type=int, choices=choices, default=final_stage,
                        help="1=massing/roof, 2=+openings/features/materials, "
                             "3=+sculptor refinement, 4=+independent judge fix"
                             + (", 5=+sculptor round-5 fix" if 5 in choices else ""))
    else:
        ap.add_argument("--stage", type=int, default=final_stage)
    ap.add_argument("--out", default=str(Path(here) / "candidate.gltf"))
    a = ap.parse_args(); out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    built = build(a.stage)
    geometry = built.B.g if hasattr(built, "B") else built.g
    extras = extras_factory(a.stage) if extras_factory else None
    res = write_model(spec, geometry, out.parent, out.stem, stage=a.stage,
                      texture_from_stage=texture_from_stage,
                      wall_color_from_stage=wall_color_from_stage,
                      wall_color=wall_color, extras=extras,
                      extras_mode="setdefault_update", compact=compact,
                      update_bytes=wall_color_from_stage is not None,
                      set_bm_root=set_bm_root,
                      catch_value_error=catch_value_error)
    if held is not None:
        # CLI tranche: held flag also on root node extras, compact rewrite.
        d = json.loads(out.read_text())
        d["nodes"][0].setdefault("extras", {})["held"] = held
        out.write_text(json.dumps(d, separators=(",", ":")))
        print(spec.ref, "stage", a.stage, res, "held", held)
    else:
        if catch_value_error and isinstance(res, dict) and "path" in res:
            res = {**res, "path": a.out}
        print(spec.ref, "stage", a.stage, res)
    return res

# --------------------------------------------------------------- stage runs
def run_frame_stages(ref, name, here, stages, candidate_stage, build,
                     write_candidate, render, panel=None, panel_stage=None,
                     argv_stages=False):
    """Frame-cohort driver: build/write/render each stage, print bounds."""
    todo = ([int(a) for a in sys.argv[1:]] or list(stages)) if argv_stages else list(stages)
    for stage in todo:
        if panel is not None and panel_stage is not None:
            panel[0] = stage >= panel_stage
        B = build(stage)
        slug = "candidate" if stage == candidate_stage else f"_stage{stage}"
        res = write_candidate(B, slug, stage)
        tris = render(str(here / f"{slug}.gltf"), str(here / f"iteration-{stage}.png"),
                      f"{ref} {name} - stage {stage}")
        pos = [v for m in B.g.materials.values() for v in m["positions"]]
        xs, ys, zs = pos[0::3], pos[1::3], pos[2::3]
        print(ref, "stage", stage, "tris", tris, "bytes", (here / f"{slug}.gltf").stat().st_size,
              "bounds x", round(min(xs),1), round(max(xs),1),
              "h", round(min(ys),1), round(max(ys),1),
              "z", round(min(zs),1), round(max(zs),1))
        if stage < candidate_stage: (here / f"{slug}.gltf").unlink()

def run_uv_stages(ref, name, here, anchor, u0, u1, v0, v1, write_stage,
                  render_module, extra_stages=(), candidate_stage=4):
    """UV-cohort driver: iterations 1-3, judge 4, optional fix stages."""
    print(ref, name, "anchor", anchor, "u", round(u0, 2), round(u1, 2),
          "v", round(v0, 2), round(v1, 2))
    for stage in (1, 2, 3):
        r = write_stage(stage, f"iteration-{stage}")
        tris = render_module.render(here / f"iteration-{stage}.gltf",
                                    here / f"iteration-{stage}.png",
                                    f"{ref} {name} iteration {stage}")
        (here / f"iteration-{stage}.gltf").unlink()
        print(" stage", stage, r, "render tris", tris)
    r4 = write_stage(4, "iteration-4-judge")
    tris = render_module.render(here / "iteration-4-judge.gltf",
                                here / "iteration-4-judge.png",
                                f"{ref} {name} iteration 4 (judge)")
    (here / "iteration-4-judge.gltf").unlink()
    print(" stage 4 judge", r4, "render tris", tris)
    for stage in extra_stages:
        r = write_stage(stage, f"iteration-{stage}")
        tris = render_module.render(here / f"iteration-{stage}.gltf",
                                    here / f"iteration-{stage}.png",
                                    f"{ref} {name} iteration {stage} (fix loop)")
        (here / f"iteration-{stage}.gltf").unlink()
        print(f" stage {stage} fix", r, "render tris", tris)
    print(" candidate", write_stage(candidate_stage, "candidate"))

def run_rect_stages(ref, name, here, repo, stages, candidate_stage, write,
                    readme=None):
    """Rect-cohort driver: iteration renders via render_gltf_png.py."""
    for st in stages:
        res = write(st, f"iteration-{st}")
        subprocess.run([sys.executable, str(repo / "pipeline/render_gltf_png.py"),
                        str(here / f"iteration-{st}.gltf"),
                        str(here / f"iteration-{st}.png"),
                        f"{ref} {name} stage {st}"], check=True)
        (here / f"iteration-{st}.gltf").unlink()
        print("stage", st, res)
    print("candidate", write(candidate_stage, "candidate"))
    if readme is not None:
        (here / "README.md").write_text(readme)
