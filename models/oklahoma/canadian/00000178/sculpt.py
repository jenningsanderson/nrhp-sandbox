#!/usr/bin/env python3
"""El Reno Municipal Swimming Pool Bath House (00000178), 715 S. Morrison, El Reno.
Evidence: Section 7 materials + Photos viewed. 1935 Mission/Spanish Colonial Revival bath house: concrete/clay-tile + brick trim, stepped/curved parapet gables, small steel windows, central entry, 1-storey wings flanking taller centre, flat/asphalt roof behind parapet.
MATCH: matches file: no candidates (Overture fetch hole). Rescued part-40: nearest dist16.8m area171 10x19m W of point; assumptive, identity_held, footprint partial. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 24.0m at 88.4deg, v depth 12.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="00000178"; NAME="El Reno Municipal Swimming Pool Bath House"; GERS="2c33466b-ebcf-45ce-b215-4bc2436baa32"
ANG=88.4; EAVE=4.6; TOTAL=5.6; W=24.0; D=12.0
WALL=[0.7, 0.68, 0.62, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.55, 0.28, 0.22, 1]; TEXTURE="concrete"
ANCHOR=(-97.96523357,35.52554862)
FOOTPRINTS=[
 {'gersId': '2c33466b-ebcf-45ce-b215-4bc2436baa32', 'version': 4, 'outline': [[-97.9651798, 35.525631], [-97.9652816, 35.5256334], [-97.9652874, 35.5254662], [-97.9651855, 35.5254639], [-97.9651798, 35.525631]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a1f07e81c57d58c0c36169e047c341408edb792cc77d58c0b7578bf447c341406a8fcd44c77d58c0a213f87942c34140b3446799c57d58c043ddac6642c34140a1f07e81c57d58c0c36169e047c34140",-97.96523357,35.52554862)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.18,W2+0.18,-D2-0.18,D2+0.18,EAVE,EAVE+0.42,mat='roof')  # flat roof + parapet cap
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bays
    # 1 storey(s), 7 front bays, 3 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(7,min(16,round(W/4.4))); _sb=max(3,min(14,round(D/4.4)))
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
    s.box(-2.3,2.3,D2-0.25,D2+0.22,EAVE,EAVE+1.15,mat='wall'); s.box(-W2,-W2+2.4,D2-0.25,D2+0.22,EAVE,EAVE+0.65,mat='wall'); s.box(W2-2.4,W2,D2-0.25,D2+0.22,EAVE,EAVE+0.65,mat='wall'); s.win(((-2.3,D2+0.22),(2.3,D2+0.22)),0.5,0.85,EAVE+0.25,EAVE+0.95,'disc')  # stepped/curvilinear parapet gable
    s.steps(F,0.5,w=min(3.2,W*0.32),top=0.55,n=3)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.6m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
