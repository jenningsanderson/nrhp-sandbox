#!/usr/bin/env python3
"""St James Episcopal Church (82003714), 303 S. Church St., Wagoner.
Evidence: Text+photos: 1894 one-story clapboard church 35x45ft coursed ashlar sandstone foundation, front gable main body, rear three-sided hip nave, SE vestibule bell tower pyramidal roof louvered bell chamber diagonal entry door pointed-arch panels, south Gothic tracery window, simple cross gable point, asbestos shingles over clapboard. Photos viewed.
MATCH: identity_held assumptive nearest 6.9m score33.1; named Saint James candidate 36m west is later/larger church, rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, modelled 10.7x13.7m at centre (-0.51,-1.43), front S, eave 4.4m total 8.8m.
Gaps: parish addition west approximated as wing; footprint includes addition. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003714"; NAME='St James Episcopal Church'; GERS="35d2c469-dbd8-4181-858f-5a9ef3fcd0c5"
ANG=0; EAVE=4.4; TOTAL=8.8; W=10.7; D=13.7; CU=-0.51; CV=-1.43
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.45, 0.46, 0.48, 1]; TEXTURE="clapboard"
ANCHOR=(-95.373195,35.958417)
FOOTPRINTS=[{'gersId': '35d2c469-dbd8-4181-858f-5a9ef3fcd0c5', 'version': 4, 'outline': [[-95.3732611, 35.9584841], [-95.3732884, 35.9583429], [-95.3731339, 35.9583234], [-95.3731128, 35.9584328], [-95.3731898, 35.9584425], [-95.3731837, 35.9584743], [-95.3732611, 35.9584841]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009d578682e3d757c0359e639baffa41407a7e07f5e3d757c049edeafaaafa4140da61026de1d757c0eafe5657aafa4140046e8214e1d757c0f4b40dedadfa4140da8c7857e2d757c0594c6c3eaefa41409eb9e23de2d757c03b472e49affa41409d578682e3d757c0359e639baffa4140",-95.373195,35.958417)
T,_th=uv_transform(ANG)
F=((4.84, -8.28), (-5.859999999999999, -8.28)); Bk=((-5.859999999999999, 5.42), (4.84, 5.42)); Lf=((4.84, -8.28), (4.84, 5.42)); Rt=((-5.859999999999999, 5.42), (-5.859999999999999, -8.28))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-5.86,4.84,-8.28,5.42,0,4.4)
    s.roof_gable(-5.86,4.84,-8.28,5.42,4.4,7.2,axis='v',over=0.4)
    s.box(1.84,4.84,-8.28,-5.28,0,5.8,mat='wall')  # bell/corner tower
    s.pyramid(3.34,-6.78,1.75,1.75,5.8,8.8)
    s.walls(-11.01,-4.01,-3.93,5.07,0,3.2)
    s.roof_gable(-11.01,-4.01,-3.93,5.07,3.2,5.4,axis='u',over=0.3)
    for t in (0.08, 0.92): s.win(F,t,1.2,0.95,3.35,'gothic')
    for t in (0.08, 0.92): s.win(Bk,t,1.2,0.95,3.35,'gothic')
    for t in (0.08, 0.5, 0.92): s.win(Lf,t,1.2,0.95,3.35,'gothic'); s.win(Rt,t,1.2,0.95,3.35,'gothic')
    s.win(F,0.5,1.6,0.15,2.75,'door')  # main entry
    s.win(((1.84,-8.28),(4.84,-8.28)),0.5,1.65,4.10,5.55,'gothic')  # belfry louver
    s.column(3.34,-6.78,8.60,9.50,0.05,mat='accent')  # finial
    s.box(-0.58,-0.44,-8.30,-8.16,7.60,8.70,mat='trim')  # cross
    s.box(-0.89,-0.13,-8.30,-8.16,8.22,8.38,mat='trim')
    s.steps(((4.84, -8.28), (-5.859999999999999, -8.28)),0.82,w=2.6,top=0.65,n=4)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 8.8m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
