#!/usr/bin/env python3
"""Watkins, William L. and Mary, House (74 N. 100 E, Brigham City).
Evidence: c.1862 one-and-one-half-story adobe/stucco Gothic Revival cross-wing dwelling with rear lean-to; west primary facade projecting wing gable end to 100 East, porch across flanking wing on four posts covering entrance+two windows, 6/6 double-hung sash, two gabled dormers east, lean-to east rear with two doors/windows and dormer above. Photos p.1 viewed.
MATCH: Point-in-footprint, score 90, 152 m2, margin 63.5; top candidate accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="01000471"; NAME='Watkins, William L. and Mary, House'; GERS="4d42d22c-2f84-473a-bfbb-edfa017d5ac8"
ANG=0; EAVE=4.4; TOTAL=7.2
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.34, 0.3, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.01387536, 41.51211302)
FOOTPRINTS=[
 {'gersId': '4d42d22c-2f84-473a-bfbb-edfa017d5ac8', 'version': 2, 'outline': [[-112.01385, 41.5120793], [-112.0138012, 41.5120797], [-112.0138028, 41.5122127], [-112.013919, 41.5122126], [-112.0139178, 41.5121298], [-112.0139296, 41.5121297], [-112.0139288, 41.5120775], [-112.0138774, 41.5120779], [-112.0138772, 41.5120654], [-112.0138498, 41.5120656], [-112.01385, 41.5120793]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000002d431cebe2005cc0b33a83d08bc1444051a96d1ee2005cc00639ded38bc14440f7a52325e2005cc0458c8d2f90c14440c172840ce4005cc0b0ccb62e90c1444044f57b07e4005cc04c2723788dc14440911cfa38e4005cc0b8674c778dc144403e1e9f35e4005cc03bc269c18bc14440d3c9085ee3005cc08fc0c4c48bc144403e0a325de3005cc0e234e95b8bc14440988345eae2005cc00cb4965d8bc144402d431cebe2005cc0b33a83d08bc14440",-112.01387536,41.51211302)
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
    s.walls(U0+0.6,CU+0.6,V0+1.0,V0+6.4,0.6,4.4)  # projecting west wing (south)
    s.walls(U0+2.2,U1-0.6,CV-0.6,V1-0.6,0.6,4.4)  # flanking wing
    roof_gable_p(U0+0.6,CU+0.6,V0+1.0,V0+6.4,4.4,7.2,axis='u',over=0.5)
    roof_gable_p(U0+2.2,U1-0.6,CV-0.6,V1-0.6,4.4,7.0,axis='v',over=0.5)
    s.roof_shed_u(U1-2.6,U1-0.4,CV-0.4,V1-0.8,3.6,2.7,over=0.3)  # rear lean-to east
    s.walls(U1-2.6,U1-0.4,CV-0.4,V1-0.8,0.6,2.7)
    s.roof_shed_u(U0+0.4,U0+2.4,CV-0.4,V1-0.8,3.3,2.8,over=0.35)  # west porch roof
    W((U0+2.2,CV-0.6),(U0+2.2,V1-0.6),[0.45],1.1,0.6,2.9,'door')
    W((U0+0.6,V0+1.0),(U0+0.6,V0+6.4),[0.5],1.0,1.2,3.1); W((U0+0.6,V0+1.0),(U0+0.6,V0+6.4),[0.5],0.9,4.7,6.0,'gothic')
    W((U0+2.2,CV-0.6),(U0+2.2,V1-0.6),[0.15,0.8],0.9,1.2,3.1)
    for t in (0.3,0.7): W((U0+0.6,V0+1.0),(CU+0.6,V0+1.0),[t],0.9,1.2,3.1); W((U0+2.2,V1-0.6),(U1-0.6,V1-0.6),[t],0.9,1.2,3.1); W((U0+2.2,V1-0.6),(U1-0.6,V1-0.6),[t],0.8,4.7,5.9)
    W((U1-0.4,CV-0.4),(U1-0.4,V1-0.8),[0.3,0.7],0.85,0.6,2.6,'door')
    for v in (CV+0.2,CV+2.6,CV+5.0,V1-1.2): s.column(U0+0.75,v,0.6,2.85,0.12)
    s.dormer(U1-1.6,CV+1.8,'E',4.5,w=1.1,h=1.3,depth=1.4); s.dormer(U1-1.6,CV+4.6,'E',4.5,w=1.1,h=1.3,depth=1.4)
    s.band(U0+0.6,CU+0.6,V0+1.0,V0+6.4,4.15,4.4,mat='trim',off=0.07)
    s.chimney(CU,CV+1.0,6.0,7.6,0.7,mat='wall')
    s.steps(((U0+0.4,CV-0.4),(U0+0.4,V1-0.8)),0.45,w=1.5,top=0.6,n=3)
    # Stage 5 fix: separated lean-to, porch posts/roof, 6/6 rhythm, dormers.
    s.box(U1-2.75,U1-2.45,CV-0.5,V1-0.7,0.6,3.7,mat='trim')  # lean-to separation joint
    s.roof_shed_u(U1-2.7,U1-0.3,CV-0.5,V1-0.7,3.45,2.6,over=0.35)  # lean-to roof, lower than main
    s.box(U0+0.25,U0+2.45,CV-0.55,V1-0.65,3.05,3.3,mat='roof')  # porch roof over entrance+two windows
    for v in (CV+0.2,CV+2.6,CV+5.0,V1-1.2): s.column(U0+0.75,v,0.6,3.1,0.17)  # four porch posts
    W((U0+2.2,CV-0.6),(U0+2.2,V1-0.6),[0.15,0.8],0.95,1.15,3.2)
    for t in (0.3,0.7): W((U0+0.6,V0+1.0),(CU+0.6,V0+1.0),[t],0.95,1.15,3.2); W((CU+0.6,V0+1.0),(CU+0.6,V0+6.4),[t],0.9,1.15,3.2)
    for v in (CV+1.8,CV+4.6): s.box(U1-2.35,U1-0.85,v-0.68,v+0.68,4.45,4.7,mat='trim')  # dormer cheeks/sills
    s.brackets(((U0+0.45,V0+1.1),(U0+0.45,V0+6.3)),6.55,n=6)  # barge detail, west gable
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/ridge 7.2 m from photo proportion (1.5-story cross wing); Overture height 3.20 m ML rejected as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
