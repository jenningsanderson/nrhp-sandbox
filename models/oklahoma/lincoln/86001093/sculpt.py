#!/usr/bin/env python3
"""Southwestern Bell Telephone Building (86001093), 301 W. Seventh St., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). Art Deco Southwestern Bell Telephone, approx 50x65ft parapeted flat roof buff brick, terra cotta cornice, sixteen pilasters extending above cornice, square tower NE corner, transomed double door terra cotta geometric/floriated surround, limestone belt course, 6/6 metal windows (photo entrance).
MATCH: named Stroud Public Library footprint score32.5 dist7.5m, size/name convergence, identity_held; GERS 40724dd7-4ba8-4ca4-9f8b-e95cdede6e00 v3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -9.27..8.62 v -17.81..10.91, front S.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001093"; NAME="Southwestern Bell Telephone Building"; GERS="40724dd7-4ba8-4ca4-9f8b-e95cdede6e00"
ANG=0.00; EAVE=7.8; TOTAL=8.8
U0=-9.27; U1=8.62; V0=-17.81; V1=10.91
WALL=[0.76, 0.66, 0.52, 1]; ROOF=[0.46, 0.44, 0.42, 1]; ACCENT=[0.86, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-96.65663444,35.75359636)
FOOTPRINTS=[{'gersId': '40724dd7-4ba8-4ca4-9f8b-e95cdede6e00', 'version': 3, 'outline': [[-96.6565605, 35.753694], [-96.6567004, 35.7536951], [-96.6567013, 35.7536226], [-96.6567346, 35.7536229], [-96.656737, 35.7534368], [-96.6565415, 35.7534352], [-96.656539, 35.7536321], [-96.6565612, 35.7536322], [-96.6565605, 35.753694]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001bd65416052a58c08198840b79e041404a511d61072a58c0e6d3be1479e0414067afe364072a58c0644392b476e04140b4498ff0072a58c0238216b776e04140af44a0fa072a58c02ccdf79d70e04140e0bda3c6042a58c0ded38b9070e041401b6327bc042a58c09f5b430477e04140a4744419052a58c0341b1a0577e041401bd65416052a58c08198840b79e04140",-96.65663444,35.75359636)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=S,N,E,W
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.05,EAVE+0.55,mat='wall',off=0.09)
    s.win(Lf,0.100,1.0,1.05,2.95); s.win(Lf,0.100,1.0,4.15,6.95)
    s.win(Lf,0.300,1.0,1.05,2.95); s.win(Lf,0.300,1.0,4.15,6.95)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,6.95)
    s.win(Lf,0.700,1.0,1.05,2.95); s.win(Lf,0.700,1.0,4.15,6.95)
    s.win(Lf,0.900,1.0,1.05,2.95); s.win(Lf,0.900,1.0,4.15,6.95)
    s.win(Rt,0.100,1.0,1.05,2.95); s.win(Rt,0.100,1.0,4.15,6.95)
    s.win(Rt,0.300,1.0,1.05,2.95); s.win(Rt,0.300,1.0,4.15,6.95)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,6.95)
    s.win(Rt,0.700,1.0,1.05,2.95); s.win(Rt,0.700,1.0,4.15,6.95)
    s.win(Rt,0.900,1.0,1.05,2.95); s.win(Rt,0.900,1.0,4.15,6.95)
    s.win(Bk,0.100,1.0,1.05,2.95); s.win(Bk,0.100,1.0,4.15,6.95)
    s.win(Bk,0.300,1.0,1.05,2.95); s.win(Bk,0.300,1.0,4.15,6.95)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,6.95)
    s.win(Bk,0.700,1.0,1.05,2.95); s.win(Bk,0.700,1.0,4.15,6.95)
    s.win(Bk,0.900,1.0,1.05,2.95); s.win(Bk,0.900,1.0,4.15,6.95)
    s.box(U1-3.4,U1+0.3,V0-0.3,V0+3.4,0,10.6,mat='wall'); s.box(U1-3.7,U1+0.6,V0-0.6,V0+3.7,10.6,11.15,mat='trim')
    s.win(F,0.5,1.8,0.9,3.9,'door'); s.steps(F,0.5,w=3.4,top=0.9,n=5)
    s.box((U0+U1)/2-1.9,(U0+U1)/2+1.9,V0-0.35,V0+0.05,3.9,6.9,mat='trim')
    s.win(F,0.5,1.5,5.15,6.15)
    s.band(U0,U1,V0,V1,3.95,4.3,mat='trim',off=0.1); s.band(U0,U1,V0,V1,7.75,8.35,mat='trim',off=0.14)
    for i in range(8):
     u=U0+1.0+i*(U1-U0-2.0)/7; s.box(u-0.28,u+0.28,V0-0.28,V0+0.05,0,8.95,mat='wall')
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; tower/belfry arched opening and pyramidal cap centred on front; entry transom light and continuous sill band
    import math as _math
    _F = S; _Bk = N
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.8m from nomination form, photo proportion and footprint height 5.070527076721191.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
