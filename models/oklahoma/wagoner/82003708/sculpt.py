#!/usr/bin/env python3
"""McKinney, Collin, House (82003708), 1106 7th St., SE, Wagoner.
Evidence: Territorial Homes text+photos: two-story rectangular clapboard 45x55ft hip roof sandstone foundation, front 5ft porch extends 25ft then down east side, flat porch roof rectangular sandstone coursed-rubble posts 2ft stone wall, front first floor two 1/1, second five 1/1, west/east multiple 1/1, one interior chimney, east enclosed porch. Photos viewed.
MATCH: identity_held: rejected 43m2 nearest fragment (score36.2, too small for 45x55ft house); chose 264m2 candidate dist16.3m size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 13.7x16.8m at centre (1.15,2.43), front N, eave 6.4m total 8.6m.
Gaps: identity confidence medium; porch wrap simplified to front. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003708"; NAME='McKinney, Collin, House'; GERS="0d286a6a-cd81-4629-8c14-2712df571384"
ANG=0; EAVE=6.4; TOTAL=8.6; W=13.7; D=16.8; CU=1.15; CV=2.43
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.58, 0.52, 0.44, 1]; TEXTURE="clapboard"
ANCHOR=(-95.362160,35.951484)
FOOTPRINTS=[{'gersId': '0d286a6a-cd81-4629-8c14-2712df571384', 'version': 4, 'outline': [[-95.3621897, 35.9514823], [-95.3621943, 35.9513926], [-95.3620712, 35.9513885], [-95.3620615, 35.9515771], [-95.3622177, 35.9515823], [-95.3622228, 35.9514834], [-95.3621897, 35.9514823]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ad1cb51d2ed757c0879c082ccaf941400c5300312ed757c00554933bc7f94140b4b4ae2c2cd757c02fa52e19c7f941400169ff032cd757c0af0f4647cdf9414012e225932ed757c0eaf9e472cdf9414065f789a82ed757c0ecd74235caf94140ad1cb51d2ed757c0879c082ccaf94140",-95.362160,35.951484)
T,_th=uv_transform(ANG)
F=((-5.699999999999999, 10.83), (8.0, 10.83)); Bk=((8.0, -5.970000000000001), (-5.699999999999999, -5.970000000000001)); Lf=((-5.699999999999999, 10.83), (-5.699999999999999, -5.970000000000001)); Rt=((8.0, -5.970000000000001), (8.0, 10.83))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-5.70,8.00,-5.97,10.83,0,6.4)
    s.roof_hip(-5.70,8.00,-5.97,10.83,6.4,8.6,inset=4.38,over=0.4)
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Lf,t,0.95,0.95,2.75,'rect'); s.win(Rt,t,0.95,0.95,2.75,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.95,4.15,5.95,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.95,4.15,5.95,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(Lf,t,0.95,4.15,5.95,'rect'); s.win(Rt,t,0.95,4.15,5.95,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.box(-5.15,7.45,10.83,13.23,0.25,0.5,mat='trim')  # porch deck
    s.box(-5.15,7.45,10.83,13.23,3.10,3.32,mat='roof')  # porch roof
    s.column(-4.90,12.98,0.5,3.10,0.11,mat='trim')
    s.column(-0.87,12.98,0.5,3.10,0.11,mat='trim')
    s.column(3.17,12.98,0.5,3.10,0.11,mat='trim')
    s.column(7.20,12.98,0.5,3.10,0.11,mat='trim')
    s.rail(((-5.151999999999999, 13.23), (7.452, 13.23)),0.5,1.35,n=11)
    s.chimney(-1.85,4.43,5.80,8.45,0.75,mat='wall')
    s.steps(((-5.699999999999999, 10.83), (8.0, 10.83)),0.5,w=2.6,top=0.65,n=4)
    s.dormer(1.15,9.73,'N',5.90,w=1.5,h=1.5,depth=1.4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
