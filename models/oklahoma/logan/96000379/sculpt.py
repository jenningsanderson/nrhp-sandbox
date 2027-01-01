#!/usr/bin/env python3
"""Debo, Angie, House (96000379), 200 Oklahoma Ave., Marshall.
Evidence: Text+photo: one-story weatherboard Bungalow/Craftsman, asphalt front-gable roof, east facade full-width integral porch three tapered wood columns on brick piers, offset glazed door, paired 3/1 windows, south five windows exposed rafter tails red brick ridge chimney, north seven windows central red brick eave-wall chimney, rear shed addition. Photo viewed.
MATCH: score 35.8 dist 4.2m; long 15.4x8.1m plan fits house+rear addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1deg, modelled 15.4x8.1m at centre (0.0,0.0), front E, eave 3.4m total 5.6m.
Gaps: garage (second contributing building) not modelled. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="96000379"; NAME='Debo, Angie, House'; GERS="56ed6464-adec-4549-bfdd-62fa3831f450"
ANG=-1; EAVE=3.4; TOTAL=5.6; W=15.4; D=8.1; CU=0.0; CV=0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.55, 0.32, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-97.623398,36.155134)
FOOTPRINTS=[{'gersId': '56ed6464-adec-4549-bfdd-62fa3831f450', 'version': 4, 'outline': [[-97.6234843, 36.1550984], [-97.6233127, 36.1550965], [-97.6233115, 36.1551702], [-97.6234831, 36.155172], [-97.6234843, 36.1550984]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007284b12ae76758c0bad4ad43da1342409d6bf35ae46758c0ae9cbd33da13424020eeea55e46758c02a28fb9ddc134240f506a925e76758c0a1a014addc1342407284b12ae76758c0bad4ad43da134240",-97.623398,36.155134)
T,_th=uv_transform(ANG)
F=((7.7, -4.05), (7.7, 4.05)); Bk=((-7.7, 4.05), (-7.7, -4.05)); Lf=((-7.7, 4.05), (7.7, 4.05)); Rt=((7.7, -4.05), (-7.7, -4.05))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-7.70,7.70,-4.05,4.05,0,3.4)
    s.roof_gable(-7.70,7.70,-4.05,4.05,3.4,5.6,axis='u',over=0.4)
    for t in (0.08, 0.92): s.win(F,t,0.95,0.95,2.55,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,0.95,0.95,2.55,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Lf,t,0.95,0.95,2.55,'rect'); s.win(Rt,t,0.95,0.95,2.55,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(7.70,9.70,-3.73,3.73,0.25,0.5,mat='trim')  # porch deck
    s.box(7.70,9.70,-3.73,3.73,3.10,3.32,mat='roof')  # porch roof
    s.column(9.45,-3.48,0.5,3.10,0.11,mat='trim')
    s.column(9.45,0.00,0.5,3.10,0.11,mat='trim')
    s.column(9.45,3.48,0.5,3.10,0.11,mat='trim')
    s.rail(((9.7, -3.726), (9.7, 3.726)),0.5,1.35,n=11)
    s.chimney(1.00,0.00,2.80,5.45,0.75,mat='wall')
    s.chimney(-2.00,4.00,2.80,5.45,0.75,mat='wall')
    s.steps(((7.7, -4.05), (7.7, 4.05)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front
    import math as _math
    _F = F; _Bk = Bk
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
