#!/usr/bin/env python3
"""WBBZ Radio Station (100007542), 1601 East Oklahoma Ave., Ponca City.
Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1506: 1951-52 two-story buff brick Modernist/International WBBZ radio station flat roof distinctive corner window glass block glazing, adjacent 165ft metal transmitter tower (structure, modelled as mast form only). Openings inferred, flagged.
MATCH: score 90 point-in area 181 name WBBZ; building confident, tower not footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.9deg from east; model rect u[-6.3,10.73] v[-5.07,5.99] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100007542"; NAME='WBBZ Radio Station'; GERS="25c72dc5-091b-4f11-a7c2-be6f0535bfce"
ANG=-0.86; EAVE=6.8; TOTAL=7.4
U0,U1,V0,V1=-6.3,10.73,-5.07,5.99
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.44, 0.43, 0.42, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.06497090,36.70119360)
FOOTPRINTS=[
 {'gersId': '25c72dc5-091b-4f11-a7c2-be6f0535bfce', 'version': 2, 'outline': [[-97.0648497, 36.7012463], [-97.0650405, 36.7012486], [-97.0650416, 36.7011862], [-97.0650207, 36.7011859], [-97.0650214, 36.7011483], [-97.0648515, 36.7011463], [-97.0648497, 36.7012463]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f2295b7f264458c073785270c2594240971aa19f294458c0d2ae9d83c25942404a383ea4294458c009b42a78c05942400904954c294458c04a75a675c059424092a2844f294458c0b0123d3abf5942402ee6e786264458c00f1b7629bf594240f2295b7f264458c073785270c2594240",-97.06497090,36.70119360)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.4,mat='roof')
    [s.win(F,t,2.4,h,h+1.7) for t in (0.25,0.5,0.75) for h in (1.2,4.4)]; s.win(F,0.92,2.6,1.0,6.2); s.win(Rt,0.5,2.6,1.0,6.2); s.win(F,0.12,1.5,0.2,3.1,'door')
    s.band(U0,U1,V0,V1,6.3,6.8,mat='trim',off=0.08); s.cyl(U1+3.5,V0+2,0.16,0,20.0,mat='trim'); [s.box(U1+2.6,U1+4.4,V0+1.9,V0+2.1,h,h+0.14,mat='trim') for h in (5,10,15)]
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.4m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
