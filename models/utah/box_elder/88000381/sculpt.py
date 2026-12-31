#!/usr/bin/env python3
"""Compton, Alma, House (142 S. 100 East, Brigham City).
Evidence: 1908 Alma Compton House: 1.5-story Victorian Cottage, brick walls, stone foundation, rectangular narrow end (west) to street, front porch inset right front corner, gable-roof bay projecting from each side, bowed facade bay rough-faced brick, stone lintels/sills/water table, wood-shingle gable ends, original double-hung windows, rear frame porch + second-story balcony. Photos p.1 viewed (SE corner).
MATCH: Top candidate 6.1 m, score 33.9 (<34), 153 m2, margin 4.4 over similar house south; <=25 m rule, nearest converges; identity held (score/margin).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="88000381"; NAME='Compton, Alma, House'; GERS="41ebb9bb-d54b-4b74-bf96-eb9671681ebd"
ANG=0; EAVE=5.0; TOTAL=8.2
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.014598025, 41.5068013)
FOOTPRINTS=[
 {'gersId': '41ebb9bb-d54b-4b74-bf96-eb9671681ebd', 'version': 2, 'outline': [[-112.0146882, 41.506848], [-112.0146899, 41.5067566], [-112.0145079, 41.5067546], [-112.0145061, 41.506846], [-112.0146882, 41.506848]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c6a8c6a6f0005cc081053065e0c044403705e8adf0005cc01e047866ddc0444027028bb2ed005cc07d0cb155ddc04440ec45feaaed005cc0e10d6954e0c04440c6a8c6a6f0005cc081053065e0c04440",-112.014598025,41.5068013)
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
    s.walls(U0+1.4,U1-0.7,V0+1.1,V1-1.1,0.65,5.0)
    s.cyl(U0+1.5,CV+1.7,1.75,0.65,4.7,seg=10)  # bowed facade bay west
    roof_gable_p(U0+1.4,U1-0.7,V0+1.1,V1-1.1,5.0,8.2,axis='u',over=0.55)
    roof_gable_p(CU-0.6,CU+2.6,V0+0.3,V0+2.2,4.5,6.6,axis='v',over=0.4)  # south side bay
    roof_gable_p(CU-0.6,CU+2.6,V1-2.2,V1-0.3,4.5,6.6,axis='v',over=0.4)  # north side bay
    s.walls(CU-0.6,CU+2.6,V0+0.3,V0+2.2,0.65,4.5); s.walls(CU-0.6,CU+2.6,V1-2.2,V1-0.3,0.65,4.5)
    s.roof_shed_u(U0+0.5,U0+2.4,V0+0.8,V0+3.4,3.4,3.9,over=0.35)  # inset front porch SW
    W((U0+1.4,V0+1.1),(U0+1.4,V0+3.6),[0.5],1.1,0.65,3.05,'door')
    W((U0-0.15,CV+0.9),(U0-0.15,CV+2.5),[0.5],1.15,1.3,3.5); W((U0-0.15,CV+0.9),(U0-0.15,CV+2.5),[0.5],0.85,5.2,6.6)
    for t in (0.22,0.55,0.85): W((U0+1.4,V0+1.1),(U1-0.7,V0+1.1),[t],0.9,1.3,3.5); W((U0+1.4,V1-1.1),(U1-0.7,V1-1.1),[t],0.9,1.3,3.5)
    W((CU-0.6,V0+0.3),(CU+2.6,V0+0.3),[0.5],1.0,1.3,3.5); W((CU-0.6,V1-0.3),(CU+2.6,V1-0.3),[0.5],1.0,1.3,3.5)
    W((U1-0.7,V0+1.1),(U1-0.7,V1-1.1),[0.35,0.7],0.9,1.3,3.5); W((U1-0.7,V0+1.1),(U1-0.7,V1-1.1),[0.5],1.0,0.65,3.0,'door')  # rear porch door
    for v in (V0+1.1,V0+3.2): s.column(U0+0.8,v,0.65,3.45,0.12)
    s.steps(((U0+0.3,V0+0.8),(U0+0.3,V0+3.4)),0.5,w=1.5,top=0.65,n=3)
    s.band(U0+1.4,U1-0.7,V0+1.1,V1-1.1,0.65,0.95,mat='trim',off=0.07)  # stone water table
    s.box(U1-1.9,U1-0.6,V0+1.6,V1-1.6,3.55,3.8,mat='trim')  # rear balcony deck
    s.rail(((U1-0.65,V0+1.7),(U1-0.65,V1-1.7)),3.8,4.65,n=8)
    s.chimney(CU+2.8,CV,6.8,8.6,0.72,mat='wall')
    # Stage 5 fix: bowed bay stone trim, inset porch, shingle gables, balcony.
    s.cyl(U0+1.5,CV+1.7,1.88,0.65,4.75,seg=12)  # bowed rough-faced facade bay
    s.band(U0+1.4,U1-0.7,V0+1.1,V1-1.1,0.6,1.0,mat='trim',off=0.14)  # stone water table
    for h in (3.52,): s.box(U0-0.55,U0-0.05,CV+0.75,CV+2.65,h,h+0.3,mat='trim')  # stone lintel, bowed bay
    s.box(U0-0.55,U0-0.05,CV+0.75,CV+2.65,1.0,1.28,mat='trim')  # stone sill
    s.box(U0+0.35,U0+2.5,V0+0.65,V0+3.55,3.32,3.58,mat='roof')  # inset front porch roof, right front corner
    for v in (V0+1.1,V0+3.2): s.column(U0+0.8,v,0.65,3.35,0.17)
    s.rail(((U0+0.8,V0+1.15),(U0+0.8,V0+3.15)),0.65,1.55,n=6)
    for h in (5.15,5.65,6.15): s.box(U0+0.85,U0+1.2,V0+1.5,V1-1.5,h,h+0.14,mat='trim')  # shingle gable-end courses, west
    for u in (U1-1.7,U1-0.75):
        for v in (V0+1.9,V1-1.9): s.column(u,v,0.65,3.6,0.14)  # rear porch posts
    s.rail(((U1-0.65,V0+1.7),(U1-0.65,V1-1.7)),3.8,4.75,n=9)  # rear balcony rail
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0/ridge 8.2 m from photo proportion (steep cottage gable); Overture height 4.82 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
