#!/usr/bin/env python3
"""Scottsdale North (100008581), 5600-5682 North Scottsdale Rd., Scottsdale.
Evidence: Scottsdale North 1969 Sonoran row-house townhouses, 39 units in 6 attached buildings; stucco textured as adobe, tall narrow windows with iron grilles, recessed central entries with wrought-iron gates, flat roofs with corbel/cornice rooflines, lower set-back garages (city nomination PDF in cache, Section 7 read). Chosen footprint is one 70m row building; tiny nearest footprint rejected as entry/garage fragment.
MATCH: score 67 dist 3.0m polygon-overlap 1.00; nearest 51m2 fragment rejected by size, main row chosen; complex: 1 of 6 buildings Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east / v north (angle 0 deg), ranges hand-specified within footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100008581"; NAME="Scottsdale North"; GERS="5a0637ff-4e30-4951-8bb2-0c188e486589"
ANG=0; EAVE=6.2; TOTAL=6.6
WALL=[0.9, 0.84, 0.74, 1]; ROOF=[0.84, 0.8, 0.72, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="stucco"
ANCHOR=(-111.92740606,33.45240153)
FOOTPRINTS=[{'gersId': '5a0637ff-4e30-4951-8bb2-0c188e486589', 'version': 1, 'outline': [[-111.92734, 33.4524998], [-111.9273469, 33.4528363], [-111.9274684, 33.4528346], [-111.9274672, 33.4527738], [-111.9274472, 33.4527741], [-111.9274448, 33.452659], [-111.9274534, 33.4526589], [-111.9274526, 33.4526186], [-111.927444, 33.4526188], [-111.9274423, 33.4525331], [-111.9273684, 33.4525342], [-111.9273677, 33.4525012], [-111.9274395, 33.4525002], [-111.9274388, 33.4524657], [-111.9274436, 33.4524656], [-111.9274422, 33.4523988], [-111.9274382, 33.4523989], [-111.9274375, 33.4523628], [-111.92743, 33.4523629], [-111.9274298, 33.4523511], [-111.9274372, 33.452351], [-111.927437, 33.4523384], [-111.9274263, 33.4523385], [-111.9274261, 33.4523274], [-111.9274006, 33.4523277], [-111.9273994, 33.4522675], [-111.9274033, 33.4522675], [-111.9274027, 33.4522371], [-111.9274338, 33.4522367], [-111.9274335, 33.4522249], [-111.9274386, 33.4522248], [-111.9274384, 33.4522165], [-111.9274334, 33.4522166], [-111.9274331, 33.452205], [-111.9273712, 33.4522059], [-111.927371, 33.4521995], [-111.9273425, 33.4521999], [-111.9273429, 33.4522201], [-111.9273251, 33.4522203], [-111.9273261, 33.4522693], [-111.9273426, 33.452269], [-111.9273438, 33.4523274], [-111.927306, 33.4523279], [-111.9273095, 33.4525002], [-111.92734, 33.4524998]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000002d0000007311df8959fb5bc028397183ebb9404002e3cfa659fb5bc08878358af6b94040b3846ba45bfb5bc0a6bff27bf6b940403607639f5bfb5bc02abeeb7df4b940401331804b5bfb5bc0e8fc6f80f4b9404019366f415bfb5bc0ba9ee8baf0b94040196481655bfb5bc026df11baf0b94040c56526625bfb5bc0d9470268efb94040c537143e5bfb5bc003c7af69efb9404054dbf2365bfb5bc0c26dc89aecb940400256fd005afb5bc028a902a4ecb9404079b70dfe59fb5bc04cb32f8febb940403161342b5bfb5bc07c37cc86ebb94040a8c244285bfb5bc0e7076465eab940409cb8663c5bfb5bc052488d64eab940408a7b87365bfb5bc0f45f3134e8b94040e983c0255bfb5bc0891f0835e8b9404060e5d0225bfb5bc0a8f63306e7b9404013d55b035bfb5bc03cb60a07e7b940407e1585025bfb5bc0a2670ea4e6b9404001c68e215bfb5bc00da837a3e6b940406c06b8205bfb5bc0cc5c8539e6b94040d1fcd6f35afb5bc0611c5c3ae6b940403d3d00f35afb5bc0d80a3fdde5b940409cd20b885afb5bc09649c3dfe5b940401f5503835afb5bc097c5c4e6e3b94040f5ec5e935afb5bc097c5c4e6e3b9404037aeda905afb5bc0d944c1e7e2b940401f0d4c135bfb5bc0864666e4e2b94040c0ed09125bfb5bc0ebf76981e2b9404013036e275bfb5bc057389380e2b940407e4397265bfb5bc0151bf33ae2b94040f58d9e115bfb5bc0aadac93be2b94040966e5c105bfb5bc0390b7bdae1b9404025d0bb0c5afb5bc075c707e2e1b940409010e50b5afb5bc03fe257ace1b94040376c5b9459fb5bc092e0b2afe1b9404061eb089659fb5bc0030c2659e2b94040a350604b59fb5bc02d8bd35ae2b940408b0e924f59fb5bc00e3edef5e3b9404002ccc69459fb5bc050ff59f3e3b940407f49cf9959fb5bc0d80a3fdde5b940409dd843fb58fb5bc0c0c870e1e5b940404af1f10959fb5bc07c37cc86ebb940407311df8959fb5bc028397183ebb94040",-111.92740606,33.45240153)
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
    segs=[(-22, -10,3.4),(-10,2,6.2),(2,14,3.4),(14,26,6.2),(26,38,3.4),(38,48,6.2)]
    for v0,v1,h in segs:
     s.walls(-4,9.0,v0,v1,0,h); flat(s,-4,9.0,v0,v1,h)  # east wall to footprint extent
    # Stage 2: openings/features
    for v0,v1,h in [(-22,-10,3.4),(-10,2,6.2),(2,14,3.4),(14,26,6.2),(26,38,3.4),(38,48,6.2)]:
     for t in (0.22,0.78):  # tall narrow windows, one per floor (not 5.5m slits)
      s.win(E(9.0,v0,v1),t,0.85,0.9,2.95); s.win(W(-4,v0,v1),t,0.85,0.9,2.95)
      if h>5: s.win(E(9.0,v0,v1),t,0.85,3.9,5.75); s.win(W(-4,v0,v1),t,0.85,3.9,5.75)
      for dv in (-0.28,0,0.28):  # iron grille bars over the east windows
       _panel(s,E(9.0,v0,v1),t,0.07,0.9,2.95,'trim',0.42,shift=dv)
     s.win(E(9.0,v0,v1),0.5,1.25,0.1,2.85,'door')  # recessed entry
     for dv in (-0.45,-0.15,0.15,0.45):  # wrought-iron gate bars in front of entry
      _panel(s,E(9.0,v0,v1),0.5,0.07,0.1,2.7,'trim',0.48,shift=dv)
     _panel(s,E(9.0,v0,v1),0.5,1.35,2.62,2.78,'trim',0.48)  # gate head rail
     s.box(8.95,9.28,(v0+v1)/2-0.85,(v0+v1)/2-0.68,0,3.05,mat='wall')  # entry recess cheeks
     s.box(8.95,9.28,(v0+v1)/2+0.68,(v0+v1)/2+0.85,0,3.05,mat='wall')
    # Stage 3: materials/refinement
    for v0,v1,h in [(-22,-10,3.4),(-10,2,6.2),(2,14,3.4),(14,26,6.2),(26,38,3.4),(38,48,6.2)]:
     s.band(-4,9.0,v0,v1,h-0.35,h,mat='trim')  # corbel/cornice roofline
    for v0 in (-18,-2,18,34):
     s.walls(-5.6,-4,v0,v0+7,0,2.7); flat(s,-5.6,-4,v0,v0+7,2.7)  # lower set-back garages inside footprint
     s.win(W(-5.6,v0,v0+7),0.5,3.4,0.15,2.3)  # garage door panel

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 6.6m from nomination/photo proportion and footprint height where plausible.",photo_credit="web sources cited in README; NPS PDF stub not digitized")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
