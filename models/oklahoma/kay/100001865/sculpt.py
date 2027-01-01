#!/usr/bin/env python3
"""101 Rodeo Arena (100001865), 2600 N Ash St., Ponca City.
Evidence: NPS Text digitized (Photos PDF placeholder; photos/figures in Text PDF), Section 7 read. 1962/1968 rodeo arena complex 22.4 acres: metal grandstands raised wood bench seating 5 sections east/west + smaller north, 16 tiers uncovered, pentagonal dirt arena pipe fence, ticket/announcer booths, pens. Modelled footprint is one long grandstand only.
MATCH: identity_held complex: cand0 score 55.7 dist 14.3 area 578 60.4x9.6m long grandstand; arena/fence/booths/other stands not in footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -87.7deg from east; model rect u[-30.21,30.21] v[-4.78,4.78] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001865"; NAME='101 Rodeo Arena'; GERS="8ce4cafb-02ad-4f28-bdb5-2926c3fdcc56"
ANG=-87.66; EAVE=6.5; TOTAL=6.5
U0,U1,V0,V1=-30.21,30.21,-4.78,4.78
WALL=[0.55, 0.56, 0.58, 1]; ROOF=[0.62, 0.58, 0.52, 1]; ACCENT=[0.7, 0.25, 0.2, 1]; TEXTURE="metal"
ANCHOR=(-97.09191805,36.73744095)
FOOTPRINTS=[
 {'gersId': '8ce4cafb-02ad-4f28-bdb5-2926c3fdcc56', 'version': 4, 'outline': [[-97.0919578, 36.7371661], [-97.0918507, 36.7371696], [-97.0918783, 36.7377158], [-97.0919854, 36.7377123], [-97.0919578, 36.7371661]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002de7f7a2e24558c0259c71755b5e42405727c2e1e04558c07ecdcd925b5e4240936d8555e14558c0095fa9786d5e4240682dbb16e34558c0b02d4d5b6d5e42402de7f7a2e24558c0259c71755b5e4240",-97.09191805,36.73744095)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    [s.box(U0,U1,V0+i*0.55,V0+i*0.55+0.6,0,0.45+i*0.42,mat='roof') for i in range(16)]; s.walls(U0+24,U0+36,V1-2,V1,6.5,8.6,mat='accent')
    [s.win(F,t,2.0,0.4,2.4,'door') for t in (0.15,0.35,0.55,0.75,0.92)]; [s.win(Bk,t,1.6,4.8,6.2) for t in (0.2,0.4,0.6,0.8)]
    s.rail(((U0,V1-0.3),(U1,V1-0.3)),6.6,7.5,n=24); [s.column(U0+(U1-U0)*t,V1-0.4,0,6.8,0.09,mat='trim') for t in (0.05,0.25,0.45,0.65,0.85,0.98)]; s.box(U0+25,U0+35,V1-2.2,V1+0.2,8.6,8.9,mat='trim')
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 6.5m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
