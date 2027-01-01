#!/usr/bin/env python3
"""Oklahoma State Bank Building (84003146), Baty and Main Sts., Mulhall.
Evidence: Text+photo: 1908 two-story Richardsonian Romanesque bank, coursed ashlar native sandstone east/south, random ashlar north/west, cutaway SE corner entry double wood door with 1/1 window above, round arches frame all openings, sandstone pilasters corners/entry, water tables, lug sills, two interior chimneys near west wall, east wall four arched windows each floor in photo. Photo viewed.
MATCH: identity_held: assumptive nearest 9.9m score 30.1 at Baty/Main corner, size fits two-story bank. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90deg, modelled 12.7x8.3m at centre (0.0,0.0), front S, eave 7.6m total 8.2m.
Gaps: cutaway corner simplified to steps/door position; flat roof inferred. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003146"; NAME='Oklahoma State Bank Building'; GERS="807f3f68-566c-4905-a66f-42e4f87b5463"
ANG=90; EAVE=7.6; TOTAL=8.2; W=12.7; D=8.3; CU=0.0; CV=0.0
WALL=[0.62, 0.44, 0.32, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="ashlar"
ANCHOR=(-97.407270,36.065063)
FOOTPRINTS=[{'gersId': '807f3f68-566c-4905-a66f-42e4f87b5463', 'version': 1, 'outline': [[-97.4072233, 36.06512], [-97.4073158, 36.06512], [-97.4073158, 36.0650051], [-97.4072233, 36.0650051], [-97.4072233, 36.06512]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d4ea50f20f5a58c0632827da5508424039094a76115a58c0632827da5508424039094a76115a58c05f494d1652084240d4ea50f20f5a58c05f494d1652084240d4ea50f20f5a58c0632827da55084240",-97.407270,36.065063)
T,_th=uv_transform(ANG)
F=((6.35, -4.15), (-6.35, -4.15)); Bk=((-6.35, 4.15), (6.35, 4.15)); Lf=((6.35, -4.15), (6.35, 4.15)); Rt=((-6.35, 4.15), (-6.35, -4.15))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-6.35,6.35,-4.15,4.15,0,7.6)
    s.box(-6.35,6.35,-4.15,4.15,7.6,7.88,mat='roof')  # flat roof/parapet cap
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.9,0.95,2.85,'arch')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.9,0.95,2.85,'arch')
    for t in (0.08, 0.92): s.win(Lf,t,0.9,0.95,2.85,'arch'); s.win(Rt,t,0.9,0.95,2.85,'arch')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.9,4.75,6.65,'arch')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.9,4.75,6.65,'arch')
    for t in (0.08, 0.92): s.win(Lf,t,0.9,4.75,6.65,'arch'); s.win(Rt,t,0.9,4.75,6.65,'arch')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.band(-6.35,6.35,-4.15,4.15,7.10,7.42,mat='trim',off=0.08)
    s.chimney(-4.00,-2.00,7.00,8.05,0.75,mat='wall')
    s.chimney(-4.00,2.00,7.00,8.05,0.75,mat='wall')
    s.steps(((6.35, -4.15), (-6.35, -4.15)),0.12,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.2m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
