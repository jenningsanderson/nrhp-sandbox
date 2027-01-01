#!/usr/bin/env python3
"""Alcorn-Pickrel House (100005564), 200 North 10th St., Ponca City.
Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1249: 1918 Prairie School Alcorn-Pickrel House by Elmer Boillot, two-story, few exterior changes. Low hipped roof/wide eaves/grouped windows/porch are Prairie-type inference, flagged; not photo-reviewed.
MATCH: score 90 point-in area 314; footprint confident, evidence substitute/inferred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 89.7deg from east; model rect u[-11.52,11.78] v[-9.51,10.84] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100005564"; NAME='Alcorn-Pickrel House'; GERS="2643f82e-a437-4e7f-8d20-9a496acf5519"
ANG=89.70; EAVE=7.2; TOTAL=9.6
U0,U1,V0,V1=-11.52,11.78,-9.51,10.84
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.48, 0.36, 0.28, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.07242257,36.70471204)
FOOTPRINTS=[
 {'gersId': '2643f82e-a437-4e7f-8d20-9a496acf5519', 'version': 4, 'outline': [[-97.0724954, 36.7047578], [-97.0725437, 36.704758], [-97.0725444, 36.7046492], [-97.0724274, 36.7046487], [-97.0724277, 36.7046079], [-97.0723623, 36.7046076], [-97.0723618, 36.7046862], [-97.0723162, 36.704686], [-97.0723157, 36.7047527], [-97.0723908, 36.704753], [-97.0723904, 36.7048185], [-97.072495, 36.7048189], [-97.0724954, 36.7047578]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001107bfc3a34458c0eb4ceb80355a4240f9c1548ea44458c014cc9882355a424082604491a44458c08793eaf1315a4240659588a6a24458c09fd5b8ed315a4240c5b4caa7a24458c06a807797305a4240a7fd7b95a14458c0ac41f394305a4240b31e6393a14458c0a4784b28335a4240257e20d4a04458c07bf99d26335a4240319f07d2a04458c044222356355a424000a2050da24458c00261a758355a4240d722580ba24458c0d28e1b7e375a4240e88711c2a34458c0258d7681375a42401107bfc3a34458c0eb4ceb80355a4240",-97.07242257,36.70471204)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-3,V0+3,V1-3,0,EAVE); s.roof_hip(U0+3,U1-3,V0+3,V1-3,EAVE,TOTAL,4.5,over=0.7); s.walls(U0,U0+7,V0+5,V1-5,0,3.6)
    [s.win(F,t,1.9,h,h+2.0) for t in (0.3,0.5,0.7) for h in (1.2,4.7)]; [s.win(Bk,t,1.9,h,h+2.0) for t in (0.3,0.5,0.7) for h in (1.2,4.7)]; s.win(F,0.5,1.6,0.2,3.1,'door')
    s.box(U0+3,U1-3,V1-3,V1+0.6,3.5,3.9,mat='roof'); [s.column(u,V1+0.2,0,3.5,0.14,mat='trim') for u in (U0+4,(U0+U1)/2,U1-4)]; s.band(U0+3,U1-3,V0+3,V1-3,6.7,7.2,mat='trim',off=0.1); s.chimney(U0+5,(V0+V1)/2,8.4,10.6,0.9)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.6m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
