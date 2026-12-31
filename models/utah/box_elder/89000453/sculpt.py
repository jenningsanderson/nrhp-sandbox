#!/usr/bin/env python3
"""Brigham City Mercantile and Manufacturing Association Mercantile Store (5 N. Main St., Brigham City).
Evidence: 1890-91 Co-op Mercantile Store: three-story Victorian Eclectic/Romanesque/Classical Revival commercial block 54x106 ft, corner Main (east) and Forest (south), red brick primary facades with granite embellishments, quarried stone west/north secondary walls, two-part block: plate-glass storefronts below, paired smaller windows between engaged brick columns above, double-arched granite heads third floor, hoodmoulds second, metal balustrade crowning flat roof. Photo p.1 viewed (SE corner). 1975 fire-escape/drive-through additions not modelled.
MATCH: REASSIGNED: top 374332a5 (198 m2, 6.5 m) rejected as neighbouring small building south, far below documented 54x106 ft = 532 m2; chosen 46ce3c8f 'Wells Fargo' (551 m2, 17.3x32.8 m bbox = 57x108 ft, 22.2 m, score 17.8) exact size/orientation convergence at Main/Forest corner; <=25 m rule, identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="89000453"; NAME='Brigham City Mercantile and Manufacturing Association Mercantile Store'; GERS="46ce3c8f-b281-45f6-a4b0-42c7ff9852cc"
ANG=0; EAVE=12.6; TOTAL=13.6
WALL=[0.56, 0.32, 0.25, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01606926666666, 41.510690833333335)
FOOTPRINTS=[
 {'gersId': '46ce3c8f-b281-45f6-a4b0-42c7ff9852cc', 'version': 1, 'outline': [[-112.0161382, 41.5105723], [-112.0159351, 41.510571], [-112.015932, 41.5108656], [-112.0161351, 41.5108668], [-112.016137, 41.5106901], [-112.0161382, 41.5105792], [-112.0161382, 41.5105723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d84d846808015cc02b5fe16e5ac14440f156a71405015cc09ca4f9635ac144406fbda60705015cc06253420b64c1444055b4835b08015cc05c4e531564c144405bd07b6308015cc00bf20e4b5ec14440d84d846808015cc04902c3a85ac14440d84d846808015cc02b5fe16e5ac14440",-112.01606926666666,41.510690833333335)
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
    s.walls(U0+0.7,U1-0.7,V0+0.7,V1-0.7,0.7,12.6)
    s.box(U0+0.35,U1-0.35,V0+0.35,V1-0.35,12.6,13.05,mat='roof')  # flat roof behind balustrade
    for t in (0.14,0.32,0.5,0.68,0.86): W((U1-0.7,V0+0.7),(U1-0.7,V1-0.7),[t],2.2,0.9,3.9)  # Main storefronts east
    for t in (0.2,0.5,0.8): W((U0+0.7,V0+0.7),(U1-0.7,V0+0.7),[t],2.0,0.9,3.9)  # Forest storefronts south
    W((U1-0.7,V0+0.7),(U1-0.7,V1-0.7),[0.5],1.7,0.7,3.9,'door')
    for t in (0.12,0.27,0.42,0.58,0.73,0.88): W((U1-0.7,V0+0.7),(U1-0.7,V1-0.7),[t],1.05,5.2,7.9,'arch'); W((U1-0.7,V0+0.7),(U1-0.7,V1-0.7),[t],1.05,9.0,11.7,'arch')  # paired upper windows
    for t in (0.2,0.42,0.64,0.86): W((U0+0.7,V0+0.7),(U1-0.7,V0+0.7),[t],1.05,5.2,7.9,'arch'); W((U0+0.7,V0+0.7),(U1-0.7,V0+0.7),[t],1.05,9.0,11.7,'arch')
    for t in (0.25,0.55,0.85): W((U0+0.7,V0+0.7),(U0+0.7,V1-0.7),[t],1.0,5.2,7.9); W((U0+0.7,V1-0.7),(U1-0.7,V1-0.7),[t],1.0,9.0,11.7)  # stone secondary walls
    s.band(U0+0.7,U1-0.7,V0+0.7,V1-0.7,4.15,4.55,mat='trim',off=0.1); s.band(U0+0.7,U1-0.7,V0+0.7,V1-0.7,8.25,8.6,mat='trim',off=0.08); s.band(U0+0.7,U1-0.7,V0+0.7,V1-0.7,12.15,12.6,mat='trim',off=0.1)
    s.rail(((U1-0.55,V0+0.9),(U1-0.55,V1-0.9)),13.05,13.85,n=18); s.rail(((U0+0.9,V0+0.55),(U1-0.9,V0+0.55)),13.05,13.85,n=12)  # metal balustrade
    for v in (V0+3.4,CV-3.4,CV+3.4,V1-3.4): s.box(U1-1.0,U1-0.45,v-0.4,v+0.4,4.55,12.6,mat='wall')  # engaged columns east
    # Stage 5 fix: granite arches/hoodmoulds, engaged columns, balustrade.
    for t in (0.12,0.27,0.42,0.58,0.73,0.88):
        v=V0+0.7+t*(V1-V0-1.4)
        s.box(U1-0.95,U1-0.45,v-0.78,v+0.78,7.85,8.2,mat='trim')  # hoodmoulds, second floor east
        s.box(U1-0.95,U1-0.45,v-0.82,v+0.82,11.65,12.05,mat='trim')  # double-arched granite heads, third floor
    for t in (0.2,0.42,0.64,0.86):
        u=U0+0.7+t*(U1-U0-1.4)
        s.box(u-0.78,u+0.78,V0+0.45,V0+0.95,7.85,8.2,mat='trim'); s.box(u-0.82,u+0.82,V0+0.45,V0+0.95,11.65,12.05,mat='trim')
    for v in (V0+3.4,CV-3.4,CV+3.4,V1-3.4): s.box(U1-1.05,U1-0.4,v-0.48,v+0.48,4.55,12.65,mat='wall')  # engaged brick columns east
    for u in (U0+3.2,CU-0.5,CU+3.5,U1-3.2): s.box(u-0.48,u+0.48,V0+0.4,V0+1.05,4.55,12.65,mat='wall')  # engaged columns south
    for t in (0.14,0.32,0.5,0.68,0.86): W((U1-0.7,V0+0.7),(U1-0.7,V1-0.7),[t],2.5,0.85,3.95)  # plate-glass storefronts
    s.rail(((U0+0.55,V0+0.9),(U0+0.55,V1-0.9)),13.05,13.9,n=18); s.rail(((U0+0.9,V1-0.55),(U1-0.9,V1-0.55)),13.05,13.9,n=12)  # crowning balustrade, west/north
    s.band(U0+0.7,U0+2.2,V0+0.7,V1-0.7,4.55,12.15,mat='trim',off=0.05)  # quarried-stone secondary wall suggestion, west
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 12.6, balustrade 13.6 m from photo (three stories + basement); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
