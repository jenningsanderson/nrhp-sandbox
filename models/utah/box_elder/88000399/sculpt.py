#!/usr/bin/env python3
"""Box Elder County Courthouse (1 N. Main St., Brigham City).
Evidence: Box Elder County Courthouse: 1910 two-story Neo-classical brick front addition on raised basement, broad west facade, centered projecting portico four large fluted columns, broad granite stair, low hip roof with balustrade, central domed clock tower; 1857 rear wing two-story stuccoed adobe, hip roof, five evenly spaced windows each floor north/south. Photo p.1 viewed (west side). Small c.1960 rear additions not modelled separately.
MATCH: Point-in-footprint named exactly, score 115, 903 m2, margin 84.9; accepted. Trace is whole courthouse complex; both historic sections modelled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="88000399"; NAME='Box Elder County Courthouse'; GERS="f7116abb-0859-4c0c-9cb0-5cfc040f76ab"
ANG=0; EAVE=9.0; TOTAL=17.8
WALL=[0.62, 0.38, 0.28, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.01496874761904, 41.51032700952381)
FOOTPRINTS=[
 {'gersId': 'f7116abb-0859-4c0c-9cb0-5cfc040f76ab', 'version': 2, 'outline': [[-112.0149239, 41.5103975], [-112.0149227, 41.5104578], [-112.0149226, 41.5104636], [-112.0151361, 41.510466], [-112.0151379, 41.5103772], [-112.0151772, 41.5103776], [-112.0151777, 41.510355], [-112.0151782, 41.510328], [-112.0151787, 41.5103052], [-112.0151794, 41.5102687], [-112.0151482, 41.5102684], [-112.0151499, 41.5101844], [-112.0149233, 41.5101818], [-112.0149219, 41.5102507], [-112.0148894, 41.5102503], [-112.01484, 41.5102497], [-112.0147054, 41.5102482], [-112.0147042, 41.5102946], [-112.0147032, 41.5103523], [-112.0147024, 41.510395], [-112.0147214, 41.5103952], [-112.0149239, 41.5103975]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000016000000719b5f83f4005cc0e73a8db454c14440f41d577ef4005cc07a7e62ae56c144402abeeb7df4005cc033e609df56c144404c9f67fdf7005cc027dc2bf356c14440875bf404f8005cc0e14f430a54c144404569caa9f8005cc0344e9e0d54c144403948e3abf8005cc0cf2c095053c144402d27fcadf8005cc0d61d8b6d52c14440220615b0f8005cc0477d48ae51c14440aaa404b3f8005cc01256197c50c14440f8e52730f8005cc05417957950c1444069424937f8005cc0f676f0b84dc14440b35cdb80f4005cc0d80121a34dc14440a11ffc7af4005cc06ca11ae54fc14440a783abf2f3005cc019a3bfe14fc144400dab7823f3005cc09c25b7dc4fc14440c604ebeef0005cc0e3eb21d04fc144404987e2e9f0005cc0a7295d5551c1444061c9b0e5f0005cc01df8623953c144400ecb55e2f0005cc05e85949f54c1444049e30632f1005cc0870442a154c14440719b5f83f4005cc0e73a8db454c14440",-112.01496874761904,41.51032700952381)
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
    s.box(U0+1.0,CU+1.0,V0+1.6,V1-1.6,0,1.3,mat='trim')  # raised basement front block
    s.walls(U0+1.0,CU+1.0,V0+1.6,V1-1.6,1.3,9.0)  # 1910 front addition west
    s.walls(CU+0.6,U1-1.4,V0+3.4,V1-3.4,0.6,8.2,mat='trim')  # 1857 stucco rear wing east, distinguished stage 5
    roof_hip_p(U0+1.0,CU+1.0,V0+1.6,V1-1.6,9.0,11.5,4.2,over=0.6)
    roof_hip_p(CU+0.6,U1-1.4,V0+3.4,V1-3.4,8.2,10.6,3.6,over=0.55)
    s.cyl(CU-4.6,CV,2.9,10.4,14.2,seg=14)  # clock tower drum, enlarged stage 5
    s.cone(CU-4.6,CV,3.35,14.2,17.8,seg=14)  # dome
    s.box(U0-1.8,U0+1.2,CV-4.9,CV+4.9,8.0,8.6,mat='trim')  # portico entablature, projecting stage 5
    s.pyramid(U0-0.3,CV,1.7,5.2,8.6,10.15,mat='trim')  # portico pediment
    for v in (CV-4.1,CV-1.37,CV+1.37,CV+4.1): s.column(U0-1.25,v,1.3,8.05,0.52)  # four large fluted columns, projecting portico
    W((U0+1.0,V0+1.6),(U0+1.0,V1-1.6),[0.5],2.0,1.3,4.6,'door')
    for t in (0.12,0.28,0.72,0.88): W((U0+1.0,V0+1.6),(U0+1.0,V1-1.6),[t],1.25,2.2,4.9); W((U0+1.0,V0+1.6),(U0+1.0,V1-1.6),[t],1.25,5.8,8.3)
    for t in (0.16,0.38,0.62,0.84): W((U0+1.0,V0+1.6),(CU+1.0,V0+1.6),[t],1.2,2.2,4.9); W((U0+1.0,V1-1.6),(CU+1.0,V1-1.6),[t],1.2,5.8,8.3)
    for t in (0.12,0.31,0.5,0.69,0.88): W((CU+0.6,V0+3.4),(U1-1.4,V0+3.4),[t],1.1,1.8,4.4); W((CU+0.6,V0+3.4),(U1-1.4,V0+3.4),[t],1.1,5.4,7.8); W((CU+0.6,V1-3.4),(U1-1.4,V1-3.4),[t],1.1,1.8,4.4); W((CU+0.6,V1-3.4),(U1-1.4,V1-3.4),[t],1.1,5.4,7.8)  # rear wing five each floor
    W((CU-7.55,CV-1.15),(CU-7.55,CV+1.15),[0.5],1.6,11.3,13.6,'disc')  # clock face west
    s.steps(((U0-1.9,CV-4.9),(U0-1.9,CV+4.9)),0.5,w=6.8,top=1.3,n=7)  # broad granite stair
    s.band(U0+1.0,CU+1.0,V0+1.6,V1-1.6,8.55,9.0,mat='trim',off=0.1)
    s.rail(((U0+1.4,V0+2.0),(CU+0.6,V0+2.0)),9.35,10.15,n=14); s.rail(((U0+1.4,V1-2.0),(CU+0.6,V1-2.0)),9.35,10.15,n=14)  # roof balustrade
    s.cyl(CU-4.6,CV,0.32,17.55,18.6,mat='trim',seg=8)  # dome finial
    s.chimney(U1-4.0,CV,9.4,11.2,0.75,mat='wall')
    # Stage 5 fix: full west portico, domed clock tower, balustrade.
    s.box(U0-1.85,U0+1.05,CV-4.9,CV+4.9,1.05,1.32,mat='trim')  # portico podium
    W((CU-1.7,CV-1.15),(CU-1.7,CV+1.15),[0.5],1.6,11.3,13.6,'disc')  # clock face east
    W((CU-5.75,CV+2.95),(CU-3.45,CV+2.95),[0.5],1.6,11.3,13.6,'disc')  # clock face north
    W((CU-5.75,CV-2.95),(CU-3.45,CV-2.95),[0.5],1.6,11.3,13.6,'disc')  # clock face south
    s.cyl(CU-4.6,CV,3.05,13.85,14.25,mat='trim',seg=14)  # tower cornice ring
    s.rail(((U0+1.4,V0+2.0),(U0+1.4,V1-2.0)),9.35,10.2,n=16)  # roof balustrade, west
    s.rail(((CU+0.6,V0+2.0),(CU+0.6,V1-2.0)),9.35,10.2,n=16)  # roof balustrade, east
    s.band(U0+1.0,CU+1.0,V0+1.6,V1-1.6,8.5,9.05,mat='trim',off=0.16)  # entablature band, 1910 brick front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0/hip 11.5, domed clock tower 16.5 m from photo proportion; Overture height 9.73 m near eave/tower base.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
