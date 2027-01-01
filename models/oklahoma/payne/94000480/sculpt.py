#!/usr/bin/env python3
"""Cushing Armory (94000480), 218 S. Little Ave., Cushing.
Evidence: Cushing Armory WPA uncoursed white ashlar sandstone, cut-stone parapet/coping castellated facade, T-plan narrower flat-roof administrative section at right angles centered on west elevation of drill hall, west entrance pedimented pilasters/embasures, groups of four steel hopper windows each side, corner pedimented pilasters above roofline, crenelation incisions. Text read, photo viewed.
MATCH: point-in score90 area1432.5 42x38m T-plan footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 43.4m at 177.3deg, v depth 38.8m, front facade at +v (bearing 270).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000480"; NAME='Cushing Armory'; GERS="d2d36149-8bf3-4723-889d-bfb7ac42a5ae"
ANG=177.32; EAVE=7.8; TOTAL=9.0; W=43.45; D=38.77
WALL=[0.84, 0.79, 0.68, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-96.76723591,35.97821984)
FOOTPRINTS=[{'gersId': 'd2d36149-8bf3-4723-889d-bfb7ac42a5ae', 'version': 4, 'outline': [[-96.7672609, 35.9783922], [-96.767261, 35.9783467], [-96.7674434, 35.978347], [-96.7674442, 35.9780895], [-96.7672618, 35.9780892], [-96.7672619, 35.9780515], [-96.7669776, 35.9780509], [-96.7669765, 35.9783917], [-96.7672609, 35.9783922]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f83f76cd1a3158c0acd4a2f43bfd4140c39fe1cd1a3158c02453f4763afd4140fd21ecca1d3158c0e29178793afd4140502047ce1d3158c0cf87670932fd4140169e3cd11a3158c01049e30632fd4140e0fda7d11a3158c0e126a3ca30fd4140ef303729163158c064a99ac530fd41403c139a24163158c0c41671f03bfd4140f83f76cd1a3158c0acd4a2f43bfd4140",-96.76723591,35.97821984)
T,_th=uv_transform(ANG)
U0=-24.12; U1=19.33; V0=-20.07; V1=18.70; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+W*.30,U1,V0,V1,0,EAVE)
    s.box(U0+W*.28,U1+.25,V0-.25,V1+.25,EAVE,TOTAL,mat='roof')
    s.walls(U0,U0+W*.30,CV-D*.24,CV+D*.24,0,5.6)
    s.box(U0-.25,U0+W*.30,CV-D*.26,CV+D*.26,5.6,6.15,mat='roof')
    # Stage 2: openings/features
    s.win(F,.5,1.5,.2,3.2,'door')
    for t in (.14,.24,.34,.42,.58,.66,.76,.86): s.win(F,t,.85,1.7,3.3)
    for seg in (Lf,Rt):
        for t in (.16,.32,.48,.64,.8): s.win(seg,t,1.0,2.2,5.2)
    for t in (.25,.5,.75): s.win(Bk,t,1.2,2.2,5.2)
    # Stage 3: materials/refinement
    for v in (CV-D*.24,CV+D*.24): s.box(U0-.15,U0+.55,v-.45,v+.45,0,6.9,mat='wall')
    for v in (CV-.95,CV+.95): s.box(U0-.15,U0+.5,v-.4,v+.4,0,6.6,mat='wall')
    for v in (V0,V1): s.box(U1-.55,U1+.15,v-.45,v+.45,0,9.3,mat='wall')
    s.band(U0+W*.30,U1,V0,V1,7.35,7.85,mat='trim',off=.12)
    s.band(U0,U0+W*.30,CV-D*.24,CV+D*.24,5.15,5.65,mat='trim',off=.1)
    s.column(U0-1.6,CV,0,8.5,.05,mat='trim')
    s.steps(F,.5,w=2.8,top=.45,n=3)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 9.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
