#!/usr/bin/env python3
"""Parkinson, Amos, House (82003712), 601 N. Parkinson, Wagoner.
Evidence: Territorial Homes text+photos: two-story T-shaped weatherboard 40x40ft intersecting gable roof clipped north/south gables hipped front gable, circular corner porch conical roof columns weathervane, front pedimented porch ornamental gable, dormer/balcony above, tall 1/1 windows Greek Revival lintels, three-sided bay SW, rear gable+chimney. Photos viewed.
MATCH: identity_held: nearest candidate dist21.8m score18.2 area298m2 height6.7m; size/height convergence, northern candidate lower/flatter rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 12.2x12.2m at centre (0.65,-0.62), front S, eave 6.0m total 9.0m.
Gaps: identity confidence medium-low; footprint larger than 40x40ft (porches/additions). No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003712"; NAME='Parkinson, Amos, House'; GERS="8ee93625-b213-46cc-9cfd-8411ddb03ab3"
ANG=0; EAVE=6.0; TOTAL=9.0; W=12.2; D=12.2; CU=0.65; CV=-0.62
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.88, 0.82, 0.7, 1]; TEXTURE="clapboard"
ANCHOR=(-95.374484,35.965143)
FOOTPRINTS=[{'gersId': '8ee93625-b213-46cc-9cfd-8411ddb03ab3', 'version': 4, 'outline': [[-95.3745736, 35.9651293], [-95.3745843, 35.9651296], [-95.3745874, 35.9650593], [-95.3744361, 35.9650548], [-95.3744358, 35.9650613], [-95.3743729, 35.9650595], [-95.374367, 35.9651905], [-95.3744473, 35.9651928], [-95.3744462, 35.965218], [-95.3744958, 35.9652194], [-95.3744968, 35.9651977], [-95.3745704, 35.9651999], [-95.3745736, 35.9651293]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000007b7c8c03f9d757c0a8f45d5b89fb414015866d30f9d757c06633e25d89fb4140981f6e3df9d757c0af192a1087fb414046fcd4c2f6d757c0856c6aea86fb4140e7dc92c1f6d757c05011f12087fb41408e80c0b9f5d757c0d998d71187fb4140e86c01a1f5d757c077f4bf5c8bfb4140d5e4cef1f6d757c0d62a0b708bfb414022c731edf6d757c059c16f438cfb4140525f3bbdf7d757c07d3b2e4f8cfb41403a1d6dc1f7d757c053d625998bfb41402d8320f6f8d757c01e4d9aab8bfb41407b7c8c03f9d757c0a8f45d5b89fb4140",-95.374484,35.965143)
T,_th=uv_transform(ANG)
F=((6.75, -6.72), (-5.449999999999999, -6.72)); Bk=((-5.449999999999999, 5.4799999999999995), (6.75, 5.4799999999999995)); Lf=((6.75, -6.72), (6.75, 5.4799999999999995)); Rt=((-5.449999999999999, 5.4799999999999995), (-5.449999999999999, -6.72))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-5.45,6.75,-6.72,5.48,0,6.0)
    s.roof_gable(-5.45,6.75,-6.72,5.48,6.0,9.0,axis='u',over=0.4)
    s.roof_gable(-3.01,4.31,-6.72,5.48,6.0,8.75,axis='v',over=0.35)  # cross gable
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.9,0.95,2.85,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.9,0.95,2.85,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,0.9,0.95,2.85,'rect'); s.win(Rt,t,0.9,0.95,2.85,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(F,t,0.9,3.95,5.75,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(Bk,t,0.9,3.95,5.75,'rect')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,0.9,3.95,5.75,'rect'); s.win(Rt,t,0.9,3.95,5.75,'rect')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.cyl(-4.25,-6.32,2.6,0.2,0.55,mat='trim',seg=14)  # round porch deck
    s.cone(-4.25,-6.32,3.0,3.2,5.6,seg=14)  # conical porch roof
    s.column(-5.32,-4.23,0.55,3.2,0.11,mat='trim')
    s.column(-6.46,-5.52,0.55,3.2,0.11,mat='trim')
    s.column(-6.41,-7.25,0.55,3.2,0.11,mat='trim')
    s.column(-5.18,-8.48,0.55,3.2,0.11,mat='trim')
    s.column(-3.45,-8.53,0.55,3.2,0.11,mat='trim')
    s.column(-2.16,-7.39,0.55,3.2,0.11,mat='trim')
    s.box(-2.28,8.95,-8.92,-6.72,0.25,0.5,mat='trim')  # porch deck
    s.box(-2.28,8.95,-8.92,-6.72,3.10,3.32,mat='roof')  # porch roof
    s.column(-2.03,-8.67,0.5,3.10,0.11,mat='trim')
    s.column(3.33,-8.67,0.5,3.10,0.11,mat='trim')
    s.column(8.70,-8.67,0.5,3.10,0.11,mat='trim')
    s.rail(((-2.2780000000000005, -8.92), (8.946, -8.92)),0.5,1.35,n=11)
    s.dormer(0.65,-5.62,'S',5.50,w=1.5,h=1.5,depth=1.4)
    s.chimney(2.65,2.38,5.40,8.85,0.75,mat='wall')
    s.steps(((6.75, -6.72), (-5.449999999999999, -6.72)),0.72,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; entry transom light and continuous sill band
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.0m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
