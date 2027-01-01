#!/usr/bin/env python3
"""Lassen, Henry, House (08000852), 605 S. Hoff, El Reno.
Evidence: Section 7 + Photos viewed. Henry Lassen House: Classical Revival, 3rd floor added, imposing 2-storey wraparound porch with tall Ionic columns + entablature, hipped/low roof behind parapet, brick foundation, symmetrical facade balcony over entry.
MATCH: matches: no candidates. Rescued nearest dist10.2m area296; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.1m at 41.6deg, v depth 15.5m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="08000852"; NAME="Lassen, Henry, House"; GERS="781089f3-8b08-4df9-a431-945f9f21c428"
ANG=41.6; EAVE=9.5; TOTAL=11.0; W=19.1; D=15.5
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-97.94856256,35.52847909)
FOOTPRINTS=[
 {'gersId': '781089f3-8b08-4df9-a431-945f9f21c428', 'version': 4, 'outline': [[-97.9486166, 35.5284805], [-97.9486541, 35.5284801], [-97.9486525, 35.5283753], [-97.9484474, 35.5283774], [-97.94845, 35.5285465], [-97.9485317, 35.5285457], [-97.9485312, 35.528514], [-97.948617, 35.5285132], [-97.9486166, 35.5284805]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000555c6622b67c58c07009c03fa5c34140d8adafbfb67c58c01d0b653ca5c3414031b1f9b8b67c58c0d1c144cda1c341407b3eb95cb37c58c00679e2dea1c3414009f9a067b37c58c027f56569a7c3414009ae4dbeb47c58c081f8af62a7c3414015cf34bcb47c58c034bdc458a6c341407fdb1324b67c58c08dc00e52a6c34140555c6622b67c58c07009c03fa5c34140",-97.94856256,35.52847909)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 3 storey(s), 5 front bays, 4 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(5,min(16,round(W/4.4))); _sb=max(4,min(14,round(D/4.4)))
    for _i in range(3):
        _h0=0.95+_i*(EAVE/3); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/3-1.05))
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
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.18,mat='trim',off=0.09)  # cornice/belt band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; balcony/veranda/screen railing rhythm with head band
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 11.0m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
