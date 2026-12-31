#!/usr/bin/env python3
"""Anderson, Martin, House (105 N 300 W, Brigham City).
Evidence: 1886/1901 one-and-one-half-story adobe-brick Victorian Eclectic cross-wing, scored plaster, classical details: cornice returns, quoins, Tuscan porch columns; 1901 side ell with truncated hip roof + covered porch faces east to 300 West (primary), 1886 hall-parlor gabled section is projecting wing facing 100 North, 2/2 double-hung sash, dormer. Contributing summer kitchen not modelled. Photos p.1 viewed.
MATCH: Point-in-footprint, score 90, 169 m2; nearer second candidate (166 m2 north, 5.8 m) rejected as neighbouring house/summer-kitchen lot building since NRHP point lies inside chosen footprint. Top accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="02001735"; NAME='Anderson, Martin, House'; GERS="74b2f15e-de6d-430a-96fd-22d6438d95b4"
ANG=0; EAVE=4.5; TOTAL=7.4
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.020831725, 41.513297525)
FOOTPRINTS=[
 {'gersId': '74b2f15e-de6d-430a-96fd-22d6438d95b4', 'version': 2, 'outline': [[-112.0207392, 41.5132474], [-112.0207366, 41.5133449], [-112.0209243, 41.5133476], [-112.0209268, 41.5132502], [-112.0207392, 41.5132474]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b16f82ca53015cc0e6e03e17b2c1444023b59abf53015cc0c1882249b5c14440450ce0d256015cc074bdc85fb5c1444009675cdd56015cc02ed5bb2eb2c14440b16f82ca53015cc0e6e03e17b2c14440",-112.020831725,41.513297525)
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
    s.box(U0,U1,V0,V1,0,0.6,mat='trim')
    s.walls(U0+0.8,CU+1.2,V0+0.8,V1-0.8,0.6,4.5)  # 1886 projecting wing
    s.walls(CU+0.6,U1-1.8,V0+1.4,V1-1.4,0.6,4.5)  # 1901 ell
    roof_gable_p(U0+0.8,CU+1.2,V0+0.8,V1-0.8,4.5,7.4,axis='u',over=0.5)
    roof_hip_p(CU+0.6,U1-1.8,V0+1.4,V1-1.4,4.5,6.9,2.2,over=0.5)  # truncated hip ell
    s.roof_shed_u(U1-1.9,U1-0.2,V0+1.8,V1-1.8,3.5,3.0,over=0.35)  # east porch
    W((U1-1.8,V0+1.4),(U1-1.8,V1-1.4),[0.5],1.1,0.6,2.95,'door')
    W((U1-1.8,V0+1.4),(U1-1.8,V1-1.4),[0.18,0.82],0.9,1.2,3.2)
    W((U0+0.8,V0+0.8),(U0+0.8,V1-0.8),[0.5],0.95,1.2,3.2); W((U0+0.8,V0+0.8),(U0+0.8,V1-0.8),[0.5],0.8,4.8,6.0)
    for t in (0.28,0.62,0.88): W((U0+0.8,V0+0.8),(U1-1.8,V0+0.8),[t],0.9,1.2,3.2); W((U0+0.8,V1-0.8),(U1-1.8,V1-0.8),[t],0.9,1.2,3.2)
    for v in (V0+2.2,CV,V1-2.2): s.column(U1-0.5,v,0.6,3.05,0.13)
    s.dormer(CU+2.6,V0+1.7,'S',4.4,w=1.1,h=1.25,depth=1.3)
    s.steps(((U1-0.2,V0+1.8),(U1-0.2,V1-1.8)),0.5,w=1.6,top=0.6,n=3)
    s.band(U0+0.8,U1-1.8,V0+0.8,V1-0.8,4.25,4.5,mat='trim',off=0.07)
    for u,v in ((U0+0.8,V0+0.8),(U0+0.8,V1-0.8),(U1-1.8,V0+1.4),(U1-1.8,V1-1.4)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0.6,4.5,mat='trim')  # quoins
    s.chimney(CU-1.6,CV,6.2,7.8,0.7,mat='wall')
    s.rail(((U1-0.5,V0+2.0),(U1-0.5,V1-2.0)),0.6,1.5,n=8)
    # Stage 5 fix: quoins, cornice returns, porch columns, dormer, sash.
    for u,v in ((U0+0.8,V0+0.8),(U0+0.8,V1-0.8),(U1-1.8,V0+1.4),(U1-1.8,V1-1.4)):
        for h in (0.9,1.9,2.9,3.9): s.box(u-0.3,u+0.3,v-0.3,v+0.3,h,h+0.55,mat='trim')  # alternating quoins
    s.box(U0+0.45,U0+1.15,V0+0.55,V0+1.9,4.5,4.85,mat='trim'); s.box(U0+0.45,U0+1.15,V1-1.9,V1-0.55,4.5,4.85,mat='trim')  # cornice returns
    s.box(U1-2.0,U1-0.15,V0+1.65,V1-1.65,3.28,3.55,mat='roof')  # east porch roof
    for v in (V0+2.2,CV,V1-2.2): s.column(U1-0.5,v,0.6,3.32,0.18)  # Tuscan columns
    s.dormer(CU+2.6,V0+1.55,'S',4.35,w=1.35,h=1.45,depth=1.5)
    for t in (0.28,0.62,0.88): W((U0+0.8,V0+0.8),(U1-1.8,V0+0.8),[t],0.95,1.15,3.3); W((U0+0.8,V1-0.8),(U1-1.8,V1-0.8),[t],0.95,1.15,3.3)
    W((U1-1.8,V0+1.4),(U1-1.8,V1-1.4),[0.18,0.82],0.95,1.15,3.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.5/ridge 7.4 m from photo proportion (1.5 stories); Overture height 4.40 m close to eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
