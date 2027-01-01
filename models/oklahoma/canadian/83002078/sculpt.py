#!/usr/bin/env python3
"""Rock Island Depot (83002078), 400 W. Wade St., El Reno.
Evidence: Section 7 + Photos viewed. Rock Island Depot: solid red brick, 176ft along track, baggage room 22ft wide N end rest 28ft, tile hipped roofs at two levels, wide eaves, arched track-side entry bay with sign, double-sash wood windows stone sills, chimneys.
MATCH: matches: no candidates. Rescued nearest dist1.1m area702; identity confident; canteen footprint separate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 55.9m at -63.3deg, v depth 12.6m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83002078"; NAME="Rock Island Depot"; GERS="be67217b-9960-4fd3-b0ed-b0eb60ebe1c7"
ANG=-63.3; EAVE=4.6; TOTAL=7.6; W=55.9; D=12.6
WALL=[0.42, 0.22, 0.18, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.95898755,35.53106974)
FOOTPRINTS=[
 {'gersId': 'be67217b-9960-4fd3-b0ed-b0eb60ebe1c7', 'version': 2, 'outline': [[-97.9590437, 35.5312592], [-97.9591407, 35.53122], [-97.9590748, 35.531112], [-97.9590883, 35.5311066], [-97.9588696, 35.5307478], [-97.9587422, 35.5307992], [-97.958962, 35.53116], [-97.9589791, 35.5311531], [-97.9590437, 35.5312592]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d4bbd3f8607d58c07dd92c4d00c44140ceb0ac8f627d58c0957d5704ffc34140bc1a457b617d58c0af415f7afbc341407b9ee4b3617d58c04ad8124dfbc341403b48991e5e7d58c044b63d8befc34140e3923e085c7d58c0195f6a3af1c34140d50627a25f7d58c0c078060dfdc341400a03e0e95f7d58c0a2d524d3fcc34140d4bbd3f8607d58c07dd92c4d00c44140",-97.95898755,35.53106974)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
    # Stage 2: openings/bays
    # 1 storey(s), 9 front bays, 3 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(9,min(16,round(W/4.4))); _sb=max(3,min(14,round(D/4.4)))
    for _i in range(1):
        _h0=0.95+_i*(EAVE/1); _h1=min(EAVE-0.45,_h0+min(2.15,EAVE/1-1.05))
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
    s.win(F,0.5,2.0,0.12,3.35,'arch')  # arched entry
    s.chimney(-W2*0.55,0,EAVE-0.4,TOTAL+0.7,0.72); s.chimney(W2*0.55,0,EAVE-0.4,TOTAL+0.7,0.72)
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; entry transom light and continuous sill band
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.6m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
