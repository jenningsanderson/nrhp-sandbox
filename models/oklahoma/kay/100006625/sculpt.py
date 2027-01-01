#!/usr/bin/env python3
"""Miller, George and Margaret, House (100006625), 1300 South 8th St., Ponca City.
Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1418: French Eclectic Miller House, excellent local example. Steep roof/dormers/arched entry/stucco are type inference, heavily flagged; not photo-reviewed.
MATCH: score 39.0 dist 1.0 area 168 elongated 21.4x8.3m; footprint accepted, evidence substitute/inferred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 1.5deg from east; model rect u[-12.77,8.66] v[-3.57,4.75] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100006625"; NAME='Miller, George and Margaret, House'; GERS="ca893a1e-8f78-41f2-aad8-a7fb5c11b636"
ANG=1.51; EAVE=6.4; TOTAL=9.4
U0,U1,V0,V1=-12.77,8.66,-3.57,4.75
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.42, 0.36, 0.32, 1]; ACCENT=[0.58, 0.34, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-97.07542510,36.69072685)
FOOTPRINTS=[
 {'gersId': 'ca893a1e-8f78-41f2-aad8-a7fb5c11b636', 'version': 4, 'outline': [[-97.0753787, 36.6907171], [-97.0753278, 36.6907182], [-97.0753296, 36.6907719], [-97.0755695, 36.6907668], [-97.075567, 36.6906915], [-97.075378, 36.6906956], [-97.0753787, 36.6907171]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000029d42e01d34458c0dca4fd6a69584240b25eb12bd24458c041e0377469584240ee1a3e33d24458c076bfaf366b584240cec47421d64458c0cf94e70b6b5842400a6af816d64458c006103e9468584240a0353ffed24458c0dcbea2b66858424029d42e01d34458c0dca4fd6a69584240",-97.07542510,36.69072685)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-2,V0+0.6,V1-0.6,0,EAVE); s.roof_gable(U0+2,U1-2,V0+0.6,V1-0.6,EAVE,TOTAL,axis='u',over=0.4); s.walls(U0,U0+6,V0+1,V1-1,0,5.4)
    [s.win(F,t,1.2,h,h+2.0) for t in (0.3,0.5,0.7,0.88) for h in (1.2,4.2)]; s.win(F,0.42,1.5,0.2,3.1,'arch'); [s.win(Bk,t,1.2,h,h+2.0) for t in (0.35,0.6,0.85) for h in (1.2,4.2)]
    [s.box(u-0.8,u+0.8,V1-1.6,V1-0.4,6.2,7.9,mat='wall') for u in (U0+7,U0+13,U1-5)]; s.chimney(U1-4,(V0+V1)/2,8.2,10.4,0.9); s.band(U0+2,U1-2,V0+0.6,V1-0.6,6.0,6.4,mat='trim',off=0.08)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; dormer/gable window on front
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
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.4m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
