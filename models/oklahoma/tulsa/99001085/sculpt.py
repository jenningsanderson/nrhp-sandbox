#!/usr/bin/env python3
"""Ambassador Hotel (99001085), 1314 S. Main, Tulsa.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok7-3), except where noted. Ambassador Hotel 1929: nine-story+basement brick/limestone Revival, footprint approx 120x45ft, limestone quoins delineating bays, grouped windows, three arched central entrances, ornate parapet/penthouse, flat roof; photo front.
MATCH: exact-name candidate dist 29.4m area 467 height 25.2 chosen over nearer low 778m2 block; 120x45ft=36.6x13.7m matches named footprint bbox - identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.5deg from east; model rect u[-18.4,18.28] v[-9.83,3.73] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99001085"; NAME='Ambassador Hotel'; GERS="4aea4473-6364-4ed9-b4c2-27fe7e13719a"
ANG=0.50; EAVE=30; TOTAL=34
U0,U1,V0,V1=-18.4,18.28,-9.83,3.73
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.98767329,36.14260511)
FOOTPRINTS=[
 {'gersId': '4aea4473-6364-4ed9-b4c2-27fe7e13719a', 'version': 2, 'outline': [[-95.9878028, 36.1426379], [-95.9878783, 36.1426373], [-95.987877, 36.1425147], [-95.987469, 36.1425176], [-95.9874704, 36.1426396], [-95.9875431, 36.1426391], [-95.987543, 36.1426283], [-95.9878027, 36.1426264], [-95.9878028, 36.1426379]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006c393c2938ff57c0c6d56df54112424066bbe76539ff57c0495865f0411242401ede736039ff57c081d9f3eb3d12424016342db132ff57c05d8d47043e12424028710cb732ff57c0a98eb00342124240fd78f9e733ff57c0c0d07eff4112424033198ee733ff57c0f6fde5a441124240a2d9d02838ff57c0eac5f594411242406c393c2938ff57c0c6d56df541124240",-95.98767329,36.14260511)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+1,U1-1,V0+1,V1-1,0,EAVE); s.box(U0+1,U1-1,V0+1,V1-1,EAVE,EAVE+0.6,mat='roof'); s.walls((U0+U1)/2-7,(U0+U1)/2+7,(V0+V1)/2-4,(V0+V1)/2+4,EAVE,TOTAL)
    [s.win(F,t,1.2,h,h+1.8) for t in (0.08,0.18,0.28,0.38,0.5,0.62,0.72,0.82,0.92) for h in range(5,29,3)]; [s.win(Bk,t,1.2,h,h+1.8) for t in (0.12,0.28,0.44,0.6,0.76,0.9) for h in range(5,29,3)]; [s.win(F,t,1.7,0.3,4.0,'arch') for t in (0.42,0.5,0.58)]
    s.band(U0+1,U1-1,V0+1,V1-1,4.3,4.9,mat='trim',off=0.1); s.band(U0+1,U1-1,V0+1,V1-1,28.4,30.0,mat='trim',off=0.12); [s.box(U0+(U1-U0)*t-0.4,U0+(U1-U0)*t+0.4,V1-1.1,V1-0.7,4.9,28.4,mat='trim') for t in (0.03,0.33,0.67,0.97)]
    # Stage 5 judge fix: documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 30m/total 34m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
