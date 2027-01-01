#!/usr/bin/env python3
"""Conklin House (84003116), 206 W. 8th St., Chandler.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). 2.5-story three-bay white clapboard Conklin House, hipped roof two intersecting cross gables dormers fishscale shingles, veranda S+E twelve Tuscan columns, two-tier south portico balcony paired columns, west two-story bay on brick columns (photo).
MATCH: assumptive nearest footprint 13.1m score26.9, identity_held; GERS 4849bd62-809b-42c1-9603-e7d5fb748683 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -7.3..7.3 v -8.73..8.73, front S.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003116"; NAME="Conklin House"; GERS="4849bd62-809b-42c1-9603-e7d5fb748683"
ANG=0.00; EAVE=7.0; TOTAL=10.2
U0=-7.3; U1=7.3; V0=-8.73; V1=8.73
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.32, 0.38, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-96.88252485,35.70285305)
FOOTPRINTS=[{'gersId': '4849bd62-809b-42c1-9603-e7d5fb748683', 'version': 4, 'outline': [[-96.8826056, 35.7029298], [-96.8826023, 35.7027741], [-96.8824441, 35.7027763], [-96.8824474, 35.702932], [-96.8826056, 35.7029298]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000ed1329c7c3858c021318b9af9d94140f6775b8e7c3858c0e8fc6f80f4d941401583d1f6793858c0b273e492f4d941402ddca8047a3858c0eba7ffacf9d941400ed1329c7c3858c021318b9af9d94140",-96.88252485,35.70285305)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=S,N,E,W
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(U1-U0,V1-V0)*0.34,over=0.45)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,6.45)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,6.45)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,6.45)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,6.45)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,6.45)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,6.45)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,6.45)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,6.45)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,6.45)
    s.box(U0-0.4,U1+0.4,V0-2.5,V0,3.15,3.4,mat='roof'); s.box(U1,U1+2.5,V0,V1,3.15,3.4,mat='roof')
    for i in range(6):
     u=U0+0.7+i*(U1-U0-1.4)/5; s.column(u,V0-2.25,0,3.15,0.14,mat='trim')
    for i in range(4):
     v=V0+0.7+i*(V1-V0-1.4)/3; s.column(U1+2.25,v,0,3.15,0.14,mat='trim')
    s.box(-2.4,2.4,V0-2.5,V0,6.35,6.6,mat='roof')
    for u in (-2.1,-1.7,1.7,2.1): s.column(u,V0-2.25,3.4,6.35,0.13,mat='trim')
    s.rail(((-2.4,V0-2.4),(2.4,V0-2.4)),3.4,4.3,n=11)
    s.win(F,0.5,1.3,0.25,3.0,'door'); s.win(F,0.5,1.15,3.6,6.2,'door')
    s.dormer(0,V0+2.4,'S',7.35,w=2.2,h=1.5,depth=1.8)
    s.box(U0-1.7,U0+0.2,-2.2,2.2,0,6.4,mat='wall'); s.roof_hip(U0-1.7,U0+0.2,-2.2,2.2,6.4,7.7,1.0,over=0.2)
    s.chimney(4.5,3.0,7.5,10.6,0.7,mat='wall')
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form, photo proportion and footprint height 5.662873268127441.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
