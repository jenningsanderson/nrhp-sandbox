#!/usr/bin/env python3
"""Santa Fe Depot (15000874), 146 S. E.K. Gaylord Blvd., Oklahoma City.
Evidence: 1932-34 limestone Art Deco Santa Fe Depot, combination freight/passenger: elevated track/platform east, above-grade passenger station north, at-grade baggage/mail centre, express room south, narrow two-block site on E.K. Gaylord. Photos PDF not digitized; text only.
MATCH: chosen GERS 80277c0f-e6b1-466e-b550-5f21efde2cd4 v2, score 106.7, dist 0.0m, area 935m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.67 'Oklahoma City Santa Fe Depot'"], margin 83.1 over next candidate. awaiting judge; elevated track/platform not modelled
Frame: u axis -89.9deg from east, model 64.9x18.2m centred (-5.3,-0.6) in footprint frame; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000874"; NAME='Santa Fe Depot'; GERS="80277c0f-e6b1-466e-b550-5f21efde2cd4"
ANG=-89.90; EAVE=8.5; TOTAL=10.5; W=64.88; D=18.22; CU=-5.25; CV=-0.60
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.8, 0.75, 0.66, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="ashlar"
ANCHOR=(-97.51281366,35.46509266)
FOOTPRINTS=[{'gersId': '80277c0f-e6b1-466e-b550-5f21efde2cd4', 'version': 2, 'outline': [[-97.5127205, 35.4654337], [-97.5129215, 35.4654335], [-97.5129207, 35.4650785], [-97.5128477, 35.4650786], [-97.5128472, 35.4648467], [-97.5127659, 35.4648468], [-97.5127662, 35.4650117], [-97.5127196, 35.4650118], [-97.5127205, 35.4654337]]}]
OUTLINE_UV=[[-37.68, 8.51], [-37.69, -9.71], [1.55, -9.71], [1.55, -3.09], [27.18, -3.09], [27.19, 4.28], [8.96, 4.29], [8.95, 8.51]]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000048dfa469d06058c067fadb5493bb414094fab2b4d36058c03e7b2e5393bb414040fc57b1d36058c04fc939b187bb41400bd5287fd26058c0e48810b287bb414017f60f7dd26058c0a713bf1880bb414042c01028d16058c03bd3951980bb4140a1df5229d16058c0f1e0dd8085bb41402a81de65d06058c086a0b48185bb414048dfa469d06058c067fadb5493bb4140",-97.51281366,35.46509266)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def bays(s,seg,n,w,h0,h1,kind='rect',skip=()):
    for i in range(n):
        if i in skip: continue
        s.win(seg,(i+0.5)/n,w,h0,h1,kind)
def build():
    s=UVSculptor(PTS,T,_th)
    def flat(u0=U0,u1=U1,v0=V0,v1=V1,h=EAVE):
        s.box(u0,u1,v0,v1,h-0.18,h,mat='roof'); s.band(u0,u1,v0,v1,h-0.55,h,mat='trim',off=0.07)
    s.walls(U0,U1,V0,V1,0,EAVE); flat()
    s.walls(U1-14,U1,V0,V1,EAVE,10.2)  # raised north passenger block
    # STAGE2
    for lv in (1.0,4.8): bays(s,F,12,1.6,lv,lv+2.6); bays(s,Bk,12,1.6,lv,lv+2.6)
    bays(s,Rt,3,1.8,1.0,3.8,'arch'); s.win(Rt,0.5,2.2,0.1,3.8,'door'); bays(s,Lf,3,2.0,1.0,4.2,'arch')
    # STAGE3
    s.band(U0,U1,V0,V1,7.9,8.5,mat='trim',off=0.1)
    for i in range(13): s.box(U0+1+i*(W-2)/12-0.3,U0+1+i*(W-2)/12+0.3,V1,V1+0.22,0,8.5,mat='trim')  # deco piers west
    s.box(U1-14,U1,V0,V1,10.0,10.5,mat='roof'); s.steps(Rt,0.5,w=3.4,top=0.6,n=3)
    # Stage 5 judge fix: elevated platform slab on posts along front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    _pa, _pb = _pt(0.06, 0.0), _pt(0.94, 2.4)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), 0.85, 1.05, mat='trim')  # elevated platform slab
    for _t in (0.12, 0.32, 0.5, 0.68, 0.88):
        _p = _pt(_t, 2.25); s.column(_p[0], _p[1], 0, 0.85, 0.12, mat='trim')  # platform posts
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave {}m/total {}m from nomination stories/dimensions + photo proportion.".format(EAVE,TOTAL),photo_credit="NRHP nomination Text/Photos PDFs (cache-ok7-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
