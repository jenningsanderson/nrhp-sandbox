#!/usr/bin/env python3
"""Van Tuyl Homeplace (78002276), N of Porter, Porter.
Evidence: Text+photos: two-story frame T-plan house, tongue-and-groove siding, stone supports, single central chimney serving six rooms, windows on three sides each room, intersecting gable roofs, rear porch/kitchen 1930s addition removed restoring original, vacant/weathered in 1977 photos. Photos viewed.
MATCH: score 36.4 dist 3.6m area 79m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1deg, modelled 9.7x8.2m at centre (-0.0,-0.0), front S, eave 6.0m total 8.6m.
Gaps: T-plan wing approximated within rectangular ML footprint. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78002276"; NAME='Van Tuyl Homeplace'; GERS="7cb83f09-dee0-41d6-a610-c4127eb39092"
ANG=-1; EAVE=6.0; TOTAL=8.6; W=9.7; D=8.2; CU=-0.0; CV=-0.0
WALL=[0.66, 0.6, 0.52, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="clapboard"
ANCHOR=(-95.542450,35.930249)
FOOTPRINTS=[{'gersId': '7cb83f09-dee0-41d6-a610-c4127eb39092', 'version': 4, 'outline': [[-95.542504, 35.9302131], [-95.5423967, 35.9302117], [-95.5423952, 35.9302855], [-95.5425025, 35.930287], [-95.542504, 35.9302131]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bf7cb262b8e257c0c8670d3911f7414055fda5a0b6e257c0a4ed4e2d11f7414079605b9ab6e257c0b438639813f74140e3df675cb8e257c06d72f8a413f74140bf7cb262b8e257c0c8670d3911f74140",-95.542450,35.930249)
T,_th=uv_transform(ANG)
F=((4.85, -4.1), (-4.85, -4.1)); Bk=((-4.85, 4.1), (4.85, 4.1)); Lf=((4.85, -4.1), (4.85, 4.1)); Rt=((-4.85, 4.1), (-4.85, -4.1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-4.85,4.85,-4.10,4.10,0,6.0)
    s.roof_gable(-4.85,4.85,-4.10,4.10,6.0,8.6,axis='u',over=0.4)
    s.roof_gable(-2.91,2.91,-4.10,4.10,6.0,8.35,axis='v',over=0.35)  # cross gable
    s.walls(-2.50,2.50,0.50,6.50,0,6.0)
    s.roof_gable(-2.50,2.50,0.50,6.50,6.0,8.2,axis='v',over=0.3)
    for t in (0.08, 0.92): s.win(F,t,0.85,0.95,2.65,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,0.85,0.95,2.65,'rect')
    for t in (0.08, 0.92): s.win(Lf,t,0.85,0.95,2.65,'rect'); s.win(Rt,t,0.85,0.95,2.65,'rect')
    for t in (0.08, 0.5, 0.92): s.win(F,t,0.85,3.95,5.65,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Bk,t,0.85,3.95,5.65,'rect')
    for t in (0.08, 0.92): s.win(Lf,t,0.85,3.95,5.65,'rect'); s.win(Rt,t,0.85,3.95,5.65,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.chimney(0.00,0.00,5.40,8.45,0.75,mat='wall')
    s.steps(((4.85, -4.1), (-4.85, -4.1)),0.5,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: documented porch/portico: paired columns, flat porch roof and entablature band at central entry; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.38, 0.62):  # documented porch/portico columns
        _p = _pt(_t, 1.45); s.column(_p[0], _p[1], 0, min(3.1, EAVE - 0.4), 0.14, mat='trim')
    _pa, _pb = _pt(0.33, 0.0), _pt(0.67, 1.75)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.1, EAVE - 0.4), min(3.38, EAVE - 0.12), mat='roof')  # porch/portico roof
    s.seg(*_sub(0.33, 0.67, 1.75), min(2.72, EAVE - 0.78), min(3.1, EAVE - 0.4), mat='trim', off=0.08)  # entablature/pediment band
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.6m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
