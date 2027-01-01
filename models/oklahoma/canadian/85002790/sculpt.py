#!/usr/bin/env python3
"""Canadian County Jail (85002790), 300 S. Evans, El Reno.
Evidence: Section 7 + Photos viewed. Canadian County Jail by Solomon Layton: 2-storey banded stone/brick, stone water table, hipped tile roof with raised central section, pedimented central entry, tall wood windows with bars, brick chimney; sheriff residence/jail combined form.
MATCH: matches candidate 2428m2 = modern jail complex rejected merged; rescued 259m2 19x16m dist16.5m SW by size/form, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.5m at 89.3deg, v depth 17.8m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="85002790"; NAME="Canadian County Jail"; GERS="9d320647-7546-4908-96f4-e448f93b99ac"
ANG=89.3; EAVE=7.2; TOTAL=9.6; W=14.5; D=17.8
WALL=[0.62, 0.57, 0.49, 1]; ROOF=[0.6, 0.3, 0.2, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-97.9558518,35.53517172)
FOOTPRINTS=[
 {'gersId': '9d320647-7546-4908-96f4-e448f93b99ac', 'version': 4, 'outline': [[-97.9558603, 35.5351184], [-97.9557396, 35.5351167], [-97.9557374, 35.5352236], [-97.9558581, 35.5352253], [-97.9558577, 35.5352427], [-97.9559489, 35.535244], [-97.9559518, 35.5351022], [-97.9558606, 35.5351009], [-97.9558603, 35.5351184]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000dd02aed02c7d58c072be7dc27ec441407f5f6dd62a7d58c090053bb47ec441401a2433cd2a7d58c01106f93482c4414078c773c72c7d58c0f3be3b4382c441404e48c6c52c7d58c01cf631d582c441406b894b442e7d58c0abb019e082c44140596375502e7d58c04282983a7ec441403c22f0d12c7d58c0b4c7b02f7ec44140dd02aed02c7d58c072be7dc27ec44140",-97.9558518,35.53517172)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,inset=min(W,D)*0.34,over=0.38)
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
    s.box(-min(3.4,W2*0.4),min(3.4,W2*0.4),D2,D2+1.5,0,EAVE+0.35,mat='wall'); s.win((( -min(3.4,W2*0.4),D2+1.5),(min(3.4,W2*0.4),D2+1.5)),0.5,1.7,0.2,3.1,'door'); s.pyramid(0,D2+0.75,min(3.6,W2*0.42),0.95,EAVE+0.35,EAVE+1.15,mat='trim')  # projecting entry pavilion
    s.chimney(W2*0.45,-D2*0.25,EAVE-0.4,TOTAL+0.7,0.72)
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.18,mat='trim',off=0.09)  # cornice/belt band
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.6m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
