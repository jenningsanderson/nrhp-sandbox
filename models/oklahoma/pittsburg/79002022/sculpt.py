#!/usr/bin/env python3
"""Busby Theatre (79002022), Washington Ave. and 2nd St., McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. Busby Theatre: large brick structure with white trim, front organized with paired windows and heavy lintels, attic-level round-arched paired windows, large semicircular fanlight/arch over entrance (photo), stone string courses, flat/parapet roof; photo front viewed.
MATCH: no point-in candidate; chosen 91d3385a dist 37.1m area 490.3, 31.4x17.6m large theatre-scale footprint north of Washington/2nd point; far Okla Theater name candidate rejected (different theatre), smaller 287m2 neighbour rejected on size. identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 73.4deg from east; model rect u[-14.6,16.82] v[-10.65,6.96] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79002022"; NAME='Busby Theatre'; GERS="91d3385a-e8c9-46ec-b911-4bdf26462225"
ANG=73.40; EAVE=13.0; TOTAL=14.0
U0,U1,V0,V1=-14.6,16.82,-10.65,6.96
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.3, 0.3, 0.31, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-95.76671423,34.93408158)
FOOTPRINTS=[
 {'gersId': '91d3385a-e8c9-46ec-b911-4bdf26462225', 'version': 1, 'outline': [[-95.7667943, 34.9340802], [-95.766833, 34.933973], [-95.7666479, 34.933928], [-95.7665497, 34.9341999], [-95.7667005, 34.9342365], [-95.76676, 34.9340719], [-95.7667943, 34.9340802]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009750662813f157c0aa6ba3f08f774140971fb8ca13f157c06b2c616d8c77414003835ac210f157c0cb68e4f38a7741408d1079260ff157c09736c1dc93774140eb54f99e11f157c0601dc70f9577414062f8889812f157c0694e03ab8f7741409750662813f157c0aa6ba3f08f774140",-95.76671423,34.93408158)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='roof')
    [s.win(F,t,1.4,h,h+2.6) for t in (0.15,0.3,0.7,0.85) for h in (2.0,7.0)]; [s.win(F,t,1.2,10.6,12.4,'arch') for t in (0.15,0.3,0.45,0.6,0.75,0.9)]; s.win(F,0.5,5.0,0.4,5.6,'arch'); [s.win(Rt,t,1.3,h,h+2.4) for t in (0.25,0.5,0.75) for h in (2.0,7.0)]
    s.band(U0,U1,V0,V1,6.2,6.6,mat='trim',off=0.09); s.band(U0,U1,V0,V1,12.5,13.0,mat='trim',off=0.12); s.box(U0+8,U1-8,V1,V1+1.2,5.6,6.3,mat='accent')
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet; entry transom light and continuous sill band; entry steps at central door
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 14.0m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
