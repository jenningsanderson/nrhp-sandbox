#!/usr/bin/env python3
"""Brigham City Fire Station/City Hall (6 N. Main St., Brigham City).
Evidence: 1909/1935 Brigham City Fire Station/City Hall: rectangular two-story brick, hip roof, Spanish Colonial Revival; symmetrical west facade central projecting pavilion with curvilinear gabled parapet, paired double-hung windows either side second story, squared first-story openings (1935), red brick with white corner blocks/cast concrete trim, small one-story rear addition flat roof stepped parapet round-arched openings, north side five windows each story, south seven above. Historic photo p.1 viewed (1910 west side, bell tower since removed - not modelled).
MATCH: Point-in-footprint named 'Municipal Building', score 90, 239 m2, margin 60.6; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="88000389"; NAME='Brigham City Fire Station/City Hall'; GERS="2101efa0-60e5-4d90-954a-fabb5e975939"
ANG=0; EAVE=7.4; TOTAL=9.6
WALL=[0.58, 0.32, 0.25, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01536477142858, 41.510664500000004)
FOOTPRINTS=[
 {'gersId': '2101efa0-60e5-4d90-954a-fabb5e975939', 'version': 2, 'outline': [[-112.0155282, 41.5107197], [-112.0155302, 41.5106192], [-112.015436, 41.5106181], [-112.0152871, 41.5106165], [-112.0152858, 41.510681], [-112.0152434, 41.5106805], [-112.0152427, 41.5107165], [-112.0155282, 41.5107197]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000080000009ccafd69fe005cc023765c435fc144406c466172fe005cc0d75a4ef85bc1444096cb46e7fc005cc0721f14ef5bc144403ea3be76fa005cc02426a8e15bc14440f7c54a71fa005cc023d8b8fe5dc14440b61e74bff9005cc03b1a87fa5dc144402d8084bcf9005cc0888384285fc144409ccafd69fe005cc023765c435fc14440",-112.01536477142858,41.510664500000004)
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
    s.box(U0,U1,V0,V1,0,0.5,mat='trim')
    s.walls(U0+2.6,U1-1.0,V0+0.7,V1-0.7,0.5,7.4)
    s.walls(U0+1.2,U0+3.2,CV-2.2,CV+2.2,0.5,8.2)  # central pavilion west
    roof_hip_p(U0+2.6,U1-1.0,V0+0.7,V1-0.7,7.4,9.6,3.2,over=0.55)
    s.pyramid(U0+2.2,CV,1.35,2.5,8.2,9.7,mat='wall')  # curvilinear parapet suggestion
    s.walls(U1-2.8,U1-0.4,V0+1.4,V1-1.4,0.5,3.8); s.box(U1-3.0,U1-0.2,V0+1.2,V1-1.2,3.8,4.2,mat='roof')  # rear addition
    W((U0+1.2,CV-2.2),(U0+1.2,CV+2.2),[0.5],1.6,0.5,3.4,'door'); W((U0+1.2,CV-2.2),(U0+1.2,CV+2.2),[0.5],1.2,4.6,6.9,'arch')
    W((U0+2.6,V0+0.7),(U0+2.6,CV-2.2),[0.35,0.7],0.95,4.6,6.9); W((U0+2.6,CV+2.2),(U0+2.6,V1-0.7),[0.3,0.65],0.95,4.6,6.9)
    W((U0+2.6,V0+0.7),(U0+2.6,CV-2.2),[0.5],1.1,1.2,3.4); W((U0+2.6,CV+2.2),(U0+2.6,V1-0.7),[0.5],1.1,1.2,3.4)
    for t in (0.14,0.32,0.5,0.68,0.86): W((U0+2.6,V1-0.7),(U1-1.0,V1-0.7),[t],0.95,1.2,3.4); W((U0+2.6,V1-0.7),(U1-1.0,V1-0.7),[t],0.95,4.6,6.9)  # north five each story
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92): W((U0+2.6,V0+0.7),(U1-1.0,V0+0.7),[t],0.85,4.6,6.9)  # south seven above
    W((U0+2.6,V0+0.7),(U1-1.0,V0+0.7),[0.78],1.05,0.5,3.2,'door')
    s.steps(((U0+0.9,CV-2.2),(U0+0.9,CV+2.2)),0.5,w=2.0,top=0.5,n=3)
    s.band(U0+2.6,U1-1.0,V0+0.7,V1-0.7,7.05,7.4,mat='trim',off=0.09)
    for v in (V0+0.9,V1-0.9): s.box(U0+2.35,U0+2.85,v-0.3,v+0.3,0.5,7.4,mat='trim')  # white corner blocks
    s.chimney(CU+2.0,CV,8.4,9.9,0.7,mat='wall')
    # Stage 5 fix: projecting pavilion + curvilinear parapet, trim, counts.
    s.walls(U0+0.55,U0+3.2,CV-2.35,CV+2.35,0.5,8.35)  # pavilion projects west
    s.box(U0+0.45,U0+1.5,CV-2.5,CV+2.5,8.3,8.85,mat='wall')  # curvilinear gabled parapet, stepped
    s.box(U0+0.45,U0+1.5,CV-1.7,CV+1.7,8.85,9.4,mat='wall')
    s.box(U0+0.45,U0+1.5,CV-0.85,CV+0.85,9.4,10.0,mat='wall')
    s.cyl(U0+0.95,CV,0.55,9.85,10.35,mat='trim',seg=10)  # parapet crest
    W((U0+0.55,CV-2.35),(U0+0.55,CV+2.35),[0.5],1.7,0.5,3.45,'door'); W((U0+0.55,CV-2.35),(U0+0.55,CV+2.35),[0.5],1.3,4.6,6.95,'arch')
    for seg in (((U0+2.6,V0+0.7),(U0+2.6,CV-2.2)),((U0+2.6,CV+2.2),(U0+2.6,V1-0.7))):
        W(seg[0],seg[1],[0.3,0.52,0.74],0.8,4.6,6.95)  # paired second-story windows either side
        W(seg[0],seg[1],[0.42],1.2,1.15,3.45)  # squared first-story openings
    for v in (V0+0.9,V1-0.9):
        for h in (0.7,2.2,3.7,5.2,6.7): s.box(U0+2.28,U0+2.92,v-0.38,v+0.38,h,h+0.8,mat='trim')  # white corner blocks
    s.band(U0+2.6,U1-1.0,V0+0.7,V1-0.7,3.55,3.9,mat='trim',off=0.12)  # cast trim band
    for t in (0.14,0.32,0.5,0.68,0.86): W((U0+2.6,V0+0.7),(U1-1.0,V0+0.7),[t],0.95,1.2,3.4)  # south first-story rhythm
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4/hip ridge 9.6 m from photo proportion (two stories); Overture height 3.20 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
