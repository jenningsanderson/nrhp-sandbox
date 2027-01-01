#!/usr/bin/env python3
"""Brigham City Carnegie Library (26 E. Forest St., Brigham City).
Evidence: 1915 Brigham City Carnegie Library: one-story brick Prairie Style rectangular building, raised basement, flat roof, horizontal emphasis, west facade with brick piers framing entrance and corners, contrasting white bands, geometric cross patterns/terra-cotta squares on piers, rectangular windows, broad entrance stair. Photo p.1 viewed (west facade). Later library addition within footprint trace modelled only as low rear volume, flagged.
MATCH: Named candidate 'Brigham City Library', 11.6 m, score 48.8, 752 m2; name convergence decisive but trace includes later addition (merged), footprint held; historic block modelled west, low addition east.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="84000143"; NAME='Brigham City Carnegie Library'; GERS="7dedeb3a-aaa1-4257-84e1-2bcfc350f4a3"
ANG=0; EAVE=5.2; TOTAL=6.0
WALL=[0.6, 0.38, 0.28, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01467947777778, 41.51069827777778)
FOOTPRINTS=[
 {'gersId': '7dedeb3a-aaa1-4257-84e1-2bcfc350f4a3', 'version': 1, 'outline': [[-112.0147941, 41.5106353], [-112.0147961, 41.5105613], [-112.0144602, 41.5105561], [-112.0144477, 41.5107586], [-112.0146222, 41.5107611], [-112.0146201, 41.5108373], [-112.0147885, 41.5108399], [-112.0147929, 41.510678], [-112.0147935, 41.5106569], [-112.0147941, 41.5106353]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000001febf362f2005cc071d75c7f5cc14440ef66576bf2005cc0370d9b125ac14440fe8579eaec005cc0fc22fce659c1444028c00bb6ec005cc04c93ad8960c14440ebb2f391ef005cc0d548a69e60c1444050d72489ef005cc0d989dc1d63c14440d7f6764bf2005cc0f7feab3363c14440a26deb5df2005cc0b2648ee55dc1444060ac6f60f2005cc0067d8e345dc144401febf362f2005cc071d75c7f5cc14440",-112.01467947777778,41.51069827777778)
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
    s.box(U0+0.6,CU+2.0,V0+3.0,V1-3.0,0,1.1,mat='trim')  # raised basement
    s.walls(U0+0.6,CU+2.0,V0+3.0,V1-3.0,1.1,5.2)  # historic Carnegie block west
    s.box(U0+0.3,CU+2.3,V0+2.7,V1-2.7,5.2,5.65,mat='roof')  # flat roof/parapet
    s.walls(CU+2.0,U1-0.8,V0+4.5,V1-4.5,0.4,3.3)  # later addition east, subordinated stage 5 (flagged)
    s.box(CU+1.8,U1-0.6,V0+4.3,V1-4.3,3.3,3.62,mat='roof')
    W((U0+0.6,V0+3.0),(U0+0.6,V1-3.0),[0.5],1.9,1.1,4.3,'door')
    W((U0+0.6,V0+3.0),(U0+0.6,V1-3.0),[0.16,0.84],2.4,1.7,4.4); W((U0+0.6,V0+3.0),(U0+0.6,V1-3.0),[0.33,0.67],1.1,1.7,4.4)
    for t in (0.22,0.5,0.78): W((U0+0.6,V0+3.0),(CU+2.0,V0+3.0),[t],1.5,1.7,4.4); W((U0+0.6,V1-3.0),(CU+2.0,V1-3.0),[t],1.5,1.7,4.4)
    for t in (0.3,0.6,0.85): W((CU+2.0,V0+4.0),(U1-0.8,V0+4.0),[t],1.4,1.3,3.6)
    s.steps(((U0+0.3,V0+3.0),(U0+0.3,V1-3.0)),0.5,w=3.0,top=1.1,n=5)
    for v in (V0+3.2,CV-2.6,CV+2.6,V1-3.2): s.box(U0+0.35,U0+0.95,v-0.45,v+0.45,1.1,5.5,mat='wall')  # facade piers
    s.band(U0+0.6,CU+2.0,V0+3.0,V1-3.0,4.75,5.05,mat='trim',off=0.09)  # white banding
    s.band(U0+0.6,CU+2.0,V0+3.0,V1-3.0,1.1,1.45,mat='trim',off=0.07)
    # Stage 5 fix: foreground historic west block, piers/bands/stair.
    for v in (V0+3.2,CV-2.6,CV+2.6,V1-3.2):
        s.box(U0+0.2,U0+1.0,v-0.55,v+0.55,1.1,5.65,mat='wall')  # brick piers
        for h in (2.1,3.3,4.5): s.box(U0+0.05,U0+0.32,v-0.3,v+0.3,h,h+0.55,mat='accent')  # cross/terra-cotta squares
    s.band(U0+0.6,CU+2.0,V0+3.0,V1-3.0,4.68,5.1,mat='trim',off=0.15)  # white bands
    s.band(U0+0.6,CU+2.0,V0+3.0,V1-3.0,1.55,1.9,mat='trim',off=0.12)
    W((U0+0.6,V0+3.0),(U0+0.6,V1-3.0),[0.16,0.84],2.6,1.65,4.45); W((U0+0.6,V0+3.0),(U0+0.6,V1-3.0),[0.5],2.0,1.1,4.35,'door')  # rectangular groups + entrance
    s.steps(((U0+0.1,V0+3.0),(U0+0.1,V1-3.0)),0.5,w=4.4,top=1.1,n=6)  # broad entrance stair
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave/parapet 5.2, total 6.0 m from photo (one story on raised basement); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
