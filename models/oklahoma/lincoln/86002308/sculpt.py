#!/usr/bin/env python3
"""Hadley, Walter, House (86002308), 424 W. Seventh St., Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). Two-story Walter Hadley Home approx 30x40ft, hipped roof dormers each side centered, open porch full front, attached carport east, 20/1 and 12/1 windows, narrow sidelights flanking dormer windows (photo).
MATCH: top candidate 52m2 rejected too small (outbuilding); candidate2 134m2 13.2m size-convergence house, identity_held; GERS d57298a7-fed7-4fa5-bbdb-69e7eb60b6d4 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -6.25..6.25 v -5.49..5.5, front N.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002308"; NAME="Hadley, Walter, House"; GERS="d57298a7-fed7-4fa5-bbdb-69e7eb60b6d4"
ANG=0.00; EAVE=5.8; TOTAL=8.2
U0=-6.25; U1=6.25; V0=-5.49; V1=5.5
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.34, 0.4, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-96.65839760,35.75302957)
FOOTPRINTS=[{'gersId': 'd57298a7-fed7-4fa5-bbdb-69e7eb60b6d4', 'version': 4, 'outline': [[-96.6584652, 35.7529799], [-96.6583284, 35.7529813], [-96.65833, 35.7530793], [-96.6584668, 35.7530778], [-96.6584652, 35.7529799]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000076e3384b242a58c0ce8536a561e04140cb01710d222a58c0f2fff4b061e0414072fe2614222a58c0b5650ae764e041401de0ee51242a58c0fc2b75da64e0414076e3384b242a58c0ce8536a561e04140",-96.65839760,35.75302957)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=N,S,W,E
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,min(U1-U0,V1-V0)*0.34,over=0.45)
    s.win(Lf,0.167,1.0,1.05,2.95); s.win(Lf,0.167,1.0,4.15,5.25)
    s.win(Lf,0.500,1.0,1.05,2.95); s.win(Lf,0.500,1.0,4.15,5.25)
    s.win(Lf,0.833,1.0,1.05,2.95); s.win(Lf,0.833,1.0,4.15,5.25)
    s.win(Rt,0.167,1.0,1.05,2.95); s.win(Rt,0.167,1.0,4.15,5.25)
    s.win(Rt,0.500,1.0,1.05,2.95); s.win(Rt,0.500,1.0,4.15,5.25)
    s.win(Rt,0.833,1.0,1.05,2.95); s.win(Rt,0.833,1.0,4.15,5.25)
    s.win(Bk,0.167,1.0,1.05,2.95); s.win(Bk,0.167,1.0,4.15,5.25)
    s.win(Bk,0.500,1.0,1.05,2.95); s.win(Bk,0.500,1.0,4.15,5.25)
    s.win(Bk,0.833,1.0,1.05,2.95); s.win(Bk,0.833,1.0,4.15,5.25)
    s.box(U0,U1,V1,V1+2.4,3.05,3.3,mat='roof')
    for i in range(4):
     u=U0+0.7+i*(U1-U0-1.4)/3; s.column(u,V1+2.15,0,3.05,0.16,mat='trim')
    s.win(F,0.5,1.2,0.25,2.95,'door')
    s.dormer(0,V1-2.1,'N',6.15,w=2.3,h=1.45,depth=1.8); s.dormer(0,V0+2.1,'S',6.15,w=2.3,h=1.45,depth=1.8)
    s.dormer(U1-2.1,0,'E',6.15,w=2.3,h=1.45,depth=1.8); s.dormer(U0+2.1,0,'W',6.15,w=2.3,h=1.45,depth=1.8)
    s.box(U1,U1+4.6,V0+1.0,V1-1.0,2.75,3.0,mat='roof')
    for v in (V0+1.3,V1-1.3): s.column(U1+4.35,v,0,2.75,0.12,mat='trim')
    s.chimney(2.8,1.5,7.0,9.0,0.7,mat='wall')
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; entry steps at central door
    import math as _math
    _F = N; _Bk = S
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
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.2m from nomination form, photo proportion and footprint height 3.4283225536346436.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
