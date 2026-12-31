#!/usr/bin/env python3
"""Knudson, Jonathan and Jennie, House (48 South 100 East, Brigham City).
Evidence: 1898-1901 two-and-one-half-story Victorian Eclectic central-block-with-projecting-bays house on raised metamorphic stone rubble foundation; primary facade east with large gable end of projecting bay (right/south), engaged round turret with conical roof, dentilled cornice and garland frieze (left/north), pedimented wrap-around porch centre wrapping to south facade on eight Tuscan columns; shingled gable ends, tripartite attic window, square fixed-pane + coupled 1/1 windows. Photos p.1 viewed.
MATCH: Top candidate 7.7 m, score 32.3 (<34), 194 m2, margin 13.1 over next; <=25 m rule with size convergence for 2.5-story house+porch/turret; identity held (score below bar).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="00001583"; NAME='Knudson, Jonathan and Jennie, House'; GERS="4c43d20b-1e3d-4412-9422-60a735584acf"
ANG=0; EAVE=7.0; TOTAL=10.6
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.32, 0.28, 0.25, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-112.0145437125, 41.5090046125)
FOOTPRINTS=[
 {'gersId': '4c43d20b-1e3d-4412-9422-60a735584acf', 'version': 2, 'outline': [[-112.0145844, 41.5089458], [-112.0144603, 41.5089438], [-112.0144571, 41.5090543], [-112.0144811, 41.5090547], [-112.014481, 41.5090584], [-112.0146494, 41.5090612], [-112.0146524, 41.5089599], [-112.014584, 41.5089588], [-112.0145844, 41.5089458]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000094268f3ee005cc0e137cf2225c14440c8e5e4eaec005cc04040081225c144407bec78ddec005cc0b031f9b028c144403fba2242ed005cc0033054b428c14440755ab741ed005cc086e05dd328c14440fc790904f0005cc0cdd4daea28c14440b5b39e10f0005cc0dbbc169925c14440dfc2baf1ee005cc07681dc8f25c14440094268f3ee005cc0e137cf2225c14440",-112.0145437125,41.5090046125)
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
    s.box(U0,U1,V0,V1,0,0.9,mat='trim')  # raised stone foundation
    s.walls(U0+1.6,U1-1.4,V0+0.6,V1-0.6,0.9,7.0)
    s.cyl(U1-1.6,V1-1.7,1.9,0.9,7.4,seg=14)  # engaged NE turret
    roof_gable_p(U0+1.6,U1-1.4,V0+0.6,V1-0.6,7.0,9.7,axis='v',over=0.5)
    roof_gable_p(U1-4.6,U1-0.6,V0+0.4,V0+5.2,6.6,9.0,axis='u',over=0.45)  # projecting bay gable, east
    s.cone(U1-1.6,V1-1.7,2.25,7.4,10.6,seg=14)  # turret conical roof
    s.roof_shed_u(U1-1.5,U1+0.1,V0+0.6,V1-3.2,3.9,3.35,over=0.3)  # wrap porch roof east
    s.roof_shed_v(U0+2.2,U1-1.2,V0-0.1,V0+1.5,3.35,3.9,over=0.3)  # porch wraps south
    W((U1-1.4,V0+0.6),(U1-1.4,V1-0.6),[0.5],1.2,0.9,3.2,'door')
    W((U1-0.6,V0+0.6),(U1-0.6,V0+5.0),[0.5],1.6,1.3,3.3); W((U1-0.6,V0+0.6),(U1-0.6,V0+5.0),[0.42,0.62],0.85,4.2,6.2)
    W((U1-0.6,V0+0.6),(U1-0.6,V0+5.0),[0.5],1.3,7.0,8.3)  # tripartite attic
    for t in (0.25,0.55,0.85): W((U0+1.6,V0+0.6),(U1-1.4,V0+0.6),[t],0.95,1.4,3.4); W((U0+1.6,V0+0.6),(U1-1.4,V0+0.6),[t],0.95,4.3,6.3)
    for t in (0.3,0.65): W((U0+1.6,V1-0.6),(U1-1.4,V1-0.6),[t],0.95,1.4,3.4); W((U0+1.6,V1-0.6),(U1-1.4,V1-0.6),[t],0.95,4.3,6.3)
    W((U0+1.6,V0+0.6),(U0+1.6,V1-0.6),[0.3,0.7],0.95,1.4,3.4); W((U0+1.6,V0+0.6),(U0+1.6,V1-0.6),[0.3,0.7],0.95,4.3,6.3)
    W((U1+0.25,V1-2.6),(U1+0.25,V1-0.8),[0.5],0.8,1.5,3.4); W((U1+0.25,V1-2.6),(U1+0.25,V1-0.8),[0.5],0.8,4.4,6.4)  # turret windows
    for v in (V0+1.0,V0+2.6,V0+4.2,V0+5.8): s.column(U1-0.15,v,0.9,3.4,0.14)
    for u in (U0+3.2,U0+5.2,U0+7.2): s.column(u,V0+0.15,0.9,3.4,0.14)
    s.pyramid(U1-0.7,CV+0.6,1.0,1.5,3.7,4.7)  # pedimented porch centre
    s.steps(((U1+0.1,V0+0.6),(U1+0.1,V1-0.6)),0.5,w=1.8,top=0.9,n=4)
    s.band(U0+1.6,U1-1.4,V0+0.6,V1-0.6,3.75,4.0,mat='trim',off=0.07)
    s.cyl(U1-1.6,V1-1.7,1.98,7.05,7.4,mat='trim',seg=14)  # dentilled turret cornice
    s.rail(((U1-0.15,V0+0.8),(U1-0.15,V1-3.4)),0.9,1.8,n=12); s.rail(((U0+2.4,V0+0.15),(U1-0.3,V0+0.15)),0.9,1.8,n=10)
    s.chimney(CU-1,CV,8.6,10.7,0.75,mat='wall')
    s.brackets(((U1-0.1,V0+0.8),(U1-0.1,V1-3.4)),3.35,n=8)
    # Stage 5 fix: continuous porch, frieze, tripartite attic, turret cone.
    s.box(U1-1.55,U1+0.15,V0+0.5,V1-3.1,3.42,3.66,mat='roof')  # continuous east porch roof
    s.box(U0+2.1,U1+0.15,V0-0.15,V0+1.55,3.42,3.66,mat='roof')  # porch wraps south, joined
    for v in (V0+1.0,V0+2.6,V0+4.2,V0+5.8): s.column(U1-0.15,v,0.9,3.45,0.19)  # Tuscan columns
    for u in (U0+3.2,U0+5.2,U0+7.2,U1-0.15): s.column(u,V0+0.15,0.9,3.45,0.19)
    s.band(U0+1.6,U1-1.4,V0+0.6,V1-0.6,6.5,7.02,mat='trim',off=0.13)  # dentilled cornice/garland frieze
    s.brackets(((U1-1.25,V0+0.7),(U1-1.25,V1-0.7)),6.5,n=10)
    W((U1-0.6,V0+0.6),(U1-0.6,V0+5.0),[0.36,0.64],0.55,7.05,8.25)  # tripartite attic side lights
    s.cyl(U1-1.6,V1-1.7,2.02,6.85,7.45,mat='trim',seg=14)  # turret cornice ring
    s.cone(U1-1.6,V1-1.7,2.3,7.45,10.7,seg=14); s.cyl(U1-1.6,V1-1.7,0.16,10.55,11.15,mat='trim',seg=8)  # cone + finial
    for h in (7.35,7.85,8.35): s.box(U1-0.72,U1-0.48,V0+1.1,V0+4.5,h,h+0.14,mat='trim')  # shingled gable courses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/ridge 10.2, turret cone 10.6 m from photo proportion (2.5 stories on raised foundation); Overture height 5.44 m is ML eave-ish, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
