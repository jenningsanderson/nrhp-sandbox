#!/usr/bin/env python3
"""Carnegie Library (80003257), 215 E. Wade St., El Reno.
Evidence: Section 7 + Photos viewed (interior/1960 addition). Carnegie Library: 2-storey cream brick, classic pedimented portico 4 massive Ionic columns facing Wade, white stone cornices/panels, raised entry stairs; 1960 archives addition W not modelled separately.
MATCH: matches: no candidates. Rescued nearest dist3.2m area556 h7.23; identity confident by size/height. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.3m at 13.9deg, v depth 22.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="80003257"; NAME="Carnegie Library"; GERS="3a86e1cb-8a38-489e-b7a0-57e6a3367082"
ANG=13.9; EAVE=8.5; TOTAL=10.5; W=25.3; D=22.0
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.95191136,35.53166926)
FOOTPRINTS=[
 {'gersId': '3a86e1cb-8a38-489e-b7a0-57e6a3367082', 'version': 4, 'outline': [[-97.9518503, 35.5317936], [-97.9520695, 35.5317931], [-97.952069, 35.5316111], [-97.9519906, 35.5316113], [-97.9519907, 35.5316344], [-97.9519416, 35.5316345], [-97.9519415, 35.5315983], [-97.9518358, 35.5315985], [-97.9517427, 35.5315987], [-97.9517432, 35.5317443], [-97.9518501, 35.5317441], [-97.9518503, 35.5317936]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000054c851deb7c58c06e1c0cd011c441403881e9b4ee7c58c0865edacb11c4414044a2d0b2ee7c58c0655820d50bc441405d46fb69ed7c58c08fd7cdd60bc4414027a6666aed7c58c0dcb694980cc44140ecec759cec7c58c071766b990cc44140228d0a9cec7c58c0fa8dc0690bc441405e0ab4e0ea7c58c0240d6e6b0bc441403bad365ae97c58c04e8c1b6d0bc441402f8c4f5ce97c58c0ce2a7d3210c44140708cae1ceb7c58c0a4abcf3010c44140054c851deb7c58c06e1c0cd011c44140",-97.95191136,35.53166926)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 2 storey(s), 5 front bays, 5 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(5,min(16,round(W/4.4))); _sb=max(5,min(14,round(D/4.4)))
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
    s.box(-W2*0.55,W2*0.55,D2,D2+2.6,0.0,0.5,mat='trim'); [s.column(u,D2+2.25,0.5,EAVE-0.5,0.24) for u in (-W2*0.48,-W2*0.17,W2*0.17,W2*0.48)]; s.box(-W2*0.6,W2*0.6,D2-0.1,D2+2.75,EAVE-0.5,EAVE-0.05,mat='trim'); s.pyramid(0,D2+1.3,W2*0.6,1.45,EAVE-0.05,EAVE+0.85,mat='trim')  # pedimented portico
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.18,mat='trim',off=0.09)  # cornice/belt band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 10.5m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
