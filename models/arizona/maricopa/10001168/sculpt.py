#!/usr/bin/env python3
"""Morgan, David--Bronson, Earl A., House (10001168), 8030 N Central Ave, Phoenix.
Evidence: Morgan-Bronson House 1927 Moderne/Pueblo, Section 7 read: one-story stucco adobe U-plan courtyard, flat roof low parapets varying heights, front/east facade ~60ft undulating bays, prominent tile-trimmed chimney, small deeply recessed high windows. Footprint 658m2/49m merged with guesthouse+carport west; modelled documented main house at east end, shrink flagged.
MATCH: nearest 14.3m score 25.7 assumptive identity_held; merged footprint shrunk to documented 60ft frontage Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east / v north (angle 0 deg), ranges hand-specified within footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10001168"; NAME="Morgan, David--Bronson, Earl A., House"; GERS="e6e8cfc0-4234-4149-8dd5-5627b2945cc2"
ANG=0; EAVE=3.6; TOTAL=5.2
WALL=[0.9, 0.85, 0.76, 1]; ROOF=[0.85, 0.81, 0.74, 1]; ACCENT=[0.08,0.11,0.15,1]; TEXTURE="stucco"
ANCHOR=(-112.07454011,33.55423871)
FOOTPRINTS=[{'gersId': 'e6e8cfc0-4234-4149-8dd5-5627b2945cc2', 'version': 2, 'outline': [[-112.0743761, 33.5542095], [-112.0743392, 33.55421], [-112.0743404, 33.5542786], [-112.0743699, 33.5542782], [-112.0743709, 33.5543299], [-112.0744253, 33.5543292], [-112.0744791, 33.5543286], [-112.0744798, 33.5543641], [-112.0745286, 33.5543635], [-112.074528, 33.5543273], [-112.0745651, 33.5543268], [-112.0745633, 33.5542281], [-112.0745977, 33.5542277], [-112.0745983, 33.5542634], [-112.0746953, 33.5542622], [-112.0746945, 33.5542152], [-112.0748684, 33.5542131], [-112.0748666, 33.5541068], [-112.0747162, 33.5541087], [-112.0747173, 33.55417], [-112.0745655, 33.5541719], [-112.0745651, 33.5541497], [-112.0744381, 33.5541513], [-112.0744385, 33.5541766], [-112.0743755, 33.5541774], [-112.0743761, 33.5542095]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a000000a846f993c2045cc0f6d03e56f0c64040e43334f9c1045cc0de8e705af0c6404061b13cfec1045cc0b4efe599f2c64040a213f879c2045cc060f18a96f2c640408bd1297ec2045cc0f4d83b48f4c64040ae5f5562c3045cc0e29b5c42f4c6404013affc43c4045cc0651e543df4c640409c4dec46c4045cc0cac91f67f5c6404077e79a13c5045cc04d4c1762f5c64040b9a81611c5045cc0d6636c32f4c64040127bb2acc5045cc0eea53a2ef4c64040d6be25a5c5045cc01a0346f2f0c64040d6766e35c6045cc0c604ebeef0c6404095b5f237c6045cc0552f641af2c640408eaacbcec7045cc05a345310f2c640403bac70cbc7045cc01a790f86f0c640403f60d4a4ca045cc0e4c17174f0c6404003a4479dca045cc0e03ebcf8ecc64040cfde7426c8045cc0ec76ac08edc6404082fc112bc8045cc05036e50aefc640403cfa5faec5045cc05c6ed51aefc64040127bb2acc5045cc04b4b9b60eec64040e3440598c3045cc09844076eeec640400dc4b299c3045cc0af9a4242efc64040ea077591c2045cc05697f848efc64040a846f993c2045cc0f6d03e56f0c64040",-112.07454011,33.55423871)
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
    s.walls(8,18,-10,10,0,EAVE); flat(s,8,18,-10,10,EAVE)
    s.walls(-2,8,4,10,0,3.3); flat(s,-2,8,4,10,3.3)
    s.walls(-2,8,-10,-4,0,3.3); flat(s,-2,8,-10,-4,3.3)
    # Stage 2: openings/features
    s.win(E(18,-10,10),0.5,1.5,0.1,2.7,'door')
    # Small deeply recessed high windows on the undulating east bays, paired
    # casements, no overlapping openings; trim frame proud, glass recessed.
    for v in (-7,-3,3,7):
     for dv in (-0.42,0.42):
      s.win(E(18.25,v-0.9,v+0.9),(0.9-dv)/1.8,0.58,2.05,2.95)
     _panel(s,E(18.25,v-0.9,v+0.9),0.5,1.7,3.02,3.2,'trim',0.22)  # faux lintel
    for t in (0.3,0.7):  # courtyard faces of the U ranges
     s.win(S(-2,8,4),t,1.2,1.0,2.6); s.win(N(-2,8,-4),t,1.2,1.0,2.6)
    for t in (0.25,0.55,0.85):
     s.win(N(-2,8,10),t,1.2,1.1,2.6); s.win(S(-2,8,-10),t,1.2,1.1,2.6)
    # Stage 3: materials/refinement
    s.chimney(13,0,3.6,5.2,1.0,mat='wall')  # prominent chimney seated on flat roof
    s.box(12.38,13.62,-0.62,0.62,4.72,4.95,mat='roof')  # tile trim band on chimney
    s.band(8,18,-10,10,3.3,3.6,mat='trim')
    for v in (-7,-3,3,7): s.box(17.9,18.25,v-0.9,v+0.9,0,3.3,mat='wall')  # undulating bays

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.2m from nomination/photo proportion and footprint height where plausible.",photo_credit="NRHP nomination Text PDF (Section 7/photos in text)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
