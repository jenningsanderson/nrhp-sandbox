#!/usr/bin/env python3
"""Oregon Short Line Depot (800 West and Forest St., Brigham City).
Evidence: 1907 Oregon Short Line Depot: one-story rock-faced concrete-block Arts & Crafts/Craftsman depot 38x98 ft, long N-S rectangle, large projecting bay west, main passenger entrance east tall double door under round-arch window, large sweeping multiple-hip roof, dormers, overhanging eaves with wooden brackets, corbelled brick chimney NW, original wood sash, half-height baggage windows south end. Photo p.1 viewed (E facade).
MATCH: Top candidate named 'Brigham City Depot', 1.6 m, score 38.4, 412 m2 vs documented 38x98 ft=346 m2 + bay, margin 20.0; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above. Unseen elevations follow the documented bay rhythm."""
import math, sys
from pathlib import Path
REF="92000891"; NAME='Oregon Short Line Depot'; GERS="344f8e53-96bc-409d-858e-36948b140e2e"
ANG=0; EAVE=4.6; TOTAL=8.6
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.02945208333334, 41.51032769166667)
FOOTPRINTS=[
 {'gersId': '344f8e53-96bc-409d-858e-36948b140e2e', 'version': 3, 'outline': [[-112.0293466, 41.5102702], [-112.0293468, 41.5104848], [-112.0295036, 41.5104863], [-112.0295036, 41.5104118], [-112.0295177, 41.5103991], [-112.0295196, 41.5103546], [-112.0295003, 41.510339], [-112.0294984, 41.5102694], [-112.0294869, 41.5102695], [-112.0294851, 41.5101882], [-112.0293586, 41.5101898], [-112.0293578, 41.5102696], [-112.0293466, 41.5102702]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000eccf8fd0e0015cc0cb8fae8850c14440818f66d1e0015cc0748de09057c1444050471163e3015cc02cc7759d57c1444050471163e3015cc00a3f822c55c14440cd09359ee3015cc03434f9c154c14440d3252da6e3015cc07c2eae4c53c1444038ee3955e3015cc0ca6fd1c952c1444032d2414de3015cc02493f88150c1444044ca051de3015cc0b952cf8250c14440090e7915e3015cc00ee7d0d84dc14440ceb6e402e1015cc05be03ce64dc144407bb889ffe0015cc04e12a68350c14440eccf8fd0e0015cc0cb8fae8850c14440",-112.02945208333334,41.51032769166667)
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
    s.walls(U0+1.8,U1-1.2,V0+1.2,V1-1.2,0.55,4.6)
    s.walls(U0+0.5,U0+2.6,CV-2.8,CV+2.8,0.55,4.4)  # projecting bay west
    roof_hip_p(U0+1.8,U1-1.2,V0+1.2,V1-1.2,4.6,8.6,5.2,over=0.95)  # sweeping multiple hip
    roof_hip_p(U0+0.5,U0+2.8,CV-2.8,CV+2.8,4.4,6.6,1.6,over=0.7)
    W((U1-1.2,V0+1.2),(U1-1.2,V1-1.2),[0.5],1.8,0.55,3.7,'door'); W((U1-1.2,V0+1.2),(U1-1.2,V1-1.2),[0.5],1.4,3.7,4.55,'arch')  # east entrance + round arch
    for t in (0.14,0.3,0.7,0.86): W((U1-1.2,V0+1.2),(U1-1.2,V1-1.2),[t],1.15,1.5,3.7)
    W((U1-1.2,V0+1.2),(U1-1.2,V1-1.2),[0.08],1.0,2.4,3.7)  # half-height baggage window south
    W((U0+0.5,CV-2.8),(U0+0.5,CV+2.8),[0.28,0.5,0.72],1.05,1.5,3.7)  # bay windows west
    for t in (0.3,0.7): W((U0+1.8,V0+1.2),(U1-1.2,V0+1.2),[t],1.05,1.5,3.7); W((U0+1.8,V1-1.2),(U1-1.2,V1-1.2),[t],1.05,1.5,3.7)
    s.dormer(U1-1.7,CV-4.6,'E',5.2,w=1.25,h=1.35,depth=1.6); s.dormer(U1-1.7,CV+4.6,'E',5.2,w=1.25,h=1.35,depth=1.6); s.dormer(U0+2.2,CV,'W',5.2,w=1.25,h=1.35,depth=1.6)
    s.steps(((U1-0.9,V0+1.2),(U1-0.9,V1-1.2)),0.5,w=2.2,top=0.55,n=3)
    s.brackets(((U1-0.55,V0+1.6),(U1-0.55,V1-1.6)),4.55,n=14); s.brackets(((U0+1.15,V0+1.6),(U0+1.15,V1-1.6)),4.55,n=14)  # eave brackets
    s.chimney(U0+2.9,V1-3.6,5.6,9.1,0.85,mat='wall')  # corbelled chimney seated on NW roof slope, stage 5
    s.band(U0+1.8,U1-1.2,V0+1.2,V1-1.2,4.3,4.6,mat='trim',off=0.08)
    # Stage 5 fix: seated chimney, bracketed eaves, bay, east entrance.
    s.box(U0+2.35,U0+3.45,V1-4.15,V1-3.05,7.9,8.35,mat='wall')  # chimney corbel table
    s.brackets(((U1-0.45,V0+1.4),(U1-0.45,V1-1.4)),4.6,n=18); s.brackets(((U0+1.05,V0+1.4),(U0+1.05,V1-1.4)),4.6,n=18)  # deep bracketed eaves
    s.walls(U0+0.25,U0+2.6,CV-2.9,CV+2.9,0.55,4.45)  # projecting west bay
    W((U0+0.25,CV-2.9),(U0+0.25,CV+2.9),[0.28,0.5,0.72],1.15,1.45,3.75)
    W((U1-1.2,V0+1.2),(U1-1.2,V1-1.2),[0.5],2.0,0.55,3.75,'door'); W((U1-1.2,V0+1.2),(U1-1.2,V1-1.2),[0.5],1.6,3.7,4.6,'arch')  # tall double door under round-arch window, east
    for t in (0.06,0.14): W((U1-1.2,V0+1.2),(U1-1.2,V1-1.2),[t],1.05,2.35,3.75)  # half-height baggage windows, south
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6/hip ridge 8.6 m from photo (prominent roof, attic inside); Overture height 5.04 m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
