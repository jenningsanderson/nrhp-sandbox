#!/usr/bin/env python3
"""Temple Beth Israel (11000043), 122 E Culver St, Phoenix.
Evidence: Temple Beth Israel 1921 Romanesque Revival + 1936 classroom wing + 1957 Fellowship Hall, Section 7 read: stucco over brick, U-plan, Main Hall gabled front with arched central entry, parapet gable with projecting arches/tiles, lancet pair with iron grilles, circular windows, large wood windows sides. Footprint merges all three episodes.
MATCH: score 90 point-in-footprint margin 87; merged complex footprint, identity confident Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east / v north (angle 0 deg), ranges hand-specified within footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000043"; NAME="Temple Beth Israel"; GERS="25bb116a-b92f-4cea-8dc3-486cd8e53e64"
ANG=0; EAVE=6.5; TOTAL=9.2
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.58, 0.4, 0.32, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="stucco"
ANCHOR=(-112.07173668,33.46297977)
FOOTPRINTS=[{'gersId': '25bb116a-b92f-4cea-8dc3-486cd8e53e64', 'version': 2, 'outline': [[-112.0716336, 33.4630517], [-112.0715016, 33.4630516], [-112.0715016, 33.4631507], [-112.0716326, 33.4631508], [-112.0716326, 33.4631406], [-112.0719276, 33.4631408], [-112.0719276, 33.4630091], [-112.0718776, 33.463009], [-112.0718776, 33.4629538], [-112.0719436, 33.4629538], [-112.0719436, 33.4628015], [-112.0718536, 33.4628014], [-112.0718536, 33.4629049], [-112.0718286, 33.4629049], [-112.0718286, 33.4628], [-112.0717126, 33.4627999], [-112.0717126, 33.462951], [-112.0716926, 33.462951], [-112.0716926, 33.4630042], [-112.0716456, 33.4630042], [-112.0716456, 33.4629723], [-112.0715906, 33.4629722], [-112.0715906, 33.4630175], [-112.0716336, 33.4630176], [-112.0716336, 33.4630517]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000019000000dd5218a595045cc0b9ed314745bb40402667727b93045cc0242e5b4645bb40402667727b93045cc04ccfaa8548bb4040f594e6a095045cc0e18e818648bb4040f594e6a095045cc09439f13048bb4040816b38769a045cc0bdb89e3248bb4040816b38769a045cc00d20d7e143bb4040285481a499045cc0786000e143bb4040285481a499045cc08b47f31142bb4040044a54b99a045cc08b47f31142bb4040044a54b99a045cc016855d143dbb40406486d73f99045cc081c586133dbb40406486d73f99045cc03e54bf7740bb4040b8fafbd698045cc03e54bf7740bb4040b8fafbd698045cc05e4bc8073dbb404083ed71f096045cc0c98bf1063dbb404083ed71f096045cc0435376fa41bb404060178f9c96045cc0435376fa41bb404060178f9c96045cc09074bcb843bb4040bf396dd795045cc09074bcb843bb4040bf396dd795045cc019ba23ad42bb4040dd6cbdf094045cc085fa4cac42bb4040dd6cbdf094045cc0e3fc4d2844bb4040dd5218a595045cc078bc242944bb4040dd5218a595045cc0b9ed314745bb4040",-112.07173668,33.46297977)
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
    s.walls(-18.8,2,-19.5,8,0,EAVE); s.roof_gable(-18.8,2,-19.5,8,EAVE,9.0,axis='v',over=0.25)
    s.walls(6,21.4,-19.5,6,0,5.2); s.roof_gable(6,21.4,-19.5,6,5.2,7.2,axis='v',over=0.25)
    s.walls(-14,16,8,18.5,0,4.4); flat(s,-14,16,8,18.5,4.4)  # Fellowship Hall, pale flat roof behind parapet
    # Stage 2: openings/features
    s.win(S(-18.8,2,-19.5),0.5,2.0,0.1,3.6,'arch')  # arched central entry
    for t in (0.36,0.64):  # lancet pair with iron grilles
     s.win(S(-18.8,2,-19.5),t,1.05,3.8,6.35,'arch')
     for dv in (-0.3,0,0.3): _panel(s,S(-18.8,2,-19.5),t,0.07,3.8,6.1,'trim',0.42,shift=dv)
    s.win(S(-18.8,2,-19.5),0.5,1.25,6.85,8.1,'disc')  # circular window in parapet gable
    for t in (0.18,0.42,0.66,0.88):  # tall arched tripartite side windows
     for dt in (-0.032,0,0.032):
      s.win(W(-18.8,-19.5,8),t+dt,0.72,1.5,5.35,'arch')
      s.win(E(21.4,-19.5,6),t+dt,0.68,1.35,4.45,'arch')
    s.win(S(6,21.4,-19.5),0.5,1.6,0.1,3.0,'arch')
    for t in (0.2,0.8): s.win(S(6,21.4,-19.5),t,1.4,1.4,4.2,'arch')
    for t in (0.25,0.55,0.85): s.win(N(-14,16,18.5),t,1.7,1.2,3.6)  # Fellowship Hall windows
    # Stage 3: materials/refinement
    s.band(-18.8,2,-19.5,8,6.2,6.5,mat='trim')
    # Parapet gable on the south front: stepped wall parapet following the
    # gable, projecting arch trim and tile panels below its coping.
    for k in range(7):
     u=-15.5+k*2.35; hh=6.55+ (2.35-abs(k-3)*0.62)
     s.box(u-1.18,u+1.18,-19.72,-19.42,6.5,min(9.15,hh),mat='wall')
    for u in (-14.4,-12.0,-9.6,-7.2,-4.8,-2.4):  # projecting arches (trim panels)
     _panel(s,S(-18.8,2,-19.5),(2-u)/20.8,1.15,5.55,6.42,'trim',0.22)
     _panel(s,S(-18.8,2,-19.5),(2-u)/20.8,0.78,5.68,6.3,'roof',0.34)  # tile infill
    s.box(-10.2,-6.6,-19.45,-19.0,0,0.32,mat='trim')  # entry steps inside footprint

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.2m from nomination/photo proportion and footprint height where plausible.",photo_credit="NRHP nomination Text PDF (Section 7/photos in text)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
