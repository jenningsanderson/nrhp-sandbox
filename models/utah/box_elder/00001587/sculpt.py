#!/usr/bin/env python3
"""Glover, William and Nettie, House (106 West 100 North, Brigham).
Evidence: 1904 one-and-one-half-story brick Victorian Eclectic central-block-with-projecting-bays house on coursed-ashlar stone foundation; central block hipped roof with crest/hip-knobs, two corbelled brick chimneys, gabled bays projecting south (front, shingled gable, arched window) and east, south porch under bellcast extension of main roof, 1/1 double-hung and fixed-pane windows. Photos p.1 viewed.
MATCH: Point-in-footprint, score 90, 149 m2, margin 62.5; top candidate accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="00001587"; NAME='Glover, William and Nettie, House'; GERS="a97504fa-0489-4b83-ac4c-33db46de2653"
ANG=0; EAVE=4.6; TOTAL=7.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.017636075, 41.51311135)
FOOTPRINTS=[
 {'gersId': 'a97504fa-0489-4b83-ac4c-33db46de2653', 'version': 2, 'outline': [[-112.0177033, 41.5130504], [-112.0175733, 41.5130478], [-112.0175688, 41.5131723], [-112.0176989, 41.5131749], [-112.0177033, 41.5130504]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000000a2050d22015cc09099b0a2abc144401932c3eb1f015cc07324e18cabc14440855be3d81f015cc047db42a1afc14440362b91fa21015cc0655012b7afc1444000a2050d22015cc09099b0a2abc14440",-112.017636075,41.51311135)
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
    s.box(U0,U1,V0,V1,0,0.7,mat='trim')
    s.walls(U0+0.8,U1-0.8,V0+1.8,V1-0.6,0.7,4.6)
    s.walls(CU-2.2,CU+1.4,V0+0.2,V0+2.6,0.7,4.3)  # south gabled bay
    s.walls(U1-2.4,U1-0.2,CV-0.4,CV+3.2,0.7,4.3)  # east gabled bay
    roof_hip_p(U0+0.8,U1-0.8,V0+1.8,V1-0.6,4.6,7.0,2.6,over=0.55)
    roof_gable_p(CU-2.2,CU+1.4,V0+0.2,V0+2.6,4.3,6.4,axis='v',over=0.45)
    roof_gable_p(U1-2.4,U1-0.2,CV-0.4,CV+3.2,4.3,6.2,axis='u',over=0.45)
    s.roof_shed_v(CU+1.6,U1-0.6,V0+0.4,V0+2.2,3.1,3.9,over=0.4)  # bellcast porch roof
    W((CU+1.6,V0+1.9),(U1-0.8,V0+1.9),[0.45],1.1,0.7,3.0,'door')
    W((CU-2.2,V0+0.2),(CU+1.4,V0+0.2),[0.5],1.2,1.2,3.2); W((CU-2.2,V0+0.2),(CU+1.4,V0+0.2),[0.5],0.8,4.5,5.7,'arch')
    W((U1-0.2,CV-0.4),(U1-0.2,CV+3.2),[0.5],1.0,1.2,3.2)
    for t in (0.25,0.6,0.88): W((U0+0.8,V0+1.8),(U1-0.8,V0+1.8),[t],0.9,1.3,3.3); W((U0+0.8,V1-0.6),(U1-0.8,V1-0.6),[t],0.9,1.3,3.3)
    W((U0+0.8,V0+1.8),(U0+0.8,V1-0.6),[0.35,0.75],0.9,1.3,3.3)
    for u in (CU+2.0,CU+3.6): s.column(u,V0+0.7,0.7,3.15,0.13)
    s.steps(((CU+1.6,V0+0.4),(U1-0.6,V0+0.4)),0.45,w=1.6,top=0.7,n=3)
    s.chimney(CU-1.8,CV+1.6,6.0,8.0,0.75,mat='wall'); s.chimney(CU+2.2,CV-0.6,6.0,8.0,0.75,mat='wall')
    s.band(U0+0.8,U1-0.8,V0+1.8,V1-0.6,4.35,4.6,mat='trim',off=0.07)
    s.rail(((CU+1.8,V0+0.7),(U1-0.7,V0+0.7)),0.7,1.6,n=6)
    for u in (CU-1.2,CU+0.4): s.box(u-0.12,u+0.12,CV-0.12,CV+0.12,7.55,7.95,mat='trim')  # hip knobs/crest
    # Stage 5 fix: projecting bays, bellcast porch, crest knobs, chimneys.
    s.walls(CU-2.2,CU+1.4,V0-0.15,V0+2.6,0.7,4.3); s.walls(U1-2.4,U1+0.15,CV-0.4,CV+3.2,0.7,4.3)  # bays project clear
    W((CU-2.2,V0-0.15),(CU+1.4,V0-0.15),[0.28,0.72],0.85,1.2,3.3); W((U1+0.15,CV-0.4),(U1+0.15,CV+3.2),[0.28,0.72],0.85,1.2,3.3)  # fixed-pane pairs
    s.roof_shed_v(CU+1.5,U1-0.4,V0+0.15,V0+2.3,2.95,3.85,over=0.45)  # bellcast porch extension
    for u in (CU+2.0,CU+3.6,U1-0.75): s.column(u,V0+0.55,0.7,3.0,0.17)
    for u in (CU-1.6,CU-0.4,CU+0.8): s.box(u-0.17,u+0.17,CV-0.17,CV+0.17,6.95,7.5,mat='trim')  # crest/hip knobs
    s.chimney(CU-1.8,CV+1.6,6.2,8.15,0.85,mat='wall'); s.chimney(CU+2.2,CV-0.6,6.2,8.15,0.85,mat='wall')  # corbelled chimneys
    for h in (4.55,5.05,5.55): s.box(CU-2.05,CU+1.25,V0-0.28,V0-0.02,h,h+0.13,mat='trim')  # shingled south gable
    W((U0+0.8,V0+1.8),(U0+0.8,V1-0.6),[0.55],0.9,1.3,3.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/ridge 7.6 m from photo proportion (1.5 stories, steep hip); Overture height 3.95 m ML rejected as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
