#!/usr/bin/env python3
"""Garland Carnegie Library (86 W. Factory St., Garland).
Evidence: 1914 Garland Carnegie Library: one-story brick rectangular building, raised basement, flat roof, Classical Revival: symmetrical five-bay south facade with projecting central entrance pavilion, Ionic-variant pilasters, pronounced dentilled cornice + parapet, two-pane windows with four-pane transoms, ends two bays with oblong three-part windows, rear five bays. Photo p.1 viewed (SE corner).
MATCH: Top candidate 0.2 m, score 39.8, 194 m2 22.8x8.6 m, margin 10.2; long rectangle converges with five-bay library. Accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="84000146"; NAME='Garland Carnegie Library'; GERS="c965bd57-acf1-471a-bd77-bad64b627520"
ANG=0; EAVE=5.4; TOTAL=6.2
WALL=[0.62, 0.4, 0.3, 1]; ROOF=[0.42, 0.4, 0.37, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.16376645, 41.741241099999996)
FOOTPRINTS=[
 {'gersId': 'c965bd57-acf1-471a-bd77-bad64b627520', 'version': 5, 'outline': [[-112.1636309, 41.7412021], [-112.163631, 41.7412801], [-112.1639019, 41.7412801], [-112.163902, 41.7412021], [-112.1636309, 41.7412021]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005d07bded780a5cc0ff9cddb5dfde4440276728ee780a5cc07a562d44e2de44402510655e7d0a5cc07a562d44e2de4440ef6fd05e7d0a5cc0ff9cddb5dfde44405d07bded780a5cc0ff9cddb5dfde4440",-112.16376645,41.741241099999996)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_ut10_panelized',False):
        install_panelization(Builder,[True,2.4]); Builder._ut10_panelized=True  # stage-5: panelize large planes so openings/bays read
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage-5: panelized roof planes (identical geometry, subdivided so
    # towers/openings are not swallowed by single-triangle painter sorting).
    def _pt(u, v, h):
        x, y = T(u, v); return [x, h, -y]
    def _quad(mat, a, b, c, d):
        n = max(1, int(max(math.dist(a, b), math.dist(d, c)) / 2.2))
        m = max(1, int(max(math.dist(a, d), math.dist(b, c)) / 2.2))
        def mix(i, j):
            p = [a[k]*(1-i/n)*(1-j/m) + b[k]*(i/n)*(1-j/m) + c[k]*(i/n)*(j/m)
                 + d[k]*(1-i/n)*(j/m) for k in range(3)]
            return _pt(p[0], p[1], p[2])
        for i in range(n):
            for j in range(m):
                s.B.g.quad(mat, mix(i, j), mix(i+1, j), mix(i+1, j+1), mix(i, j+1), u=3, v=2)
    def _tri(mat, a, b, c):
        n = max(1, int(max(math.dist(a, b), math.dist(b, c), math.dist(c, a)) / 2.2))
        def mix(i, j):
            p = [(a[k]*(n-i-j) + b[k]*i + c[k]*j) / n for k in range(3)]
            return _pt(p[0], p[1], p[2])
        for i in range(n):
            for j in range(n-i):
                s.B.g.triangle(mat, mix(i, j), mix(i+1, j), mix(i, j+1))
                if i+j < n-1:
                    s.B.g.triangle(mat, mix(i+1, j), mix(i+1, j+1), mix(i, j+1))
    def roof_gable_p(u0, u1, v0, v1, eave, ridge, axis="u", over=0.3, mat="roof", gable="wall"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if axis == "u":
            vm = (v0+v1)/2
            _quad(mat, (u0, v0, eave), (u1, v0, eave), (u1, vm, ridge), (u0, vm, ridge))
            _quad(mat, (u1, v1, eave), (u0, v1, eave), (u0, vm, ridge), (u1, vm, ridge))
            for u in (u0+over, u1-over):
                _tri(gable, (u, v0+over, eave), (u, v1-over, eave), (u, vm, ridge))
        else:
            um = (u0+u1)/2
            _quad(mat, (u1, v0, eave), (u1, v1, eave), (um, v1, ridge), (um, v0, ridge))
            _quad(mat, (u0, v1, eave), (u0, v0, eave), (um, v0, ridge), (um, v1, ridge))
            for v in (v0+over, v1-over):
                _tri(gable, (u0+over, v, eave), (u1-over, v, eave), (um, v, ridge))
    def roof_hip_p(u0, u1, v0, v1, eave, ridge, inset, over=0.3, mat="roof"):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        if (u1-u0) >= (v1-v0):
            vm = (v0+v1)/2; a, b = u0+inset, u1-inset
            _quad(mat, (u0, v0, eave), (u1, v0, eave), (b, vm, ridge), (a, vm, ridge))
            _quad(mat, (u1, v1, eave), (u0, v1, eave), (a, vm, ridge), (b, vm, ridge))
            _tri(mat, (u1, v0, eave), (u1, v1, eave), (b, vm, ridge))
            _tri(mat, (u0, v1, eave), (u0, v0, eave), (a, vm, ridge))
        else:
            um = (u0+u1)/2; a, b = v0+inset, v1-inset
            _quad(mat, (u1, v0, eave), (u1, v1, eave), (um, b, ridge), (um, a, ridge))
            _quad(mat, (u0, v1, eave), (u0, v0, eave), (um, a, ridge), (um, b, ridge))
            _tri(mat, (u0, v1, eave), (u1, v1, eave), (um, b, ridge))
            _tri(mat, (u1, v0, eave), (u0, v0, eave), (um, a, ridge))
    s.box(U0,U1,V0,V1,0,1.15,mat='trim')
    s.walls(U0+0.5,U1-0.5,V0+0.4,V1-0.4,1.15,5.4)
    s.walls(CU-2.3,CU+2.3,V0-0.15,V0+1.5,1.15,5.6)  # central pavilion south
    s.box(U0+0.2,U1-0.2,V0+0.1,V1-0.1,5.4,5.9,mat='roof')  # parapet/flat roof
    s.pyramid(CU,V0+0.65,2.7,1.15,5.6,6.35,mat='trim')  # pavilion pediment suggestion
    W((CU-2.3,V0-0.15),(CU+2.3,V0-0.15),[0.5],1.7,1.15,4.2,'door')
    W((U0+0.5,V0+0.4),(CU-2.3,V0+0.4),[0.28,0.72],1.35,1.9,4.55); W((CU+2.3,V0+0.4),(U1-0.5,V0+0.4),[0.28,0.72],1.35,1.9,4.55)  # five bays
    for t in (0.14,0.32,0.5,0.68,0.86): W((U0+0.5,V1-0.4),(U1-0.5,V1-0.4),[t],1.25,1.9,4.55)
    W((U0+0.5,V0+0.4),(U0+0.5,V1-0.4),[0.32,0.68],1.15,1.9,4.55); W((U1-0.5,V0+0.4),(U1-0.5,V1-0.4),[0.32,0.68],1.15,1.9,4.55)
    s.steps(((CU-2.3,V0-0.35),(CU+2.3,V0-0.35)),0.5,w=2.6,top=1.15,n=5)
    for u in (U0+1.4,U0+5.2,CU-2.5,CU+2.5,U1-5.2,U1-1.4): s.box(u-0.34,u+0.34,V0+0.08,V0+0.52,1.15,5.35,mat='trim'); s.box(u-0.48,u+0.48,V0+0.02,V0+0.56,5.0,5.35,mat='trim')  # pilasters+capitals
    s.band(U0+0.5,U1-0.5,V0+0.4,V1-0.4,5.02,5.4,mat='trim',off=0.1)  # dentilled cornice
    s.brackets(((U0+0.8,V0+0.25),(U1-0.8,V0+0.25)),5.0,n=16)
    # Stage 5 fix: projecting pavilion, pilasters, cornice/parapet, stair.
    s.walls(CU-2.4,CU+2.4,V0-0.75,V0+1.5,1.15,5.7)  # central pavilion projects south
    s.pyramid(CU,V0+0.35,2.85,1.35,5.7,6.5,mat='trim')
    W((CU-2.4,V0-0.75),(CU+2.4,V0-0.75),[0.5],1.8,1.15,4.3,'door')
    for u in (U0+1.4,U0+5.2,CU-2.6,CU+2.6,U1-5.2,U1-1.4):
        s.box(u-0.4,u+0.4,V0+0.02,V0+0.58,1.15,5.4,mat='trim'); s.box(u-0.56,u+0.56,V0-0.04,V0+0.62,4.95,5.4,mat='trim')  # Ionic-variant pilasters+capitals
    s.band(U0+0.5,U1-0.5,V0+0.4,V1-0.4,4.98,5.45,mat='trim',off=0.16)  # dentilled cornice
    s.brackets(((U0+0.8,V0+0.2),(U1-0.8,V0+0.2)),4.98,n=22)
    s.box(U0+0.2,U1-0.2,V0+0.1,V1-0.1,5.45,5.95,mat='roof')  # parapet, flat roof stays flat
    for seg in (((U0+0.5,V0+0.4),(CU-2.3,V0+0.4)),((CU+2.3,V0+0.4),(U1-0.5,V0+0.4))):
        W(seg[0],seg[1],[0.28,0.72],1.45,1.85,4.6); W(seg[0],seg[1],[0.28,0.72],1.45,4.62,4.95)  # five-bay two-pane + transoms
    W((U0+0.5,V0+0.4),(U0+0.5,V1-0.4),[0.32,0.68],1.3,1.85,4.6); W((U1-0.5,V0+0.4),(U1-0.5,V1-0.4),[0.32,0.68],1.3,1.85,4.6)  # end three-part windows
    s.steps(((CU-2.4,V0-0.95),(CU+2.4,V0-0.95)),0.5,w=3.4,top=1.15,n=6)  # centred broad stair
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 5.4, total 6.2 m from photo (one story, raised basement); Overture height 5.34 m matches.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
