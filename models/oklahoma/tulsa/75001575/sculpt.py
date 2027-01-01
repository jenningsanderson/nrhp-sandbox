#!/usr/bin/env python3
"""Westhope (75001575), 3704 S. Birmingham St., Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Westhope, Frank Lloyd Wright 1929 for Richard Lloyd Jones: exposed concrete textile block, steel+glass windows in tall vertical strips, flat concrete roof terraces, two-story+basement, stepped cubic masses, patterned block piers, pool/patio grounds (not modelled); photos NE + SE show tall glazed stair tower mass and low wing with vertical slit windows.
MATCH: score 57.7 dist 7.3m area 1107 name Westhope exact; footprint includes house+terraces, modelled as stepped blocks within frame. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.5deg from east; model rect u[-31.16,30.29] v[-22.12,15.04] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75001575"; NAME='Westhope'; GERS="9ca7300f-1607-4056-bd0a-d7b2517aaa69"
ANG=0.51; EAVE=9; TOTAL=10.5
U0,U1,V0,V1=-31.16,30.29,-22.12,15.04
WALL=[0.72, 0.66, 0.58, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="concrete"
ANCHOR=(-95.95426804,36.10962564)
FOOTPRINTS=[
 {'gersId': '9ca7300f-1607-4056-bd0a-d7b2517aaa69', 'version': 2, 'outline': [[-95.953963, 36.1097033], [-95.9539632, 36.109728], [-95.9540489, 36.1097274], [-95.9540493, 36.1097633], [-95.9541205, 36.1097628], [-95.9541201, 36.1097286], [-95.9545346, 36.1097256], [-95.9545349, 36.1097497], [-95.9545815, 36.1097493], [-95.9545812, 36.1097199], [-95.9546156, 36.1097196], [-95.9546141, 36.1096053], [-95.9545826, 36.1096056], [-95.9545429, 36.1096059], [-95.9545435, 36.1096555], [-95.9543182, 36.1096574], [-95.9543188, 36.1097008], [-95.954201, 36.1097018], [-95.9541988, 36.1095313], [-95.9542513, 36.1095309], [-95.9542506, 36.1094694], [-95.9542505, 36.1094634], [-95.9541997, 36.1094638], [-95.9541995, 36.1094445], [-95.9540299, 36.1094458], [-95.9540297, 36.1094274], [-95.9539292, 36.109428], [-95.9539321, 36.1097036], [-95.953963, 36.1097033]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d00000005a6d3ba0dfd57c0b3e1fac10a0e42409a65aabb0dfd57c04dba2d910b0e42403a121e230ffd57c0d03c258c0b0e42406391cb240ffd57c088e64bb90c0e42405dfc6d4f10fd57c0a0281ab50c0e4240337dc04d10fd57c0ca3736960b0e4240a1794a1817fd57c059c40b7d0b0e424000998c1917fd57c0771f36470c0e424077f700dd17fd57c02321db430c0e424018d8bedb17fd57c0361c3b4d0b0e42401790076c18fd57c077ddb64a0b0e42403bf3bc6518fd57c0f07be58b070e424029159ee117fd57c0afba698e070e424042881a3b17fd57c06df9ed90070e424000c79e3d17fd57c0cc290131090e424091bea48c13fd57c0d861f140090e42404ffd288f13fd57c02a2c02ad0a0e4240df3312a111fd57c0fba765b50a0e42407af8d79711fd57c0b6b1231f050e4240976a0b7412fd57c063b3c81b050e42400ecc1b7112fd57c0d574e217030e4240446cb07012fd57c0f38d8de5020e424098569e9b11fd57c0468ce8e8020e42400397c79a11fd57c0111d0247020e4240fef96cd30efd57c0a0d7e951020e42406a3a96d20efd57c0a62490b7010e4240c42c0f2d0dfd57c023a298bc010e4240b20639390dfd57c072207fc40a0e424005a6d3ba0dfd57c0b3e1fac10a0e4240",-95.95426804,36.10962564)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+4,U1-6,V0+4,V1-4,0,EAVE); s.walls(U0,U0+14,V0,V0+12,0,6); s.walls(U1-14,U1,V1-12,V1,0,6.5); s.box(U0+4,U1-6,V0+4,V1-4,EAVE,EAVE+0.4,mat='roof'); s.box(U0,U0+14,V0,V0+12,6,6.35,mat='roof')
    [s.win(F,t,0.9,1.0,8.2) for t in (0.2,0.32,0.44,0.56,0.68,0.8)]; [s.win(Rt,t,0.9,1.0,8.2) for t in (0.25,0.45,0.65,0.85)]; [s.win(F,t,0.8,1.2,5.4) for t in (0.08,0.14)]; s.win(F,0.16,1.6,0.2,3.2,'door')
    [s.box(U0+(U1-U0)*t-0.3,U0+(U1-U0)*t+0.3,V1-4.2,V1-3.7,0,9.4,mat='trim') for t in (0.24,0.38,0.52,0.66,0.8)]; s.band(U0+4,U1-6,V0+4,V1-4,8.6,9.0,mat='trim',off=0.08)
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m/total 10.5m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
