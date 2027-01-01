#!/usr/bin/env python3
"""Fryer Hotel (3274 W. 11300 North, Deweyville).
Evidence: 1902-03 Fryer Hotel: two-story brick central-passage house/hotel, Greek Revival/Victorian Eclectic, gable roof with returns over main block broad side to street, five-bay facade symmetrical above/asymmetrical below (door to one side), segmental window arches, one-story two-bay brick addition NE corner flat roof + decorative brickwork, two-story gable cross-wing rear NW. Photos p.1 viewed (SE corner).
MATCH: Top candidate 8.5 m, score 31.5 (<34), 102 m2, margin 27.5; <=25 m rule, size converges with two-story block+addition; identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="88000379"; NAME='Fryer Hotel'; GERS="fdadc622-c902-49b4-959c-75588c7965b9"
ANG=0; EAVE=6.6; TOTAL=9.0
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.33, 0.3, 0.27, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.09699060000001, 41.71555948333333)
FOOTPRINTS=[
 {'gersId': 'fdadc622-c902-49b4-959c-75588c7965b9', 'version': 1, 'outline': [[-112.0969729, 41.7155681], [-112.096973, 41.7156001], [-112.0970689, 41.7156002], [-112.0970689, 41.7155101], [-112.09693, 41.7155102], [-112.0969299, 41.7155682], [-112.0969729, 41.7155681]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004a86d2cd34065cc0cac749bc97db444015e63dce34065cc0d641b9c898db44405bbd796036065cc06a0190c998db44405bbd796036065cc096babfd595db44401500e31934065cc02a7a96d695db44404ba0771934065cc05f8720bd97db44404a86d2cd34065cc0cac749bc97db4440",-112.09699060000001,41.71555948333333)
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
    s.walls(U0+0.7,U1-2.6,V0+0.7,V1-0.7,0.6,6.6)  # main block
    s.walls(U1-3.2,U1-0.5,V1-3.6,V1-0.6,0.6,3.5)  # one-story NE addition
    roof_gable_p(U0+0.7,U1-2.6,V0+0.7,V1-0.7,6.6,9.0,axis='v',over=0.5)
    s.box(U1-3.4,U1-0.3,V1-3.8,V1-0.4,3.5,3.85,mat='roof')  # flat addition roof
    roof_gable_p(U0+0.5,U0+3.4,V1-3.4,V1-0.5,6.2,8.4,axis='v',over=0.4)  # rear cross-wing roof NW
    W((U1-2.6,V0+0.7),(U1-2.6,V1-0.7),[0.22],1.1,0.6,3.0,'door')
    for t in (0.14,0.32,0.5,0.68,0.86): W((U1-2.6,V0+0.7),(U1-2.6,V1-0.7),[t],0.9,4.1,6.0,'arch')  # five-bay upper
    W((U1-2.6,V0+0.7),(U1-2.6,V1-0.7),[0.5,0.8],0.95,1.3,3.3,'arch')
    for t in (0.3,0.7): W((U0+0.7,V0+0.7),(U1-2.6,V0+0.7),[t],0.9,1.3,3.3,'arch'); W((U0+0.7,V0+0.7),(U1-2.6,V0+0.7),[t],0.9,4.1,6.0,'arch'); W((U0+0.7,V1-0.7),(U1-2.6,V1-0.7),[t],0.9,4.1,6.0,'arch')
    W((U1-0.5,V1-3.6),(U1-0.5,V1-0.6),[0.3,0.72],1.0,1.2,3.0,'arch')  # addition bays
    s.steps(((U1-2.4,V0+0.7),(U1-2.4,V1-0.7)),0.22,w=1.6,top=0.6,n=3)
    s.band(U0+0.7,U1-2.6,V0+0.7,V1-0.7,6.35,6.6,mat='trim',off=0.08)  # cornice returns
    s.chimney(CU-1.0,CV,7.8,9.4,0.72,mat='wall')
    # Stage 5 fix: five-bay rhythm, segmental arches, addition, cross-wing.
    s.walls(U0+0.5,U0+3.4,V1-3.4,V1-0.5,0.6,6.2)  # rear cross-wing walls under its roof (was floating)
    for t in (0.14,0.32,0.5,0.68,0.86):
        W((U1-2.6,V0+0.7),(U1-2.6,V1-0.7),[t],0.98,4.05,6.05,'arch')  # strict five-bay upper, segmental arches
        v=V0+0.7+t*(V1-V0-1.4); s.box(U1-2.85,U1-2.35,v-0.62,v+0.62,6.02,6.3,mat='trim')  # arch heads
    W((U1-2.6,V0+0.7),(U1-2.6,V1-0.7),[0.22],1.15,0.6,3.05,'door')  # offset door below
    s.band(U1-3.2,U1-0.5,V1-3.6,V1-0.6,2.95,3.3,mat='trim',off=0.12)  # decorative brickwork, addition
    s.box(U1-3.45,U1-0.25,V1-3.85,V1-0.35,3.5,3.9,mat='roof')  # flat-roof two-bay addition parapet
    W((U1-0.5,V1-3.6),(U1-0.5,V1-0.6),[0.3,0.72],1.1,1.15,3.05,'arch')
    W((U0+0.5,V1-0.5),(U0+3.4,V1-0.5),[0.3,0.7],0.9,1.3,3.3,'arch'); W((U0+0.5,V1-0.5),(U0+3.4,V1-0.5),[0.3,0.7],0.9,4.1,6.0,'arch')  # cross-wing separation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6/ridge 9.0 m from photo proportion (two stories); no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
