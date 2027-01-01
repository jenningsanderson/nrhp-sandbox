#!/usr/bin/env python3
"""Washakie LDS Ward Chapel (Along Samaria Lake Canal, Washakie).
Evidence: 1939 Washakie LDS Ward Chapel: one-story brick Colonial Revival church, concrete foundation, east primary facade gable end with tall narrow round-arched recessed basket-weave brick panel centred under gable, double-door entrance side of gable under lean-to roof extension, multi-pane symmetrical windows, flared corbelled cornice on gable ends, E-W gable over chapel north intersected by cross-gable south over classrooms. Photos pp.1-2 viewed.
MATCH: Top candidate 21.2 m, score 18.8, 148 m2, margin 18.8; <=25 m rule, only building-sized candidate near point in abandoned townsite, size converges with chapel+classrooms; identity held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="98000641"; NAME='Washakie LDS Ward Chapel'; GERS="4057c8eb-afc1-4a22-9336-543c00e989bf"
ANG=0; EAVE=4.4; TOTAL=7.2
WALL=[0.6, 0.38, 0.29, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.21822588333333, 41.94380411666666)
FOOTPRINTS=[
 {'gersId': '4057c8eb-afc1-4a22-9336-543c00e989bf', 'version': 2, 'outline': [[-112.2181545, 41.9437953], [-112.2181551, 41.9438684], [-112.2183126, 41.9438677], [-112.2183115, 41.9437489], [-112.2182106, 41.9437494], [-112.218211, 41.943795], [-112.2181545, 41.9437953]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006abe4a3ef60d5cc02bcfcd48cef8444029fdce40f60d5cc02add02aed0f84440815369d5f80d5cc018a023a8d0f84440ce35ccd0f80d5cc0689192c3ccf84440ffa89729f70d5cc0504fc4c7ccf844402828452bf70d5cc06d904946cef844406abe4a3ef60d5cc02bcfcd48cef84440",-112.21822588333333,41.94380411666666)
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
    s.box(U0,U1,V0,V1,0,0.55,mat='trim')
    s.walls(U0+0.8,U1-0.8,CV-0.6,V1-0.8,0.55,4.4)  # chapel north
    s.walls(CU-0.6,U1-0.8,V0+0.8,CV+0.6,0.55,4.1)  # classrooms south
    roof_gable_p(U0+0.8,U1-0.8,CV-0.6,V1-0.8,4.4,6.8,axis='u',over=0.5)
    roof_gable_p(CU-0.6,U1-0.8,V0+0.8,CV+0.6,4.1,6.1,axis='v',over=0.45)  # cross gable
    s.roof_shed_u(U1-1.6,U1-0.1,V0+1.2,CV-0.2,3.6,3.1,over=0.3)  # lean-to entrance roof east
    W((U1-0.8,CV-0.6),(U1-0.8,V1-0.8),[0.5],1.25,1.4,5.9,'arch')  # tall arched gable panel
    W((U1-0.8,V0+0.8),(U1-0.8,CV+0.6),[0.42],1.6,0.55,3.1,'door')  # double-door entrance
    for t in (0.22,0.5,0.78): W((U0+0.8,V1-0.8),(U1-0.8,V1-0.8),[t],1.0,1.5,3.8)
    for t in (0.3,0.7): W((CU-0.6,V0+0.8),(U1-0.8,V0+0.8),[t],1.0,1.5,3.6); W((U0+0.8,CV-0.6),(U0+0.8,V1-0.8),[t],0.95,1.5,3.8)
    s.steps(((U1-0.1,V0+1.2),(U1-0.1,CV-0.2)),0.42,w=1.9,top=0.55,n=3)
    s.band(U0+0.8,U1-0.8,CV-0.6,V1-0.8,4.12,4.4,mat='trim',off=0.09)  # flared corbelled cornice
    s.band(U0+0.8,U1-0.8,V0+0.8,V1-0.8,0.55,0.85,mat='trim',off=0.06)  # soldier-course base
    s.chimney(U0+2.2,CV+1.6,6.0,7.6,0.68,mat='wall')
    # Stage 5 fix: arched basket-weave panel, lean-to entrance, cornice.
    W((U1-0.8,CV-0.6),(U1-0.8,V1-0.8),[0.5],1.5,1.3,6.05,'arch')  # tall round-arched recessed panel, east gable
    for h in (2.0,2.9,3.8,4.7): s.box(U1-0.95,U1-0.62,CV+0.75,CV+2.95,h,h+0.16,mat='trim')  # basket-weave courses
    s.roof_shed_u(U1-1.75,U1+0.05,V0+1.0,CV-0.1,3.7,3.05,over=0.35)  # lean-to entrance roof
    for v in (V0+1.35,CV-0.45): s.column(U1-0.25,v,0.55,3.1,0.15)
    W((U1-0.8,V0+0.8),(U1-0.8,CV+0.6),[0.42],1.8,0.55,3.15,'door')  # side double door under lean-to
    s.band(U0+0.8,U1-0.8,CV-0.6,V1-0.8,4.05,4.45,mat='trim',off=0.16)  # flared corbelled cornice
    s.brackets(((U1-0.6,CV-0.4),(U1-0.6,V1-1.0)),4.05,n=8)
    for t in (0.22,0.5,0.78): W((U0+0.8,V1-0.8),(U1-0.8,V1-0.8),[t],1.1,1.45,3.85)  # symmetrical multi-pane windows
    for t in (0.3,0.7): W((CU-0.6,V0+0.8),(U1-0.8,V0+0.8),[t],1.1,1.45,3.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4/ridge 7.2 m from photo proportion (one-story chapel, steep gable); Overture height 4.59 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
