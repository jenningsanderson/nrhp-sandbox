#!/usr/bin/env python3
"""Robertson, Dr. William A.T. and Lillian, House (100009664), 202 North 6th Street, Ponca City.
Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1949: 1907 Dutch Colonial Revival Robertson House two-story distinctive cross gambrel roof Palladian windows diamond leaded panes front porch classical Ionic columns. Gambrel approximated by steep gable+dormers, flagged inference.
MATCH: score 90 point-in area 183 margin over 243m2 neighbour; footprint confident, evidence substitute/inferred. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -2.2deg from east; model rect u[-8.97,8.97] v[-5.11,5.11] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100009664"; NAME='Robertson, Dr. William A.T. and Lillian, House'; GERS="037bdb89-8400-45ff-b8ed-ed610ba3554b"
ANG=-2.19; EAVE=7.0; TOTAL=10.6
U0,U1,V0,V1=-8.97,8.97,-5.11,5.11
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.5, 0.42, 0.36, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="wood"
ANCHOR=(-97.07761005,36.70481380)
FOOTPRINTS=[
 {'gersId': '037bdb89-8400-45ff-b8ed-ed610ba3554b', 'version': 4, 'outline': [[-97.0775074, 36.7048569], [-97.0777083, 36.7048631], [-97.0777127, 36.7047707], [-97.0775118, 36.7047645], [-97.0775074, 36.7048569]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ac0c99e1f54458c013ee3ac0385a42402dc83b2cf94458c01e543df4385a4240f83eb03ef94458c0ead621ed355a424076830df4f54458c0df701fb9355a4240ac0c99e1f54458c013ee3ac0385a4240",-97.07761005,36.70481380)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0+2,U1-2,V0+1.4,V1-1.4,0,EAVE); s.roof_gable(U0+2,U1-2,V0+1.4,V1-1.4,EAVE,TOTAL,axis='u',over=0.5); s.walls((U0+U1)/2-3,(U0+U1)/2+3,V1-3,V1-0.8,7.0,9.2)
    [s.win(F,t,1.5,1.2,3.4,'arch') for t in (0.28,0.72)]; s.win(F,0.5,1.6,0.2,3.1,'door'); [s.win(F,t,1.2,4.7,6.7) for t in (0.28,0.5,0.72)]; [s.win(Bk,t,1.2,h,h+2.0) for t in (0.3,0.55,0.8) for h in (1.2,4.7)]
    s.box(U0+2,U1-2,V1-1.4,V1+1.2,3.6,4.0,mat='roof'); [s.column(u,V1+0.9,0,3.6,0.14,mat='trim') for u in (U0+3,U0+6,U1-6,U1-3)]; [s.box(u-0.8,u+0.8,V1-2.4,V1-1.2,7.0,8.7,mat='wall') for u in (U0+5,U1-5)]; s.chimney(U0+4,(V0+V1)/2,8.8,11.2,0.9)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.6m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
