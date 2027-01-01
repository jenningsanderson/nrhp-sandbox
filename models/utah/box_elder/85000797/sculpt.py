#!/usr/bin/env python3
"""Bear River High School Science Building (1450 S. Main St., Garland).
Evidence: 1935-36 Bear River High School Science Building: two-story PWA Moderne red-brick rectangular box, pronounced central bay on principal (east) facade, decorative belt courses above both window rows, low parapet with concrete cap broken by castellations, ogee arch over recessed entrance with plaque + geometric relief. Heating plant/additions not modelled. Photo p.1 viewed (SE corner).
MATCH: Top candidate 4.2 m, score 35.8, 201 m2 10x21.2 m, margin 8.7; huge named high-school footprint (14,598 m2) and gym rejected as campus buildings, science-building-sized rectangle accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85000797"; NAME='Bear River High School Science Building'; GERS="08048452-a040-4189-855d-527c79d46327"
ANG=0; EAVE=7.6; TOTAL=8.4
WALL=[0.56, 0.32, 0.25, 1]; ROOF=[0.42, 0.4, 0.37, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.16271485, 41.7256671)
FOOTPRINTS=[
 {'gersId': '08048452-a040-4189-855d-527c79d46327', 'version': 4, 'outline': [[-112.162775, 41.7257613], [-112.16277, 41.7255712], [-112.1626547, 41.7255729], [-112.1626597, 41.725763], [-112.162775, 41.7257613]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cf66d5e76a0a5cc0ea190cbfe5dc444046b1dcd26a0a5cc0b1755f84dfdc44409b4242ef680a5cc0942ea292dfdc444024f83a04690a5cc0ccd24ecde5dc4440cf66d5e76a0a5cc0ea190cbfe5dc4440",-112.16271485,41.7256671)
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
    s.walls(U0+0.5,U1-0.9,V0+0.6,V1-0.6,0.5,7.6)
    s.walls(U1-1.7,U1-0.3,CV-2.6,CV+2.6,0.5,8.0)  # pronounced central bay east
    s.box(U0+0.2,U1-0.6,V0+0.3,V1-0.3,7.6,8.05,mat='roof')  # parapet cap
    W((U1-0.3,CV-2.6),(U1-0.3,CV+2.6),[0.5],1.8,0.5,3.4,'arch')  # ogee-arch entrance
    W((U1-0.3,CV-2.6),(U1-0.3,CV+2.6),[0.5],1.3,4.6,6.9)
    for t in (0.12,0.3,0.7,0.88): W((U1-0.9,V0+0.6),(U1-0.9,V1-0.6),[t],1.25,1.3,3.4); W((U1-0.9,V0+0.6),(U1-0.9,V1-0.6),[t],1.25,4.6,6.9)
    for t in (0.16,0.38,0.62,0.84): W((U0+0.5,V0+0.6),(U0+0.5,V1-0.6),[t],1.2,1.3,3.4); W((U0+0.5,V0+0.6),(U0+0.5,V1-0.6),[t],1.2,4.6,6.9)
    for t in (0.3,0.7): W((U0+0.5,V0+0.6),(U1-0.9,V0+0.6),[t],1.15,1.3,3.4); W((U0+0.5,V1-0.6),(U1-0.9,V1-0.6),[t],1.15,4.6,6.9)
    s.steps(((U1-0.1,CV-2.6),(U1-0.1,CV+2.6)),0.5,w=2.2,top=0.5,n=3)
    s.band(U0+0.5,U1-0.9,V0+0.6,V1-0.6,3.55,3.85,mat='trim',off=0.08); s.band(U0+0.5,U1-0.9,V0+0.6,V1-0.6,7.0,7.3,mat='trim',off=0.08)  # belt courses
    for v in (V0+2.2,CV-4.4,CV+4.4,V1-2.2): s.box(U1-1.15,U1-0.55,v-0.5,v+0.5,8.0,8.45,mat='trim')  # castellations
    s.box(U1-0.42,U1-0.18,CV-0.7,CV+0.7,3.7,4.35,mat='trim')  # plaque
    # Stage 5 fix: central bay, castellations, belt courses, ogee entrance.
    s.walls(U1-1.8,U1+0.05,CV-2.7,CV+2.7,0.5,8.15)  # central bay projects east
    for v in (V0+1.6,V0+4.6,CV-4.4,CV+4.4,V1-4.6,V1-1.6):
        s.box(U1-1.2,U1-0.45,v-0.62,v+0.62,8.0,8.62,mat='trim')  # castellations breaking parapet cap
    s.box(U1-0.55,U1+0.2,CV-3.0,CV+3.0,8.1,8.7,mat='trim')  # central-bay castellation block
    s.band(U0+0.5,U1-0.9,V0+0.6,V1-0.6,3.5,3.92,mat='trim',off=0.15); s.band(U0+0.5,U1-0.9,V0+0.6,V1-0.6,6.95,7.37,mat='trim',off=0.15)  # belt courses above both rows
    W((U1+0.05,CV-2.7),(U1+0.05,CV+2.7),[0.5],2.0,0.5,3.55,'arch')  # ogee-arch recessed entrance
    for v in (CV-1.35,CV+1.35): s.box(U1-0.1,U1+0.22,v-0.22,v+0.22,0.5,3.9,mat='trim')  # entrance surround
    s.box(U1-0.05,U1+0.25,CV-0.85,CV+0.85,3.75,4.5,mat='trim')  # plaque/relief panel
    W((U1+0.05,CV-2.7),(U1+0.05,CV+2.7),[0.5],1.4,4.6,6.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 7.6, total 8.4 m from photo (two stories); Overture height 3.19 m ML rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
