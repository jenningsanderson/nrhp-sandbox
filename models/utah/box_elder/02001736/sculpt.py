#!/usr/bin/env python3
"""Fawson, Alfred and Marie, House (66 S 100 W, Brigham City).
Evidence: 1937 one-story brick Colonial Revival residence built on 1879 two-story Mormon tithing office, soft-fired orange brick, cut sandstone water table/lintels with keystones; long symmetrical three-bay west facade, central bay protruding with cross gable and elaborate entrance (sidelights/transom), large multi-pane window each adjoining bay, low roof cornice barely clearing lintels, 1937 rear wings in salvaged brick. Photos p.1 viewed.
MATCH: REASSIGNED: top 7c90e239 (51 m2, 5.1 m) rejected as small outbuilding/garage NE of point, far too small for long three-bay house+rear wings; chosen 8d2852d7 (236 m2, 7.9 m, score 32.1) house-sized footprint east; <=25 m convergence, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="02001736"; NAME='Fawson, Alfred and Marie, House'; GERS="8d2852d7-1254-4079-b6b5-ebff16ccc567"
ANG=0; EAVE=3.9; TOTAL=6.0
WALL=[0.62, 0.36, 0.24, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01769202999999, 41.50903234)
FOOTPRINTS=[
 {'gersId': '8d2852d7-1254-4079-b6b5-ebff16ccc567', 'version': 2, 'outline': [[-112.0176094, 41.5090475], [-112.0176088, 41.509098], [-112.0176635, 41.5090983], [-112.0176633, 41.5091161], [-112.0177704, 41.5091169], [-112.0177787, 41.5091169], [-112.0177794, 41.5090585], [-112.0177804, 41.509056], [-112.0177475, 41.5090558], [-112.0177478, 41.5090216], [-112.017796, 41.5090219], [-112.0177966, 41.5089627], [-112.0176858, 41.508962], [-112.017686, 41.5089499], [-112.0176523, 41.5089497], [-112.0176522, 41.5089652], [-112.0176095, 41.5089649], [-112.0176089, 41.5090187], [-112.0176022, 41.5090187], [-112.0176019, 41.5090475], [-112.0176094, 41.5090475]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000008a462d8320015cc0274eee7728c14440cc07a98020015cc0c13a8e1f2ac144404eb5166621015cc07f7912222ac14440b9f53f6521015cc0fcae63b72ac144408fb5752623015cc0a3ab19be2ac144402fc4454923015cc0a3ab19be2ac14440b862354c23015cc01ba034d428c14440a120675023015cc092ea3bbf28c144407d0569c622015cc0686b8ebd28c14440dc24abc722015cc0927aaa9e27c14440fa7fd59123015cc051b92ea127c14440b8be599423015cc022b193b025c14440a1269fc321015cc01074b4aa25c1444036e675c421015cc0b7e6334525c14440bfcc1c3721015cc08e67864325c14440f56cb13621015cc0ab668cc525c1444055a6988320015cc0ed2708c325c144409667148120015cc0b6c6568627c144409c55fa6420015cc0b6c6568627c144403d36b86320015cc0274eee7728c144408a462d8320015cc0274eee7728c14440",-112.01769202999999,41.50903234)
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
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')  # sandstone water table
    s.walls(U0+2.6,U1-1.2,V0+1.2,V1-1.2,0.55,3.9)
    s.walls(U0+0.8,U0+3.0,CV-2.4,CV+2.4,0.55,3.9)  # protruding central bay west
    roof_hip_p(U0+2.6,U1-1.2,V0+1.2,V1-1.2,3.9,6.0,3.4,over=0.5)
    roof_gable_p(U0+0.8,U0+3.4,CV-2.4,CV+2.4,3.9,5.7,axis='u',over=0.45)  # cross gable
    s.walls(U1-3.4,U1-0.6,V0+2.2,V0+6.0,0.55,3.4); roof_hip_p(U1-3.4,U1-0.6,V0+2.2,V0+6.0,3.4,4.9,1.4,over=0.4)  # rear wing
    W((U0+0.8,CV-2.4),(U0+0.8,CV+2.4),[0.5],1.5,0.55,3.15,'door')
    W((U0+2.6,V0+1.2),(U0+2.6,CV-2.4),[0.5],1.7,1.15,3.35); W((U0+2.6,CV+2.4),(U0+2.6,V1-1.2),[0.5],1.7,1.15,3.35)
    for t in (0.25,0.55,0.85): W((U0+2.6,V0+1.2),(U1-1.2,V0+1.2),[t],1.1,1.15,3.3); W((U0+2.6,V1-1.2),(U1-1.2,V1-1.2),[t],1.1,1.15,3.3)
    W((U1-1.2,V0+1.2),(U1-1.2,V1-1.2),[0.35,0.7],1.0,1.15,3.3)
    s.steps(((U0+0.6,CV-2.4),(U0+0.6,CV+2.4)),0.5,w=1.9,top=0.55,n=3)
    s.band(U0+2.6,U1-1.2,V0+1.2,V1-1.2,3.62,3.9,mat='trim',off=0.09)  # low cornice
    s.box(U0+0.55,U0+0.85,CV-0.85,CV+0.85,3.2,3.55,mat='trim')  # keystone lintel
    s.chimney(CU+2.4,CV+2.0,5.0,6.5,0.75,mat='wall')
    # Stage 5 fix: projecting central bay/cross gable, sidelight entrance.
    s.walls(U0+0.35,U0+3.0,CV-2.4,CV+2.4,0.55,3.95)  # central bay projects west
    roof_gable_p(U0+0.2,U0+3.6,CV-2.55,CV+2.55,3.95,6.0,axis='u',over=0.45)  # cross gable
    W((U0+0.35,CV-2.4),(U0+0.35,CV+2.4),[0.5],1.55,0.55,3.2,'door')
    W((U0+0.35,CV-2.4),(U0+0.35,CV+2.4),[0.24,0.76],0.5,0.9,3.2)  # sidelights
    s.box(U0+0.12,U0+0.6,CV-1.15,CV+1.15,3.25,3.62,mat='trim')  # transom/keystone lintel
    for v in ((V0+1.2+CV-2.4)/2,(CV+2.4+V1-1.2)/2):
        s.box(U0+2.35,U0+2.85,v-1.05,v+1.05,3.38,3.68,mat='trim')  # keystone lintels, bay windows
        s.box(U0+2.35,U0+2.85,v-1.05,v+1.05,0.85,1.12,mat='trim')  # sandstone sills
    s.band(U0+0.35,U1-1.2,V0+1.2,V1-1.2,0.55,0.95,mat='trim',off=0.12)  # sandstone water table
    W((U0+2.6,V0+1.2),(U0+2.6,CV-2.4),[0.5],1.9,1.1,3.4); W((U0+2.6,CV+2.4),(U0+2.6,V1-1.2),[0.5],1.9,1.1,3.4)  # large multi-pane bay windows
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9/ridge 6.0 m from photo proportion (one story, low cornice); Overture height 3.80 m matches eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
