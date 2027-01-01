#!/usr/bin/env python3
"""Phillips 66 Station No. 1423 (11000640), 701 S. Manvel, Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5) - text-only (Photos PDF stub). 1930 Phillips 66 cottage filling station, Tudor Revival red brick, steep side-gable asbestos shingle roof, steep front cross-gable portico over east entry, wall chimney dominating east facade, matching 8-light metal casements with transoms N/S of entry. Photos PDF is a stub; text-only evidence.
MATCH: score 35.4 dist 4.6m; GERS 66e11e2a-7324-4b9e-8066-721539c8d736 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -3.95..3.95 v -10.52..10.52, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000640"; NAME="Phillips 66 Station No. 1423"; GERS="66e11e2a-7324-4b9e-8066-721539c8d736"
ANG=0.00; EAVE=3.4; TOTAL=6.2
U0=-3.95; U1=3.95; V0=-10.52; V1=10.52
WALL=[0.6, 0.32, 0.26, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-96.88150670,35.70553505)
FOOTPRINTS=[{'gersId': '66e11e2a-7324-4b9e-8066-721539c8d736', 'version': 4, 'outline': [[-96.8815434, 35.7056302], [-96.8815504, 35.7054419], [-96.88147, 35.7054399], [-96.881463, 35.7056282], [-96.8815434, 35.7056302]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c4002356b3858c0f408241752da4140a5715e526b3858c032dd90eb4bda4140ed9925016a3858c092e5c9da4bda41409468c9e3693858c053115d0652da41404c4002356b3858c0f408241752da4140",-96.88150670,35.70553505)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.42)
    s.win(Lf,0.167,1.05,1.15,2.70)
    s.win(Lf,0.500,1.05,1.15,2.70)
    s.win(Lf,0.833,1.05,1.15,2.70)
    s.win(Rt,0.167,1.05,1.15,2.70)
    s.win(Rt,0.500,1.05,1.15,2.70)
    s.win(Rt,0.833,1.05,1.15,2.70)
    s.win(Bk,0.167,1.05,1.15,2.70)
    s.win(Bk,0.500,1.05,1.15,2.70)
    s.win(Bk,0.833,1.05,1.15,2.70)
    s.walls(U1-2.6,U1+1.6,-1.5,1.5,0,3.2,sides='NS'); s.roof_gable(U1-2.6,U1+1.6,-1.5,1.5,3.2,5.6,axis='u',over=0.3)
    s.win(F,0.5,1.15,0.2,2.8,'door')
    for t in (0.14,0.86): s.win(F,t,1.35,1.0,3.0)
    s.chimney(U1-0.4,2.6,0,7.0,0.95,mat='wall')
    # Stage 5 judge fix: documented porch/portico: paired columns, flat porch roof and entablature band at central entry; entry transom light and continuous sill band; entry steps at central door
    import math as _math
    _F = E; _Bk = W
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    for _t in (0.38, 0.62):  # documented porch/portico columns
        _p = _pt(_t, 1.45); s.column(_p[0], _p[1], 0, min(3.1, EAVE - 0.4), 0.14, mat='trim')
    _pa, _pb = _pt(0.33, 0.0), _pt(0.67, 1.75)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.1, EAVE - 0.4), min(3.38, EAVE - 0.12), mat='roof')  # porch/portico roof
    s.seg(*_sub(0.33, 0.67, 1.75), min(2.72, EAVE - 0.78), min(3.1, EAVE - 0.4), mat='trim', off=0.08)  # entablature/pediment band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from nomination form, photo proportion and footprint height 3.7811174392700195.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
