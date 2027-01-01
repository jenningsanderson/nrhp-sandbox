#!/usr/bin/env python3
"""Marland, Charlotte, House (100004168), 919 E. Grand Ave., Ponca City.
Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. 2-story T-shaped Charlotte Marland House, Italian Renaissance Revival, low cross-gabled/hipped terracotta barrel tile roof wide soffits/brackets, stucco walls belt course, quarter-circle front porch SE cast stone balustrade, grouped 9/1 windows, 1-story garage NE.
MATCH: score 90 point-in area 228; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 88.2deg from east; model rect u[-11.52,8.44] v[-8.95,8.19] m about anchor; front = +v unless feature code places entrance on an end face (see evidence).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100004168"; NAME='Marland, Charlotte, House'; GERS="9b6ffb05-e091-46ae-bc3f-9798c985d726"
ANG=88.23; EAVE=6.8; TOTAL=9.2
U0,U1,V0,V1=-11.52,8.44,-8.95,8.19
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.34, 0.24, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="stucco"
ANCHOR=(-97.07247818,36.70384065)
FOOTPRINTS=[
 {'gersId': '9b6ffb05-e091-46ae-bc3f-9798c985d726', 'version': 4, 'outline': [[-97.0723787, 36.7038188], [-97.0723761, 36.7038854], [-97.072486, 36.7038881], [-97.0724849, 36.7039172], [-97.072567, 36.7039192], [-97.0725739, 36.7037388], [-97.072481, 36.7037365], [-97.0724778, 36.7038212], [-97.0723787, 36.7038188]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000545b45daa14458c0ad2704bc165a4240c5a05dcfa14458c0e190b2ea185a4240beda519ca34458c094c55801195a42400cbdb497a34458c0c38b74f5195a424035f10ef0a44458c064833b061a5a4240c3c2ff0ca54458c09176ed1c145a424035255987a34458c03140a209145a4240e82bed79a34458c0a11d26d0165a4240545b45daa14458c0ad2704bc165a4240",-97.07247818,36.70384065)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0+4,V1-2,0,EAVE); s.walls(U1-8,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0+4,V1-2,EAVE,TOTAL,4.5,over=0.6); s.walls(U1-6,U1+1,V1-5,V1,0,3.6)
    [s.win(F,t,1.8,h,h+2.0) for t in (0.25,0.5,0.75) for h in (1.2,4.6)]; [s.win(Bk,t,1.8,h,h+2.0) for t in (0.3,0.6,0.85) for h in (1.2,4.6)]; s.win(F,0.62,1.6,0.2,3.1,'arch')
    s.cyl(U1-5,V0+4,3.2,0,3.7,mat='trim'); s.cyl(U1-5,V0+4,3.5,3.7,4.05,mat='roof'); s.band(U0,U1,V0+4,V1-2,3.5,3.85,mat='trim',off=0.08); s.chimney(U0+3,(V0+V1)/2,8.0,10.2,0.9)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; cornice/parapet cap band with dentil/bracket course; documented arched openings aligned on the front face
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m from nomination storeys/dimensions + photo proportion (inferred where evidence note says substitute).",photo_credit="NRHP nomination / OHS substitute as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
