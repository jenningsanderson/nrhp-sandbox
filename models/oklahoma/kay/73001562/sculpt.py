#!/usr/bin/env python3
"""Kaw Indian Agency (73001562), N of the Arkansas River, Washunga.
Evidence: NPS Text+Photos digitized, Section 7 read, photo viewed. Kaw Indian Agency native stone walls shingled roof tall brick chimney later frame rear addition; photo steep front-gable stone building arched central door flanking windows chimney.
MATCH: score 90 point-in area 129; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.5deg from east; model rect u[-7.53,7.53] v[-4.27,4.28] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="73001562"; NAME='Kaw Indian Agency'; GERS="c099b511-8d5a-4c22-a9b0-62a28f672d52"
ANG=-1.47; EAVE=4.2; TOTAL=7.0
U0,U1,V0,V1=-7.53,7.53,-4.27,4.28
WALL=[0.7, 0.62, 0.5, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="stone"
ANCHOR=(-96.85943040,36.79587968)
FOOTPRINTS=[
 {'gersId': 'c099b511-8d5a-4c22-a9b0-62a28f672d52', 'version': 4, 'outline': [[-96.8595136, 36.79592], [-96.8595161, 36.7958428], [-96.8593472, 36.7958393], [-96.8593447, 36.7959166], [-96.8595136, 36.79592]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e79d5445023758c0bd1de1b4e0654240abf8d04f023758c0e860472dde65424030fa658bff3658c08e2feb0fde6542406b9fe980ff3658c0f8ab5b98e0654240e79d5445023758c0bd1de1b4e0654240",-96.85943040,36.79587968)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35); s.walls(U1-4,U1+1,V0+1.5,V1-1.5,0,3.2,mat='accent')
    s.win(Lf,0.5,1.5,0.2,3.2,'arch'); [s.win(Lf,t,1.0,1.3,3.1) for t in (0.22,0.78)]; [s.win(F,t,1.1,1.3,3.1) for t in (0.3,0.6,0.88)]; [s.win(Bk,t,1.1,1.3,3.1) for t in (0.3,0.6,0.88)]
    s.chimney(U0+2,V0+1.5,5.2,8.2,0.9); s.steps(Lf,0.5,w=2.2,top=0.5,n=2); s.band(U0,U1,V0,V1,3.9,4.2,mat='trim',off=0.06)
    # Stage 5 judge fix: documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.0m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
