#!/usr/bin/env python3
"""Southern Hotel (78002220), 319 S. Grand St., El Reno.
Evidence: Section 7 + Photo viewed. Southern Hotel: 3-storey brick/reinforced-concrete 85x125ft new section joined over alley to older 3-storey 50x125ft 1906 section, >200ft W facade on Grand, regular sash windows, flat roof parapet, large painted SOUTHERN HOTEL sign.
MATCH: matches: no candidates. Rescued nearest dist4.6m area1361; identity confident by size, complex footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 49.9m at -66.9deg, v depth 27.2m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="78002220"; NAME="Southern Hotel"; GERS="856354ca-1855-4573-9331-bb5d8c8a237c"
ANG=-66.9; EAVE=10.5; TOTAL=11.2; W=49.9; D=27.2
WALL=[0.42, 0.22, 0.18, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-97.95795004,35.53092939)
FOOTPRINTS=[
 {'gersId': '856354ca-1855-4573-9331-bb5d8c8a237c', 'version': 4, 'outline': [[-97.958034, 35.5312779], [-97.9581868, 35.5312761], [-97.9581765, 35.5307043], [-97.9577571, 35.5307094], [-97.9577591, 35.5308195], [-97.9578288, 35.5308186], [-97.9578306, 35.5309158], [-97.9580274, 35.5309135], [-97.958034, 35.5312779]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000309dd66d507d58c035cb0aea00c441405e5dbaee527d58c0be52f1da00c44140edd286c3527d58c05c2c561eeec34140c1806fe44b7d58c003571e49eec3414092fcd2ec4b7d58c01f4ab4e4f1c34140afca2a114d7d58c0e48d27ddf1c34140ea86b7184d7d58c000f7860cf5c3414001eb2752507d58c0a0c03bf9f4c34140309dd66d507d58c035cb0aea00c44140",-97.95795004,35.53092939)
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
    # 3 storey(s), 10 front bays, 6 side bays, rect openings (evidence rhythm; bay count scaled to facade length)
    _fb=max(10,min(16,round(W/4.4))); _sb=max(6,min(14,round(D/4.4)))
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
    s.box(-W2*0.72,W2*0.72,D2,D2+0.10,EAVE-1.05,EAVE-0.55,mat='trim')  # sign/inscription band, lettering not modelled
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.18,mat='trim',off=0.09)  # cornice/belt band
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 11.2m from documented storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF (cache-ok5-4)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
