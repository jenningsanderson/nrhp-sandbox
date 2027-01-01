#!/usr/bin/env python3
"""Eastside Baptist Church (84000306), 219 N. Osage Ave., Okmulgee.
Evidence: Section 7 + Photos viewed. 1921 Eastside Baptist: 2-storey red brick + raised basement, gently pitched hip roof domed cupola centre, 2-storey pedimented portico W (and N) 4 columns on brick pedestals, paired 1/1 windows 5 bays/floor, Gothic-arched entry window, 10 entry steps.
MATCH: 3 candidates ~20m ambiguous; nearest rejected (h3.5 house-like); chosen 200m2 h6.05 10x20m by height/form convergence, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.4m at 89.5deg, v depth 9.8m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000306"; NAME="Eastside Baptist Church"; GERS="ed86fec5-81af-4361-a4ec-19fb2244cae0"
ANG=89.5; EAVE=7.8; TOTAL=10.0; W=20.4; D=9.8
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-95.95840475,35.62575315)
FOOTPRINTS=[
 {'gersId': 'ed86fec5-81af-4361-a4ec-19fb2244cae0', 'version': 2, 'outline': [[-95.9583514, 35.6256607], [-95.9583495, 35.6258448], [-95.9584581, 35.6258456], [-95.95846, 35.6256615], [-95.9583514, 35.6256607]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da441ca155fd57c03c725aa615d04140d428249955fd57c0932fb2ae1bd041408685a46057fd57c0392c68b51bd041408ca19c6857fd57c0e36e10ad15d04140da441ca155fd57c03c725aa615d04140",-95.95840475,35.62575315)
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
    s.cyl(0,0,1.55,TOTAL-0.45,TOTAL+0.75,mat='wall'); s.cone(0,0,1.8,TOTAL+0.75,TOTAL+2.15,mat='roof',seg=14)  # domed cupola
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.55, EAVE - 0.35), 'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 10.0m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
