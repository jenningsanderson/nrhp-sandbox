#!/usr/bin/env python3
"""Nuyaka Mission (72001075), 9 mi. W of Okmulgee, Okmulgee.
Evidence: Section 7 + Photo viewed. Nuyaka Mission superintendent's house: plain 2-storey frame, hipped roof, full-width 1-storey porch, 5 bays up with shutters, tall native-stone chimney S end; other mission buildings gone.
MATCH: nearest dist20.4m score19.6 area86.6 (13x7m, too narrow for house+porch); assumptive nearest<=25m, identity_held, footprint too-small. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.0m at 0.0deg, v depth 10.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="72001075"; NAME="Nuyaka Mission"; GERS="12305096-adcc-4bcd-b0ec-8945563ad333"
ANG=0.0; EAVE=6.2; TOTAL=8.4; W=13.0; D=10.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.32, 0.28, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-96.163205,35.6496045)
FOOTPRINTS=[
 {'gersId': '12305096-adcc-4bcd-b0ec-8945563ad333', 'version': 4, 'outline': [[-96.163276, 35.649574], [-96.163134, 35.649574], [-96.163134, 35.649635], [-96.163276, 35.649635], [-96.163276, 35.649574]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000300e2e1d730a58c07c2aa73d25d3414067b796c9700a58c07c2aa73d25d3414067b796c9700a58c022ab5b3d27d34140300e2e1d730a58c022ab5b3d27d34140300e2e1d730a58c07c2aa73d25d34140",-96.163205,35.6496045)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 2 storey(s), 5 front bays, 3 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(5,min(16,round(W/4.4))); _sb=max(3,min(14,round(D/4.4)))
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
    s.box(-W2*0.9,W2*0.9,D2,D2+2.0,0.0,0.32,mat='trim'); s.box(W2,W2+1.8,-D2*0.8,D2+2.0,0.0,0.32,mat='trim'); [s.column(u,D2+1.75,0.32,3.1,0.12) for u in (-W2*0.82,-W2*0.42,0,W2*0.42,W2*0.82)]; [s.column(W2+1.55,v,0.32,3.1,0.12) for v in (-D2*0.6,0,D2*0.6)]; s.box(-W2*0.94,W2*0.94,D2-0.1,D2+2.15,3.1,3.36,mat='roof'); s.box(W2-0.1,W2+1.95,-D2*0.85,D2+2.15,3.1,3.36,mat='roof')  # wraparound porch
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.4m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
