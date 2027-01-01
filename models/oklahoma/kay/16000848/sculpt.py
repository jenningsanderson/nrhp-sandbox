#!/usr/bin/env python3
"""Hatashita, Henry C., House (16000848), 1408 Pioneer Rd., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded photos viewed), Section 7 read. 1927 Mission/Spanish Colonial Hatashita House T-shaped cross-gabled tile roof no overhang 1-story+basement rusticated stone front west gable 3x8-light casements arched attic vent portico stone column/wall scroll tops short arched paneled door large casements sloped stone chimney east rear shed porch stacked stone steps.
MATCH: identity_held: nearest score 23.7 dist 16.3 area 380 elongated incl porch/garage/grounds; house modelled inside frame subset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 63.9deg from east; model rect u[-10.95,18.71] v[-12.05,10.0] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000848"; NAME='Hatashita, Henry C., House'; GERS="6b526f3e-8b13-4148-acf1-ff84712eb1f2"
ANG=63.89; EAVE=4.6; TOTAL=7.6
U0,U1,V0,V1=-10.95,18.71,-12.05,10.0
WALL=[0.72, 0.64, 0.54, 1]; ROOF=[0.62, 0.36, 0.26, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stone"
ANCHOR=(-97.06622532,36.71409262)
FOOTPRINTS=[
 {'gersId': '6b526f3e-8b13-4148-acf1-ff84712eb1f2', 'version': 4, 'outline': [[-97.0663201, 36.714142], [-97.0662854, 36.7141285], [-97.0663245, 36.7140641], [-97.0662399, 36.7140311], [-97.066261, 36.7139964], [-97.0661578, 36.7139561], [-97.0661149, 36.7140267], [-97.0662095, 36.7140636], [-97.0661061, 36.7142339], [-97.066234, 36.7142838], [-97.0663201, 36.714142]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005124a9963e4458c09b594b01695b4240f24c1e053e4458c01e520c90685b42401b9b1da93e4458c0b45fd273665b42402e0c47463d4458c0d869ff5e655b42400400c79e3d4458c01abbe93b645b424005d8eced3b4458c0cd23dae9625b4240d051fd393b4458c0437c163a655b4240cf4bc5c63c4458c0cca1a06f665b42403b6414153b4458c0e71835046c5b424087f8872d3d4458c00388cca66d5b42405124a9963e4458c09b594b01695b4240",-97.06622532,36.71409262)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(-6,10,-8,8,0,EAVE); s.roof_gable(-6,10,-8,8,EAVE,TOTAL,axis='u',over=0.2); s.walls(-10,-5,-5,5,0,5.4); s.roof_gable(-10,-5,-5,5,5.4,8.0,axis='v',over=0.2)
    [s.win(Lf,t,1.3,1.2,3.6) for t in (0.3,0.5,0.7)]; s.win(Lf,0.5,1.0,5.6,6.8,'arch'); [s.win(F,t,2.0,1.1,3.6) for t in (0.45,0.65,0.85)]; s.win(F,0.3,1.5,0.2,3.0,'arch')
    s.box(-10,-4,5,8.5,3.9,4.25,mat='roof'); s.column(-9.4,7.8,0,3.9,0.16,mat='trim'); s.chimney(7,0,6.2,8.8,1.1); s.steps(F,0.3,w=2.2,top=0.6,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
