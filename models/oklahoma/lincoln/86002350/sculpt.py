#!/usr/bin/env python3
"""Bon Ton House (86002350), 404 N. Fourth St., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). Two-story Bon Ton House approx 32x36ft mansard roof shiplap weatherboard, veranda across east front and 15ft north, pedimented dormers two per side, bay window, chimney (photo).
MATCH: assumptive nearest 19.2m score20.8, identity_held; GERS 093b8bfe-d6c8-4fd1-81d1-e99266735230 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -6.28..6.28 v -5.64..5.64, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002350"; NAME="Bon Ton House"; GERS="093b8bfe-d6c8-4fd1-81d1-e99266735230"
ANG=0.00; EAVE=6.2; TOTAL=9.6
U0=-6.28; U1=6.28; V0=-5.64; V1=5.64
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.34, 0.4, 0.44, 1]; TEXTURE="clapboard"
ANCHOR=(-96.65795970,35.75093705)
FOOTPRINTS=[{'gersId': '093b8bfe-d6c8-4fd1-81d1-e99266735230', 'version': 4, 'outline': [[-96.6580292, 35.750888], [-96.6578925, 35.750886], [-96.6578902, 35.7509861], [-96.6580269, 35.7509881], [-96.6580292, 35.750888]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000097481261d2a58c0bc7a15191de0414028f224e91a2a58c01b834e081de04140f8567fdf1a2a58c013a0015020e04140d9d8db1c1d2a58c0b497c86020e04140097481261d2a58c0bc7a15191de04140",-96.65795970,35.75093705)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL-0.7,min(U1-U0,V1-V0)*0.30,over=0.35)
    s.box(U0+2.2,U1-2.2,V0+2.2,V1-2.2,TOTAL-0.75,TOTAL-0.45,mat='roof')
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,5.65)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,5.65)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,5.65)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,5.65)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,5.65)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,5.65)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,5.65)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,5.65)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,5.65)
    s.box(U1,U1+2.5,V0,V1,3.1,3.36,mat='roof'); s.box(U0,U1,V1,V1+2.5,3.1,3.36,mat='roof')
    for i in range(5):
     v=V0+0.7+i*(V1-V0-1.4)/4; s.column(U1+2.25,v,0,3.1,0.14,mat='trim')
    s.win(F,0.5,1.25,0.3,3.0,'door')
    for v in (-2.8,2.8): s.dormer(U1-1.7,v,'E',6.55,w=1.5,h=1.65,depth=1.6)
    for u in (-2.8,2.8): s.dormer(u,V1-1.7,'N',6.55,w=1.5,h=1.65,depth=1.6); s.dormer(u,V0+1.7,'S',6.55,w=1.5,h=1.65,depth=1.6)
    s.chimney(0,0,8.6,10.6,0.75,mat='wall')
    # Stage 5 judge fix: balcony/veranda/screen railing rhythm with head band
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.6m from nomination form, photo proportion and footprint height 4.60597038269043.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
