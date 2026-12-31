#!/usr/bin/env python3
"""Jeppson--Reeder House (631 North Main, Brigham City).
Evidence: c.1895 brick one-and-one-half-story Victorian Eclectic cross-wing, projecting wing north, wrap-around porch with turned columns/fan brackets, two original entrance doors, shingle-pattern (diamond/fish-scale) gable ends, bracket at each cornice return, arched brick window headers; c.1910 one-and-one-half-story ell west doubling floor space, shallower gable. Photos p.1 viewed.
MATCH: Top candidate 0.2 m, score 39.8, 131 m2, margin 15.9; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="03000082"; NAME='Jeppson--Reeder House'; GERS="2be9723f-7eec-4418-8707-c18b3d0b2c36"
ANG=0; EAVE=4.7; TOTAL=7.8
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01587119999999, 41.523494525000004)
FOOTPRINTS=[
 {'gersId': '2be9723f-7eec-4418-8707-c18b3d0b2c36', 'version': 2, 'outline': [[-112.0159319, 41.5235525], [-112.0159348, 41.5234383], [-112.0158105, 41.5234365], [-112.0158076, 41.5235508], [-112.0159319, 41.5235525]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a45d3b0705015cc0999eb0c403c344409237651305015cc0a7fcb50600c34440bd1b0b0a03015cc030849cf7ffc24440cf41e1fd02015cc0b7e56db603c34440a45d3b0705015cc0999eb0c403c34440",-112.01587119999999,41.523494525000004)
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
    s.box(U0,U1,V0,V1,0,0.65,mat='trim')
    s.walls(CU-0.6,U1-0.7,V0+0.8,V1-2.4,0.65,4.7)  # main block east
    s.walls(U0+0.7,CU+0.8,CV-0.6,V1-0.7,0.65,4.5)  # projecting north wing / west ell
    roof_gable_p(CU-0.6,U1-0.7,V0+0.8,V1-2.4,4.7,7.8,axis='v',over=0.5)
    roof_gable_p(U0+0.7,CU+0.8,CV-0.6,V1-0.7,4.5,6.7,axis='u',over=0.5)
    s.roof_shed_u(U1-2.0,U1-0.2,V0+1.0,V1-2.8,3.5,3.0,over=0.35)  # wrap porch east
    s.roof_shed_v(CU-0.4,U1-0.4,V0+0.1,V0+1.7,3.0,3.5,over=0.35)  # porch wraps south
    W((U1-0.7,V0+0.8),(U1-0.7,V1-2.4),[0.35,0.7],1.05,0.65,3.05,'door')  # two entrance doors
    W((U1-0.7,V0+0.8),(U1-0.7,V1-2.4),[0.12,0.9],0.9,1.3,3.4)
    for t in (0.3,0.7): W((CU-0.6,V0+0.8),(U1-0.7,V0+0.8),[t],0.9,1.3,3.4); W((U0+0.7,V1-0.7),(CU+0.8,V1-0.7),[t],0.9,1.3,3.4); W((U0+0.7,CV-0.6),(U0+0.7,V1-0.7),[t],0.9,1.3,3.4)
    W((U0+0.7,V1-0.7),(CU+0.8,V1-0.7),[0.5],0.75,4.9,6.0)  # shingled gable window
    for v in (V0+1.4,CV-0.6,V1-3.2): s.column(U1-0.45,v,0.65,3.05,0.12)
    for u in (CU+0.6,U1-1.6): s.column(u,V0+0.45,0.65,3.05,0.12)
    s.steps(((U1-0.1,V0+0.8),(U1-0.1,V1-2.4)),0.5,w=1.7,top=0.65,n=3)
    s.band(CU-0.6,U1-0.7,V0+0.8,V1-2.4,4.45,4.7,mat='trim',off=0.07)
    s.brackets(((U1-0.35,V0+1.0),(U1-0.35,V1-2.8)),3.0,n=7)
    s.rail(((U1-0.45,V0+1.2),(U1-0.45,V1-3.0)),0.65,1.55,n=9)
    s.chimney(CU+1.4,CV-1.0,6.4,8.2,0.72,mat='wall')
    # Stage 5 fix: shingle gables, fan brackets, arched headers, doors.
    for h in (4.85,5.35,5.85):
        s.box(U0+1.0,CU+0.5,V1-0.85,V1-0.55,h,h+0.15,mat='trim')  # diamond/fish-scale shingle courses, north gable
        s.box(U1-0.85,U1-0.55,V0+1.2,V1-2.8,h-0.4,h-0.25,mat='trim')
    for v in (V0+1.4,CV-0.6,V1-3.2): s.column(U1-0.45,v,0.65,3.1,0.17)  # turned columns
    for u in (CU+0.6,U1-1.6): s.column(u,V0+0.45,0.65,3.1,0.17)
    s.brackets(((U1-0.35,V0+1.0),(U1-0.35,V1-2.8)),3.05,n=9)  # fan brackets
    for v in (V0+1.4,CV-0.6,V1-3.2): W((U1-0.45,v-0.45),(U1-0.45,v+0.45),[0.5],0.62,2.55,3.05,'disc')  # fan motifs
    for t in (0.3,0.7): W((CU-0.6,V0+0.8),(U1-0.7,V0+0.8),[t],0.95,1.25,3.45,'arch')  # arched brick headers
    W((U1-0.7,V0+0.8),(U1-0.7,V1-2.4),[0.35,0.7],1.1,0.65,3.1,'door')  # both entrance doors
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.7/ridge 7.8 m from photo proportion; Overture height 6.19 m between eave/ridge.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
