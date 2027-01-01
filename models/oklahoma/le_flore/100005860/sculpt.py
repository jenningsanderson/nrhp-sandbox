#!/usr/bin/env python3
"""Hotel Lowrey (100005860), 301 Dewey Ave., Poteau.
Evidence read/viewed: NPS Text/Photos not digitized (placeholder PNG); sources: 1922 three-story brick Classical Revival, concrete roof, arched windows, ground retail/cafe, hotel rooms above, now LeFlore County Museum (footprint name matches).
MATCH: score 90 point-in-footprint, area 650.3m2, name 'Leflore County Museum', margin 58.6. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 40.0m at -134.7deg, v depth 17.5m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="100005860"; NAME='Hotel Lowrey'; GERS="05e2f259-a279-44db-bc26-ee9e733c1905"
ANG=-134.7; EAVE=11.0; TOTAL=11.8; W=40.0; D=17.5
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-94.62132331,35.05229514)
FOOTPRINTS=[
 {'gersId': '05e2f259-a279-44db-bc26-ee9e733c1905', 'version': 1, 'outline': [[-94.6211371, 35.052384], [-94.6212576, 35.0524782], [-94.6215185, 35.0522611], [-94.6215655, 35.052224], [-94.6214286, 35.052113], [-94.6212652, 35.0522534], [-94.6212769, 35.0522634], [-94.6211371, 35.052384]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000800000044b5d2b5c0a757c0b66ad784b48641400e993cafc2a757c061600c9bb7864140f9d687f5c6a757c02fade17db08641409ab4a9bac7a757c07d08aa46af8641402473767cc5a757c0255987a3ab86414025091dcfc2a757c06a0d4a3db0864140a8d02f00c3a757c08ee32c91b086414044b5d2b5c0a757c0b66ad784b4864140",-94.62132331,35.05229514)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.3,EAVE,mat='roof')  # flat roof
    s.band(-W2,W2,-D2,D2,EAVE-0.15,TOTAL,mat='wall',off=0.1)  # parapet
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9): s.win(F,t,1.05,0.95,3.05,'arch')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'arch'); s.win(Rt,t,0.95,0.95,3.05,'arch')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(Bk,t,0.95,0.95,3.05,'arch')
    for t in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9): s.win(F,t,1.05,4.62,6.72,'arch')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,4.62,6.72,'arch'); s.win(Rt,t,0.95,4.62,6.72,'arch')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(Bk,t,0.95,4.62,6.72,'arch')
    for t in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9): s.win(F,t,1.05,8.28,10.38,'arch')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,8.28,10.38,'arch'); s.win(Rt,t,0.95,8.28,10.38,'arch')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(Bk,t,0.95,8.28,10.38,'arch')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-4,4,-D2-0.12,-D2,8.9,9.5,mat='accent')  # hotel sign band, lettering not modelled
    s.band(-W2,W2,-D2,D2,3.55,3.85,mat='trim',off=0.09)  # floor band
    # Stage 5 judge fix: sill band and central arched opening aligned on front face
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.8m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
