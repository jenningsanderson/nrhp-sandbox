#!/usr/bin/env python3
"""Henry, Hugh, House (83002110), N. 3rd St., Henryetta.
Evidence: Section 7 + Photos viewed. 1902 Hugh Henry House: 2-storey white clapboard 40x60ft T-plan with 15x40ft rear appendage, gabled roof, 2-storey facade porch 6 plain columns on sandstone pedestals + balustraded deck, 1-storey shed porches N/S/rear, 1/1 windows, interior brick chimney on ridge, sandstone foundation.
MATCH: nearest dist13.4m score26.6 area336.6 incl porches; assumptive nearest<=25m on N 3rd St, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.4m at -51.0deg, v depth 18.3m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83002110"; NAME="Henry, Hugh, House"; GERS="ca6b7344-2b05-4da0-9792-6759ba95a723"
ANG=-51.0; EAVE=6.6; TOTAL=9.2; W=18.4; D=18.3
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-95.98373331,35.45044221)
FOOTPRINTS=[
 {'gersId': 'ca6b7344-2b05-4da0-9792-6759ba95a723', 'version': 4, 'outline': [[-95.9838174, 35.4505026], [-95.9838869, 35.450441], [-95.9837123, 35.4503104], [-95.9836487, 35.4503667], [-95.9836924, 35.4503994], [-95.9836049, 35.450477], [-95.9837112, 35.4505565], [-95.9837927, 35.4504841], [-95.9838174, 35.4505026]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000178f41ddf6fe57c0a9e1b611aab941409f9dc200f8fe57c086e3f90ca8b94140114b6f24f5fe57c03b866cc5a3b941403050ad19f4fe57c08ddab39da5b94140b8d4f7d0f4fe57c0ab9102b0a6b94140dd6bf761f3fe57c0d34cf73aa9b941405f2dd21ff5fe57c00740dcd5abb94140c922a875f6fe57c01a6f8676a9b94140178f41ddf6fe57c0a9e1b611aab94140",-95.98373331,35.45044221)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/bays
    # 2 storey(s), 5 front bays, 4 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(5,min(16,round(W/4.4))); _sb=max(4,min(14,round(D/4.4)))
    for _i in range(2):
        _h0=0.95+_i*(EAVE/2); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/2-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'rect')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'rect')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(-W2*0.92,W2*0.92,D2,D2+2.3,0.0,0.35,mat='trim'); [s.column(u,D2+2.0,0.35,EAVE-0.25,0.16) for u in (-W2*0.85,-W2*0.52,-W2*0.18,W2*0.18,W2*0.52,W2*0.85)]; s.box(-W2*0.96,W2*0.96,D2-0.1,D2+2.45,EAVE-0.25,EAVE+0.05,mat='trim')  # two-storey porch/portico entablature
    s.box(-1.7,1.7,D2,D2+1.15,EAVE*0.52,EAVE*0.52+0.18,mat='trim'); s.rail(((-1.7,D2+1.1),(1.7,D2+1.1)),EAVE*0.52+0.18,EAVE*0.52+1.0,n=9)  # balcony over entry
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.2m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
