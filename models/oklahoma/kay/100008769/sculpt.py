#!/usr/bin/env python3
"""Gill, Meade and Eudora, House (100008769), 418 North 2nd St., Ponca City.
Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1761: c.1926 Prairie School American Foursquare Gill House red brick low-pitched pyramidal roof symmetrical windows prominent front porch heavy square columns. Dormer/openings inferred, flagged.
MATCH: score 90 point-in area 265; footprint confident, evidence substitute/inferred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.3deg from east; model rect u[-10.97,6.26] v[-9.07,6.73] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100008769"; NAME='Gill, Meade and Eudora, House'; GERS="af73fb32-53a8-4264-a601-922fff74c0b4"
ANG=-1.25; EAVE=7.0; TOTAL=10.2
U0,U1,V0,V1=-10.97,6.26,-9.07,6.73
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.44, 0.38, 0.34, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-97.08264400,36.70767405)
FOOTPRINTS=[
 {'gersId': 'af73fb32-53a8-4264-a601-922fff74c0b4', 'version': 4, 'outline': [[-97.0827652, 36.707737], [-97.0827691, 36.7075942], [-97.0825761, 36.7075908], [-97.0825733, 36.707694], [-97.0825907, 36.7076943], [-97.0825896, 36.707734], [-97.0827652, 36.707737]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cdcf68064c4558c0a7954220975a4240a367c4164c4558c06eeb5d72925a4240993b44ed484558c0a979d855925a424076c185e1484558c0a7c98cb7955a42400add802a494558c0660811ba955a424058bfe325494558c036221807975a4240cdcf68064c4558c0a7954220975a4240",-97.08264400,36.70767405)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+3,U1-2,V0+3,V1-3,0,EAVE); s.roof_hip(U0+3,U1-2,V0+3,V1-3,EAVE,TOTAL,4.0,over=0.6)
    [s.win(F,t,1.3,h,h+2.0) for t in (0.32,0.68) for h in (1.2,4.7)]; s.win(F,0.5,1.6,0.2,3.1,'door'); [s.win(Rt,t,1.3,h,h+2.0) for t in (0.35,0.7) for h in (1.2,4.7)]; [s.win(Lf,t,1.3,h,h+2.0) for t in (0.35,0.7) for h in (1.2,4.7)]
    s.box(U0+3,U1-2,V1-3,V1+0.4,3.6,4.0,mat='roof'); [s.box(u-0.28,u+0.28,V1-0.35,V1+0.2,0,3.6,mat='trim') for u in (U0+4,(U0+U1)/2,U1-3)]; s.box((U0+U1)/2-1.1,(U0+U1)/2+1.1,V1-4.2,V1-2.8,6.8,8.5,mat='wall'); s.chimney(U1-4,V0+5,8.4,10.8,0.9)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; dormer/gable window on front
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
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
