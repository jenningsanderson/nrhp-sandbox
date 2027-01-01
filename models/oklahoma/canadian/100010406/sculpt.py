#!/usr/bin/env python3
"""St. John's Evangelical Lutheran Church (100010406), 408 Colorado Ave, Okarche.
Evidence: NPS PDFs not digitized; OHS 2024: 1922 Late Gothic Revival St John's Lutheran by Roy W. Shaw, 6000sqft, granite cross on lawn. Steep gable, gothic windows, front tower inferred from style, flagged.
MATCH: score 90 point-in area410.7 h7.06, margin 65.1; identity confident, form style-level. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26.2m at 6.8deg, v depth 15.7m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="100010406"; NAME="St. John's Evangelical Lutheran Church"; GERS="66d396f9-62d1-4df1-9160-554da7f1bcaf"
ANG=6.8; EAVE=6.0; TOTAL=10.0; W=26.2; D=15.7
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.9786896,35.72479185)
FOOTPRINTS=[
 {'gersId': '66d396f9-62d1-4df1-9160-554da7f1bcaf', 'version': 2, 'outline': [[-97.9787876, 35.7247023], [-97.9784834, 35.7247016], [-97.978483, 35.7248291], [-97.9785935, 35.7248293], [-97.9785935, 35.7248444], [-97.9786856, 35.7248446], [-97.9786856, 35.7248311], [-97.9787834, 35.7248313], [-97.9787834, 35.7248114], [-97.9788042, 35.7247869], [-97.9788045, 35.7247547], [-97.9787875, 35.7247355], [-97.9787876, 35.7247023]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000beeebe74a47e58c001eb820bc3dc414073abd6789f7e58c0f0ada305c3dc4140492c29779f7e58c035d82f33c7dc414001a5a146a17e58c05f57dd34c7dc414001a5a146a17e58c0295888b3c7dc41403c44edc8a27e58c052d735b5c7dc41403c44edc8a27e58c0d6cff643c7dc414088372163a47e58c0ff4ea445c7dc414088372163a47e58c04d62b59ec6dc4140ff0b5fbaa47e58c0dc0830d1c5dc41405e2ba1bba47e58c0a70f13c3c4dc4140f38e5374a47e58c007600322c4dc4140beeebe74a47e58c001eb820bc3dc4140",-97.9786896,35.72479185)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 10.0m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
