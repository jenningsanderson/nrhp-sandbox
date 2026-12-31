#!/usr/bin/env python3
"""Kiva Craft Center (100007876), 7121-7141 East 5th Ave., Scottsdale.
Evidence: Kiva Craft Center / Craftsman Court 1955-58, T.S. Montgomery: seven 1-2 story CMU/wood artisan buildings around courtyard, low-pitched gable + flat roofs red aggregate, wide overhangs on posts, floor-to-ceiling glass (Scottsdale HP reports; NPS stub). Footprint merges complex; modelled as courtyard ranges, second footprint building not in this GERS.
MATCH: score 119.8 point-in-footprint polygon-overlap 0.99; complex merged footprint, identity confident, form simplified Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east / v north (angle 0 deg), ranges hand-specified within footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007876"; NAME="Kiva Craft Center"; GERS="071454a6-b31e-45d1-8f61-84f7fe24d07b"
ANG=0; EAVE=4.2; TOTAL=6.7
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.55, 0.38, 0.3, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="ashlar"
ANCHOR=(-111.92744930,33.49802429)
FOOTPRINTS=[{'gersId': '071454a6-b31e-45d1-8f61-84f7fe24d07b', 'version': 2, 'outline': [[-111.9274984, 33.4977065], [-111.9271996, 33.4977053], [-111.9271983, 33.4979446], [-111.9274596, 33.4979456], [-111.9274594, 33.4979904], [-111.9271954, 33.4979894], [-111.9271943, 33.4981862], [-111.9272142, 33.4981863], [-111.927214, 33.4982332], [-111.9274205, 33.498234], [-111.9274207, 33.4981938], [-111.9275698, 33.4981943], [-111.9275699, 33.498172], [-111.9276101, 33.4981721], [-111.9276104, 33.4981274], [-111.9276425, 33.4981275], [-111.9276431, 33.4980224], [-111.9274887, 33.4980218], [-111.9274889, 33.4979882], [-111.9276433, 33.4979888], [-111.9276449, 33.4977025], [-111.9274985, 33.497702], [-111.9274984, 33.4977065]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000e9c53f225cfb5bc0d940bad8b4bf404050b7fd3c57fb5bc0df45a9ceb4bf404009da893757fb5bc0221c0ea6bcbf40401f97827f5bfb5bc0f39771aebcbf40408ad7ab7e5bfb5bc069dc4026bebf40401b00602b57fb5bc09960dd1dbebf404068e2c22657fb5bc0c528be90c4bf4040c1583a7a57fb5bc05ae89491c4bf40402d99637957fb5bc006e4011bc6bf4040f54883db5afb5bc0ace0b721c6bf40408a085adc5afb5bc0f5087fd0c4bf404077f0b84d5dfb5bc0ddc6b0d4c4bf40404150244e5dfb5bc036e49f19c4bf40401dbcc0f65dfb5bc0cba3761ac4bf40407ddb02f85dfb5bc0ea1e7ea3c2bf40404df8a57e5efb5bc07fde54a4c2bf40400b372a815efb5bc07556b032bfbf4040367a90f95bfb5bc0f7d8a72dbfbf4040cb3967fa5bfb5bc09f65cc13bebf4040a0f600825efb5bc01ce3d418bebf404047f3b6885efb5bc098512cb7b4bf4040b325ab225cfb5bc0af93fab2b4bf4040e9c53f225cfb5bc0d940bad8b4bf4040",-111.92744930,33.49802429)
T,_th=uv_transform(ANG)
def N(u0,u1,v): return ((u0,v),(u1,v))
def S(u0,u1,v): return ((u1,v),(u0,v))
def W(u,v0,v1): return ((u,v0),(u,v1))
def E(u,v0,v1): return ((u,v1),(u,v0))
# --- Stage-5 systemic fix primitives (flat strip-panel openings) ---
# Openings are flat dark panels on the modelled wall plane, subdivided into
# fine sub-panels over a slightly larger trim backing panel: no fan/bowtie
# triangulation. Walls/roofs are likewise panelized so no large wall/roof
# shard crosses an opening in painter-sorted renders. Accent = dark glass
# only; posts/rails/vigas use wood/trim tones (roof mat when it is the
# darker wood/tile tone, else trim).
WOOD = 'roof' if sum(ROOF[:3]) < 1.95 else 'trim'
def _panel(s, seg, t, w, h0, h1, mat, off, shift=0.0):
    a, b = seg; L = math.hypot(b[0]-a[0], b[1]-a[1]) or 1.0
    d = ((b[0]-a[0])/L, (b[1]-a[1])/L); n = (-d[1], d[0])  # left = outward for N/S/E/W segs
    c = (a[0]+(b[0]-a[0])*t+d[0]*shift+n[0]*off, a[1]+(b[1]-a[1])*t+d[1]*shift+n[1]*off)
    cols = max(1, math.ceil(w/0.6)); rows = max(1, math.ceil(abs(h1-h0)/1.6))
    for i in range(cols):
        for j in range(rows):
            p = (c[0]+d[0]*(-w/2+w*i/cols), c[1]+d[1]*(-w/2+w*i/cols))
            q = (p[0]+d[0]*w/cols, p[1]+d[1]*w/cols)
            s.B.wall(s.T(*p), s.T(*q), h0+(h1-h0)*(j+1)/rows, mat, h0+(h1-h0)*j/rows, 0)
def _win(s, seg, t, w, h0, h1, kind='rect', mat='accent'):
    if kind == 'disc':  # stepped flat-panel round window, trim ring backing
        for k, f in enumerate((0.55, 0.88, 1.0, 0.88, 0.55)):
            y0 = h0+(h1-h0)*k/5; y1 = h0+(h1-h0)*(k+1)/5
            _panel(s, seg, t, w*f+0.2, y0-0.04, y1+0.04, 'trim', 0.18)
            _panel(s, seg, t, w*f, y0, y1, mat, 0.32)
        return
    if kind == 'arch':  # rectangular panel + stepped arch head strips
        spring = h1-w*0.38
        _panel(s, seg, t, w+0.22, h0-0.05, spring+0.05, 'trim', 0.18)
        _panel(s, seg, t, w, h0, spring, mat, 0.32)
        for k, f in enumerate((0.92, 0.72, 0.42)):
            y0 = spring+(h1-spring)*k/3; y1 = spring+(h1-spring)*(k+1)/3
            _panel(s, seg, t, w*f+0.22, y0-0.03, y1+0.03, 'trim', 0.18)
            _panel(s, seg, t, w*f, y0, y1, mat, 0.32)
        _panel(s, seg, t, 0.07, h0, h1-w*0.25, 'trim', 0.4)  # centre mullion
        return
    _panel(s, seg, t, w+0.2, h0-0.06, h1+0.06, 'trim', 0.18)  # trim backing
    _panel(s, seg, t, w, h0, h1, mat, 0.32)                    # dark glass/door panel
    if kind == 'door':
        _panel(s, seg, t, 0.08, h0, h1, 'trim', 0.4)
        _panel(s, seg, t, w*0.7, h1-0.75, h1-0.15, 'trim', 0.38)  # glazed upper panel frame
        _panel(s, seg, t, w*0.58, h1-0.68, h1-0.22, mat, 0.44)
    else:  # casement mullions: verticals at panel joints + mid rail
        for sh in ([0.0] if w <= 1.3 else [-w/6, w/6]):
            _panel(s, seg, t, 0.06, h0, h1, 'trim', 0.4, shift=sh)
        _panel(s, seg, t, w, (h0+h1)/2-0.035, (h0+h1)/2+0.035, 'trim', 0.4)
def _quad(s, pts, mat):
    def mix(i, j, nu, nv):
        u0, v0 = i/nu, j/nv
        return tuple((pts[0][k]*(1-u0)+pts[1][k]*u0)*(1-v0)+(pts[3][k]*(1-u0)+pts[2][k]*u0)*v0 for k in range(3))
    nu = max(1, math.ceil(max(math.dist(pts[0], pts[1]), math.dist(pts[3], pts[2]))/1.05))
    nv = max(1, math.ceil(max(math.dist(pts[1], pts[2]), math.dist(pts[0], pts[3]))/1.05))
    for i in range(nu):
        for j in range(nv):
            q = [mix(i, j, nu, nv), mix(i+1, j, nu, nv), mix(i+1, j+1, nu, nv), mix(i, j+1, nu, nv)]
            s.B.roof_quad(mat, (s.T(q[0][0], q[0][1]), q[0][2]), (s.T(q[1][0], q[1][1]), q[1][2]),
                          (s.T(q[2][0], q[2][1]), q[2][2]), (s.T(q[3][0], q[3][1]), q[3][2]))
def _tri(s, pts, mat):
    n = max(1, math.ceil(max(math.dist(pts[0], pts[1]), math.dist(pts[1], pts[2]), math.dist(pts[2], pts[0]))/1.05))
    def mix(i, j):
        return tuple(pts[0][k]+(pts[1][k]-pts[0][k])*i/n+(pts[2][k]-pts[0][k])*j/n for k in range(3))
    def P3(p):
        x, y = s.T(p[0], p[1]); return [x, p[2], -y]
    for i in range(n):
        for j in range(n-i):
            s.B.g.triangle(mat, P3(mix(i, j)), P3(mix(i+1, j)), P3(mix(i, j+1)))
            if j < n-i-1:
                s.B.g.triangle(mat, P3(mix(i+1, j)), P3(mix(i+1, j+1)), P3(mix(i, j+1)))
def flat(s, u0, u1, v0, v1, h):
    # Pale inset flat roof behind a wall parapet with trim coping.
    s.box(u0+0.4, u1-0.4, v0+0.4, v1-0.4, h-0.06, h+0.02, mat='trim')
    _quad(s, [(u0+0.4, v0+0.4, h+0.08), (u1-0.4, v0+0.4, h+0.08), (u1-0.4, v1-0.4, h+0.08), (u0+0.4, v1-0.4, h+0.08)], 'trim')
    s.walls(u0, u1, v0, v1, h, h+0.22, mat='wall')
    s.band(u0, u1, v0, v1, h+0.22, h+0.3, mat='trim', off=0.04)
def vigas(s, u0, u1, v, h, sgn=1):
    # Log viga ends seated into the wall (v = wall face, sgn = outward v sign).
    u = u0
    while u <= u1:
        s.box(u-0.12, u+0.12, min(v-0.45*sgn, v+0.55*sgn), max(v-0.45*sgn, v+0.55*sgn),
              h, h+0.24, mat=WOOD); u += 1.1
def vigas_v(s, v0, v1, u, h, sgn=1):
    v = v0
    while v <= v1:
        s.box(min(u-0.45*sgn, u+0.55*sgn), max(u-0.45*sgn, u+0.55*sgn), v-0.12, v+0.12,
              h, h+0.24, mat=WOOD); v += 1.1
def install(s):
    seg0, box0, col0 = s.seg, s.box, s.column
    def walls(u0, u1, v0, v1, h0, h1, mat='wall', sides='NESW'):
        for side, (p, q) in {'N': ((u0, v1), (u1, v1)), 'S': ((u1, v0), (u0, v0)),
                             'E': ((u1, v0), (u1, v1)), 'W': ((u0, v1), (u0, v0))}.items():
            if side not in sides: continue
            L = math.hypot(q[0]-p[0], q[1]-p[1]); n = max(1, math.ceil(L/0.6))
            m = max(1, math.ceil(abs(h1-h0)/1.6))
            for i in range(n):
                a = (p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n)
                b = (p[0]+(q[0]-p[0])*(i+1)/n, p[1]+(q[1]-p[1])*(i+1)/n)
                for j in range(m):
                    seg0(a, b, h0+(h1-h0)*j/m, h0+(h1-h0)*(j+1)/m, mat)
    s.walls = walls
    def band(u0, u1, v0, v1, h0, h1, mat='trim', off=0.06):
        for seg in (N(u0, u1, v1), S(u0, u1, v0), E(u1, v0, v1), W(u0, v0, v1)):
            L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
            _panel(s, seg, 0.5, L, h0, h1, mat, max(off, 0.2))
    s.band = band
    s.win = lambda seg, t, w, h0, h1, kind='rect', mat='accent': _win(s, seg, t, w, h0, h1, kind, mat)
    def roof_hip(u0, u1, v0, v1, eave, ridge, inset, over=0.25, mat='roof'):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1-u0) >= (v1-v0):
            vm = (v0+v1)/2; a, b = u0+inset, u1-inset
            _quad(s, [(u0, v0, eave), (u1, v0, eave), (b, vm, ridge), (a, vm, ridge)], mat)
            _quad(s, [(u1, v1, eave), (u0, v1, eave), (a, vm, ridge), (b, vm, ridge)], mat)
            _tri(s, [(u1, v0, eave), (u1, v1, eave), (b, vm, ridge)], mat)
            _tri(s, [(u0, v1, eave), (u0, v0, eave), (a, vm, ridge)], mat)
        else:
            um = (u0+u1)/2; a, b = v0+inset, v1-inset
            _quad(s, [(u1, v0, eave), (u1, v1, eave), (um, b, ridge), (um, a, ridge)], mat)
            _quad(s, [(u0, v1, eave), (u0, v0, eave), (um, a, ridge), (um, b, ridge)], mat)
            _tri(s, [(u0, v1, eave), (u1, v1, eave), (um, b, ridge)], mat)
            _tri(s, [(u1, v0, eave), (u0, v0, eave), (um, a, ridge)], mat)
    s.roof_hip = roof_hip
    def roof_gable(u0, u1, v0, v1, eave, ridge, axis='u', over=0.25, mat='roof', gable='wall'):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if axis == 'u':
            vm = (v0+v1)/2
            _quad(s, [(u0, v0, eave), (u1, v0, eave), (u1, vm, ridge), (u0, vm, ridge)], mat)
            _quad(s, [(u1, v1, eave), (u0, v1, eave), (u0, vm, ridge), (u1, vm, ridge)], mat)
            for u in (u0+over, u1-over):
                _tri(s, [(u, v0+over, eave), (u, v1-over, eave), (u, vm, ridge)], gable)
        else:
            um = (u0+u1)/2
            _quad(s, [(u1, v0, eave), (u1, v1, eave), (um, v1, ridge), (um, v0, ridge)], mat)
            _quad(s, [(u0, v1, eave), (u0, v0, eave), (um, v0, ridge), (um, v1, ridge)], mat)
            for v in (v0+over, v1-over):
                _tri(s, [(u0+over, v, eave), (u1-over, v, eave), (um, v, ridge)], gable)
    s.roof_gable = roof_gable
    def roof_shed_u(u0, u1, v0, v1, h_u0, h_u1, over=0.2, mat='roof'):
        _quad(s, [(u0-over, v1+over, h_u0), (u0-over, v0-over, h_u0),
                  (u1+over, v0-over, h_u1), (u1+over, v1+over, h_u1)], mat)
        for v in (v0, v1):
            _tri(s, [(u0, v, h_u0), (u1, v, h_u1), (u1, v, h_u0)], 'wall')
    s.roof_shed_u = roof_shed_u
    def roof_shed_v(u0, u1, v0, v1, h_v0, h_v1, over=0.2, mat='roof'):
        _quad(s, [(u0-over, v0-over, h_v0), (u1+over, v0-over, h_v0),
                  (u1+over, v1+over, h_v1), (u0-over, v1+over, h_v1)], mat)
        for u in (u0, u1):
            _tri(s, [(u, v0, h_v0), (u, v1, h_v1), (u, v1, h_v0)], 'wall')
    s.roof_shed_v = roof_shed_v
    def prism(pts, h0, h1, mat='wall', cap=None):
        for i in range(len(pts)):
            p, q = pts[i], pts[(i+1) % len(pts)]
            n = max(1, math.ceil(math.hypot(q[0]-p[0], q[1]-p[1])/0.9))
            for k in range(n):
                seg0((p[0]+(q[0]-p[0])*k/n, p[1]+(q[1]-p[1])*k/n),
                     (p[0]+(q[0]-p[0])*(k+1)/n, p[1]+(q[1]-p[1])*(k+1)/n), h0, h1, mat)
        if cap:
            if len(pts) == 4:
                _quad(s, [(p[0], p[1], h1) for p in pts], cap)
            else:
                cu = sum(p[0] for p in pts)/len(pts); cv = sum(p[1] for p in pts)/len(pts)
                for i in range(len(pts)):
                    _tri(s, [(cu, cv, h1), (pts[i][0], pts[i][1], h1),
                             (pts[(i+1) % len(pts)][0], pts[(i+1) % len(pts)][1], h1)], cap)
    s.prism = prism
    def box(u0, u1, v0, v1, h0, h1, mat='trim'):
        m = WOOD if mat == 'accent' else mat
        box0(u0, u1, v0, v1, h0, h1, mat=m)
        if h1-h0 > 0.05 and u1-u0 > 0.4 and v1-v0 > 0.4:  # panelized top, no diagonal shard
            _quad(s, [(u0, v0, h1+0.012), (u1, v0, h1+0.012), (u1, v1, h1+0.012), (u0, v1, h1+0.012)], m)
    s.box = box
    def column(u, v, h0, h1, r=0.11, mat='trim'):
        col0(u, v, h0, h1, max(r, 0.13), WOOD if mat == 'trim' else mat)
    s.column = column
    def chimney(u, v, h0, h1, w=0.7, mat='wall'):
        h1 = min(h1, TOTAL)  # seated: shaft extends down into the roof, cap within total
        box(u-w/2, u+w/2, v-w/2, v+w/2, max(0.0, h0-1.5), h1, mat)
        box(u-w/2-0.09, u+w/2+0.09, v-w/2-0.09, v+w/2+0.09, h1-0.14, h1, 'trim')
    s.chimney = chimney
    def rail(seg, h0, h1, n=9):
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        _panel(s, seg, 0.5, L, h1-0.09, h1, WOOD, 0.12)
        _panel(s, seg, 0.5, L, h0+0.35, h0+0.42, WOOD, 0.12)
        for i in range(n):
            _panel(s, seg, (i+0.5)/n, 0.06, h0, h1, WOOD, 0.12)
    s.rail = rail
    def dormer(u, v, face, h_base, w=1.0, h=1.5, depth=1.3):
        # Closed dormer box seated into the slope it faces; window on its front.
        if face in 'SN':
            sgn = 1 if face == 'S' else -1; v1 = v+sgn*depth
            s.walls(u-w/2, u+w/2, min(v, v1), max(v, v1), h_base-0.9, h_base+h)
            s.roof_gable(u-w/2, u+w/2, min(v, v1), max(v, v1), h_base+h,
                         min(TOTAL, h_base+h+w*0.5), axis='v', over=0.1)
            s.win(S(u-w/2, u+w/2, v) if face == 'S' else N(u-w/2, u+w/2, v),
                  0.5, w*0.6, h_base+0.2, h_base+h-0.15)
        else:
            sgn = 1 if face == 'W' else -1; u1 = u+sgn*depth
            s.walls(min(u, u1), max(u, u1), v-w/2, v+w/2, h_base-0.9, h_base+h)
            s.roof_gable(min(u, u1), max(u, u1), v-w/2, v+w/2, h_base+h,
                         min(TOTAL, h_base+h+w*0.5), axis='u', over=0.1)
            s.win(W(u, v-w/2, v+w/2) if face == 'W' else E(u, v-w/2, v+w/2),
                  0.5, w*0.6, h_base+0.2, h_base+h-0.15)
    s.dormer = dormer
    return s
def build():
    s=install(UVSculptor(PTS,T,_th))  # stage-5 panelized openings/walls/roofs
    # Stage 1: footprint lock + massing
    # Seven artisan buildings around the courtyard, gaps between each:
    s.walls(-16,2,13,22,0,4.0); s.roof_gable(-16,2,13,22,4.0,5.2,axis='u',over=0.25)      # 1 NW gable
    s.walls(3.2,22,13,22,0,3.8); s.roof_gable(3.2,22,13,22,3.8,5.0,axis='u',over=0.25)    # 2 NE gable
    s.walls(-16,0,-35,-26,0,4.0); s.roof_gable(-16,0,-35,-26,4.0,5.2,axis='u',over=0.25)  # 3 SW gable
    s.walls(1.2,12.8,-35,-26,0,3.8); s.roof_gable(1.2,12.8,-35,-26,3.8,5.0,axis='u',over=0.25)  # 4 S gable, clear of two-story block
    s.walls(-18,-9,-24.8,11.8,0,3.8); flat(s,-18,-9,-24.8,11.8,3.8)                      # 5 W flat
    s.walls(14,23,-24.8,11.8,0,3.8); flat(s,14,23,-24.8,11.8,3.8)                        # 6 E flat
    s.walls(14,23,-35,-26,0,6.4); flat(s,14,23,-35,-26,6.4)  # 7 SE two-story wood block, no intersecting gable
    # Stage 2: openings/features
    for seg in (N(-16,2,22),N(3.2,22,22),S(-16,0,-35),S(1.2,12.8,-35)):  # outer floor-to-ceiling glass
     for t in (0.2,0.5,0.8): s.win(seg,t,3.0,0.3,3.5)
    for seg in (S(-16,2,13),S(3.2,22,13),N(-16,0,-26),N(1.2,12.8,-26)):  # courtyard elevations
     for t in (0.25,0.55,0.85): s.win(seg,t,2.6,0.3,3.4)
    for t in (0.15,0.35,0.55,0.75,0.9):
     s.win(W(-18,-24.8,11.8),t,2.8,0.3,3.4); s.win(E(23,-24.8,11.8),t,2.8,0.3,3.4)
     s.win(E(-9,-24.8,11.8),t,2.4,0.3,3.4); s.win(W(14,-24.8,11.8),t,2.4,0.3,3.4)  # inner courtyard glass
    for t in (0.25,0.55,0.85):
     s.win(E(23,-35,-26),t,1.6,0.4,2.8); s.win(E(23,-35,-26),t,1.6,3.8,5.9)
     s.win(S(14,23,-35),t,1.6,3.8,5.9)
    # Stage 3: materials/refinement
    for u in range(-14,22,6): s.column(u,22.9,0,3.6,0.13)
    s.box(-16,22,21.8,23.1,3.6,3.85,mat='roof')  # street colonnade eave attached to north ranges, wood posts
    for u in range(-14,12,6): s.column(u,-25.2,0,3.5,0.12)
    s.box(-16,12.8,-26.2,-24.9,3.5,3.72,mat='roof')  # courtyard overhang, south ranges

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.7m from nomination/photo proportion and footprint height where plausible.",photo_credit="web sources cited in README; NPS PDF stub not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
