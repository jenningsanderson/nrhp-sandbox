#!/usr/bin/env python3
"""Granary of the Relief Society (100 North 400 East, Brigham City).
Evidence: c.1877 Relief Society Granary: rectangular one-story single-cell field-stone storage building 44x22 ft, roughly dressed mortared stone foundation/walls, no windows, single central doorway north facade, asphalt-shingled gable roof, frame gable ends with small ventilation window each. Photo p.1 viewed (SW corner).
MATCH: Top candidate 15.4 m, score 24.6, 96 m2 14.2x7.1 m vs documented 13.4x6.7 m exact size convergence, margin 12.7; <=25 m rule, identity held (low score).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="89000455"; NAME='Granary of the Relief Society'; GERS="8af1e743-7413-44ad-8ce0-41fb5660e89b"
ANG=0; EAVE=3.6; TOTAL=5.6
WALL=[0.6, 0.54, 0.45, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-112.0091564, 41.512649425)
FOOTPRINTS=[
 {'gersId': '8af1e743-7413-44ad-8ce0-41fb5660e89b', 'version': 1, 'outline': [[-112.0090748, 41.5126801], [-112.0092383, 41.5126813], [-112.0092408, 41.5126194], [-112.0090717, 41.5126169], [-112.0090748, 41.5126801]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef4d78ae94005cc0ae6763809fc14440b9173d5c97005cc0a862748a9fc144407d72b96697005cc0c72533839dc144406db477a194005cc03e703a6e9dc14440ef4d78ae94005cc0ae6763809fc14440",-112.0091564,41.512649425)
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
    s.walls(U0+0.4,U1-0.4,V0+0.35,V1-0.35,0,3.6)
    roof_gable_p(U0+0.4,U1-0.4,V0+0.35,V1-0.35,3.6,5.6,axis='u',over=0.45)
    W((U0+0.4,V1-0.35),(U1-0.4,V1-0.35),[0.5],1.25,0,2.7,'door')  # only doorway, north centre
    W((U0+0.4,V0+0.35),(U0+0.4,V1-0.35),[0.5],0.65,4.0,4.9); W((U1-0.4,V0+0.35),(U1-0.4,V1-0.35),[0.5],0.65,4.0,4.9)  # gable vents
    s.box(CU-0.85,CU+0.85,V1-0.5,V1-0.18,2.7,3.05,mat='trim')  # concrete lintel
    # Stage 5 fix: field-stone walls (texture above), door/vents, no banding.
    W((U0+0.4,V1-0.35),(U1-0.4,V1-0.35),[0.5],1.4,0,2.85,'door')  # single central north door
    s.box(CU-1.0,CU+1.0,V1-0.55,V1-0.15,2.85,3.22,mat='trim')  # lintel
    for u in (U0+0.4,U1-0.4):
        W((u,V0+0.35),(u,V1-0.35),[0.5],0.8,3.95,5.0)  # frame gable-end vent window
        for h,half in ((3.75,2.7),(4.25,1.9),(4.75,1.1)): s.box(u-0.14,u+0.14,CV-half,CV+half,h,h+0.12,mat='trim')  # frame gable boards, within gable triangle
    s.band(U0+0.4,U1-0.4,V0+0.35,V1-0.35,3.35,3.62,mat='trim',off=0.08)  # eave plate only; spurious coursing bands removed below
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6/ridge 5.6 m from photo proportion vs 22 ft width; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
