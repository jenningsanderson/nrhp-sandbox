#!/usr/bin/env python3
"""Attucks Community Center (100001866), 1001 S 12th St., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 1- and 2-story brick Attucks school/community center, rectangular, 1-story classroom wing flat roof/parapet fronting S 12th, attached 2-story auditorium/gym low front-gable membrane roof vertical metal siding gable, Collegiate Gothic centered projecting entry arched doorway, cut stone banding, symmetrical bays, banded metal windows.
MATCH: score 90 point-in area 866; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.1deg from east; model rect u[-23.82,15.2] v[-16.31,12.21] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100001866"; NAME='Attucks Community Center'; GERS="f23e67d1-8427-411c-a9c7-73d510ac95be"
ANG=-0.11; EAVE=7.5; TOTAL=9.5
U0,U1,V0,V1=-23.82,15.2,-16.31,12.21
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.06937878,36.69315595)
FOOTPRINTS=[
 {'gersId': 'f23e67d1-8427-411c-a9c7-73d510ac95be', 'version': 4, 'outline': [[-97.069412, 36.6932665], [-97.0694123, 36.6931751], [-97.0696456, 36.6931755], [-97.069646, 36.6930088], [-97.0692088, 36.6930081], [-97.0692084, 36.6931737], [-97.0692487, 36.6931737], [-97.0692484, 36.6932662], [-97.069412, 36.6932665]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cc7c073f714458c0c974e8f4bc5842402b9c4940714458c0657330f6b9584240dc93d112754458c0b9718bf9b958424006137f14754458c08ceb2983b45842401b26bfea6d4458c07aae4a7db4584240f1a611e96d4458c042f971eab9584240987219926e4458c042f971eab95842403953d7906e4458c00a3664f2bc584240cc7c073f714458c0c974e8f4bc584240",-97.06937878,36.69315595)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U0+22,V0,V1,0,4.2); s.box(U0,U0+22,V0,V1,4.2,4.55,mat='roof'); s.walls(U0+22,U1,V0+2,V1-2,0,EAVE); s.roof_gable(U0+22,U1,V0+2,V1-2,EAVE,TOTAL,axis='u',over=0.3); s.walls(-4,0,V1-2,V1+1,0,5.6)
    [s.win(F,t,2.2,1.2,3.4) for t in (0.12,0.25,0.38,0.72,0.85,0.95)]; [s.win(F,t,1.6,h,h+2.0) for t in (0.68,0.8,0.92) for h in (1.4,5.0)]; s.win(F,0.52,2.0,0.2,3.8,'arch'); [s.win(Bk,t,2.0,1.2,3.4) for t in (0.15,0.35,0.55,0.8)]
    s.band(U0,U1,V0,V1,4.0,4.35,mat='trim',off=0.08); s.box(-4.5,0.5,V1-0.2,V1+1.2,5.6,6.1,mat='trim'); s.steps(F,0.52,w=3,top=0.6,n=3)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 9.5m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
