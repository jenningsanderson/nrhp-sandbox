#!/usr/bin/env python3
"""Knudson Brothers Building (63 S. Main St., Brigham City).
Evidence: 1914 Knudson Brothers Building: two-story two-part commercial block, restrained Neo-Classical influence, west Main St facade two historic storefronts with display windows/bulkheads/recessed entries/continuous transom, second level seven evenly spaced medium double-hung sash with transoms, flat parapet. Photo p.1 viewed (W facade).
MATCH: Point-in-footprint, score 90, 529 m2, margin 55.9; accepted (trace includes rear depth).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="92000893"; NAME='Knudson Brothers Building'; GERS="a090cdae-8677-410f-91ae-e4c0e5aa3874"
ANG=0; EAVE=8.4; TOTAL=9.1
WALL=[0.64, 0.44, 0.34, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01542268888889, 41.50900476666666)
FOOTPRINTS=[
 {'gersId': 'a090cdae-8677-410f-91ae-e4c0e5aa3874', 'version': 1, 'outline': [[-112.0156269, 41.5089128], [-112.0156171, 41.5089127], [-112.0152472, 41.5089096], [-112.0152458, 41.5090047], [-112.015245, 41.5090532], [-112.0152449, 41.5090607], [-112.0153378, 41.5090615], [-112.0156149, 41.5090638], [-112.0156246, 41.5090639], [-112.0156269, 41.5089128]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000061cf80700015cc00542fc0d24c144408970dddeff005cc07182250d24c14440c25664cff9005cc06b4f24f323c14440b01985c9f9005cc05101e61027c144405c1b2ac6f9005cc04af6bea728c1444092bbbec5f9005cc0e516a9e628c144402059654bfb005cc08c135fed28c144402435a3d5ff005cc0eb49aa0029c14440d68052feff005cc08009810129c14440061cf80700015cc00542fc0d24c14440",-112.01542268888889,41.50900476666666)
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
    s.walls(U0+1.0,U1-1.0,V0+0.8,V1-0.8,0,8.4)
    s.box(U0+0.7,U1-0.7,V0+0.5,V1-0.5,8.4,8.85,mat='roof')
    W((U0+1.0,V0+0.8),(U0+1.0,CV),[0.5],2.6,0.8,3.9); W((U0+1.0,CV),(U0+1.0,V1-0.8),[0.5],2.6,0.8,3.9)  # two storefronts west
    W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[0.3,0.72],1.5,0,3.9,'door')  # recessed entries
    for t in (0.09,0.23,0.37,0.5,0.63,0.77,0.91): W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.05,5.1,7.8)  # seven upper sash
    for t in (0.2,0.45,0.7,0.9): W((U0+1.0,V0+0.8),(U1-1.0,V0+0.8),[t],1.0,5.1,7.8); W((U0+1.0,V1-0.8),(U1-1.0,V1-0.8),[t],1.0,5.1,7.8)
    for t in (0.3,0.7): W((U1-1.0,V0+0.8),(U1-1.0,V1-0.8),[t],1.1,1.1,3.9)
    s.band(U0+1.0,U1-1.0,V0+0.8,V1-0.8,4.15,4.55,mat='trim',off=0.09); s.band(U0+1.0,U1-1.0,V0+0.8,V1-0.8,7.95,8.4,mat='trim',off=0.09)
    s.box(U0+0.82,U0+1.08,CV-0.35,CV+0.35,0,8.4,mat='trim')  # centre pier
    # Stage 5 fix: seven-bay upper rhythm, two storefronts, parapet cap.
    for t in (0.09,0.23,0.37,0.5,0.63,0.77,0.91):
        W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.15,5.05,7.85)  # seven evenly spaced sash
        W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.15,7.3,7.85)  # transoms
    for seg in (((U0+1.0,V0+0.8),(U0+1.0,CV)),((U0+1.0,CV),(U0+1.0,V1-0.8))):
        W(seg[0],seg[1],[0.5],3.1,0.75,3.95)  # display windows, two historic storefronts
    s.box(U0+0.78,U0+1.05,V0+1.1,V1-1.1,0,0.78,mat='trim')  # bulkheads
    s.box(U0+0.72,U0+1.08,V0+1.0,V1-1.0,3.95,4.5,mat='trim')  # continuous transom band
    for t in (0.3,0.72): W((U0+1.0,V0+0.8),(U0+1.0,V1-0.8),[t],1.6,0,3.95,'door')  # recessed entries
    s.box(U0+0.65,U1-0.65,V0+0.45,V1-0.45,8.4,8.9,mat='roof')  # flat parapet cap
    s.band(U0+1.0,U1-1.0,V0+0.8,V1-0.8,7.9,8.42,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 8.4, total 9.1 m from photo (two stories); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
