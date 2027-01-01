#!/usr/bin/env python3
"""Union Block (57 S. Main St., Brigham City).
Evidence: 1892 Union Block: two-story two-part commercial block east side Main St, west principal facade row of tall second-story sash windows with eight-pane transoms, sandstone lintels, stepped brickwork, shell motifs over two centre windows, original large tin cornice removed 1984 (narrow tin strip remains - modelled as cap, not restored cornice), ground storefronts, rear expansion. Historic photo p.1 viewed (NW corner).
MATCH: Point-in-footprint, score 90, 352 m2, margin 55.9; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="91001545"; NAME='Union Block'; GERS="15e545a6-f1c8-4ba3-9735-1d9efb2d3ace"
ANG=0; EAVE=8.6; TOTAL=9.3
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01547485, 41.509131275)
FOOTPRINTS=[
 {'gersId': '15e545a6-f1c8-4ba3-9735-1d9efb2d3ace', 'version': 1, 'outline': [[-112.0153378, 41.5090615], [-112.015334, 41.5091981], [-112.0156127, 41.5092017], [-112.0156149, 41.5090638], [-112.0153378, 41.5090615]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002059654bfb005cc08c135fed28c144401421753bfb005cc0b95741672dc14440bff968ccff005cc0a74874852dc144402435a3d5ff005cc0eb49aa0029c144402059654bfb005cc08c135fed28c14440",-112.01547485,41.509131275)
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
    s.walls(U0+0.8,U1-0.8,V0+0.6,V1-0.6,0,8.6)
    s.box(U0+0.5,U1-0.5,V0+0.3,V1-0.3,8.6,9.05,mat='roof')  # narrow tin cap
    for t in (0.14,0.32,0.5,0.68,0.86): W((U0+0.8,V0+0.6),(U0+0.8,V1-0.6),[t],2.0,0.7,3.9)  # west storefronts
    W((U0+0.8,V0+0.6),(U0+0.8,V1-0.6),[0.5],1.7,0,3.9,'door')
    for t in (0.1,0.23,0.36,0.5,0.64,0.77,0.9): W((U0+0.8,V0+0.6),(U0+0.8,V1-0.6),[t],1.05,5.0,8.15)  # tall second-story row + transoms
    for t in (0.2,0.45,0.7,0.9): W((U0+0.8,V0+0.6),(U1-0.8,V0+0.6),[t],1.0,5.0,7.9); W((U0+0.8,V1-0.6),(U1-0.8,V1-0.6),[t],1.0,5.0,7.9)
    for t in (0.3,0.7): W((U1-0.8,V0+0.6),(U1-0.8,V1-0.6),[t],1.0,1.2,3.8)
    s.band(U0+0.8,U1-0.8,V0+0.6,V1-0.6,4.2,4.6,mat='trim',off=0.09)
    for v in (CV-1.9,CV+1.9): s.cyl(U0+0.72,v,0.42,8.15,8.55,mat='trim',seg=10)  # shell motifs centre
    s.brackets(((U0+0.65,V0+0.9),(U0+0.65,V1-0.9)),8.55,n=12)  # stepped brickwork suggestion
    # Stage 5 fix: tall sash+transoms, lintels, shell motifs, storefronts.
    for t in (0.1,0.23,0.36,0.5,0.64,0.77,0.9):
        W((U0+0.8,V0+0.6),(U0+0.8,V1-0.6),[t],1.15,4.95,8.2)  # tall second-story sash
        W((U0+0.8,V0+0.6),(U0+0.8,V1-0.6),[t],1.15,7.55,8.2)  # eight-pane transom band
        v=V0+0.6+t*(V1-V0-1.2); s.box(U0+0.55,U0+0.95,v-0.72,v+0.72,8.2,8.48,mat='trim')  # sandstone lintels
    for v in (CV-1.9,CV+1.9): s.cyl(U0+0.68,v,0.55,8.1,8.62,mat='trim',seg=12)  # shell motifs over centre pair
    s.brackets(((U0+0.6,V0+0.9),(U0+0.6,V1-0.9)),8.58,n=16)  # stepped brickwork
    s.box(U0+0.45,U1-0.45,V0+0.25,V1-0.25,8.6,9.0,mat='roof')  # narrow tin cap only, not restored cornice
    for t in (0.14,0.32,0.68,0.86): W((U0+0.8,V0+0.6),(U0+0.8,V1-0.6),[t],2.3,0.65,3.95)  # storefronts
    s.band(U0+0.8,U1-0.8,V0+0.6,V1-0.6,4.15,4.62,mat='trim',off=0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 8.6, tin cap 9.3 m from photo (two tall stories); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
