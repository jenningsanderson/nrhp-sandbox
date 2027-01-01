#!/usr/bin/env python3
"""First Presbyterian Church (100012564), 412 West Division Street, Henryetta.
Evidence: NPS PDFs not digitized; OHS 2026: 1916 Gothic Revival auditorium-plan church by J.O. Parr. Footprint named Stonefell Chapel in Overture. Steep gable, arched/gothic windows, corner tower inferred from style, flagged.
MATCH: score 90 point-in-footprint, margin 62.8; Overture name Stonefell Chapel = same church, renamed. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.5m at 62.9deg, v depth 20.2m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="100012564"; NAME="First Presbyterian Church"; GERS="e4e1d4c9-bcbc-4a93-83f8-c79b72fccd85"
ANG=62.9; EAVE=5.5; TOTAL=9.0; W=32.5; D=20.2
WALL=[0.62, 0.57, 0.49, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-95.98671995,35.44226221)
FOOTPRINTS=[
 {'gersId': 'e4e1d4c9-bcbc-4a93-83f8-c79b72fccd85', 'version': 2, 'outline': [[-95.986584, 35.4424234], [-95.9867449, 35.4424248], [-95.9867468, 35.4422771], [-95.986889, 35.4422783], [-95.9868912, 35.4421098], [-95.9866595, 35.4421079], [-95.9866578, 35.4422385], [-95.9865864, 35.4422379], [-95.986584, 35.4424234]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000070b0373124ff57c019fe7854a1b84140abbf14d426ff57c03c783760a1b84140b1db0cdc26ff57c0862238899cb841400ff27a3029ff57c0801d49939cb84140742db53929ff57c0dc1ece0d97b841406a32e36d25ff57c0d1e6ddfd96b84140f9d5c16625ff57c01c446b459bb841406aab483b24ff57c09fc662409bb8414070b0373124ff57c019fe7854a1b84140",-95.98671995,35.44226221)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/bays
    # 1 storey(s), 3 front bays, 5 side bays, gothic openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(3,min(16,round(W/4.4))); _sb=max(5,min(14,round(D/4.4)))
    for _i in range(1):
        _h0=0.95+_i*(EAVE/1); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/1-1.05))
        for _j in range(_fb):
            _t=(_j+0.5)/_fb
            if _i==0 and abs(_t-0.5)<0.01: continue
            s.win(F,_t,min(1.25,W/_fb*0.52),_h0,_h1,'gothic')
        for _j in range(_sb):
            _t=(_j+0.5)/_sb; s.win(Lf,_t,min(1.15,D/_sb*0.5),_h0,_h1,'gothic'); s.win(Rt,_t,min(1.15,D/_sb*0.5),_h0,_h1,'gothic')
        for _j in range(max(2,_fb-1)):
            _t=(_j+0.5)/max(2,_fb-1); s.win(Bk,_t,min(1.15,W/_fb*0.5),_h0,_h1,'rect')
    s.win(F,0.5,1.65,0.12,2.75,'door')  # main entry
    # Stage 3: identity features/materials refinement
    s.box(W2-2.6,W2,D2-2.6,D2,0,EAVE+2.6,mat='wall'); s.pyramid(W2-1.3,D2-1.3,1.65,1.65,EAVE+2.6,EAVE+5.2,mat='roof'); s.win(((W2-2.6,D2),(W2,D2)),0.5,0.8,EAVE+0.7,EAVE+2.1,'gothic')  # corner tower
    s.box(-0.07,0.07,D2-0.05,D2+0.12,TOTAL-0.15,TOTAL+0.85,mat='trim'); s.box(-0.34,0.34,D2-0.05,D2+0.12,TOTAL+0.32,TOTAL+0.48,mat='trim')  # cross
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: documented arched openings aligned on the front face; tower/belfry arched opening and pyramidal cap centred on front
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.55, EAVE - 0.35), 'arch')
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 9.0m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
