#!/usr/bin/env python3
"""Stroud School, Old (97001150), 1 mi. E of jct. of I-44 and OK 99, Stroud.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). WPA Old Stroud School rectangular one-story side-gable center dropped cross-gable porch polychromatic stone, paired+ribbon windows, two paneled doors transoms under porch four paired wood columns gable returns, brick chimney, west shed entry (photo).
MATCH: assumptive nearest 11.9m score28.1, identity_held; GERS 3167ce82-24ba-4a15-8b03-ef0eb726e406 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -8.13..4.28 v -10.35..11.9, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97001150"; NAME="Stroud School, Old"; GERS="3167ce82-24ba-4a15-8b03-ef0eb726e406"
ANG=0.00; EAVE=3.9; TOTAL=6.7
U0=-8.13; U1=4.28; V0=-10.35; V1=11.9
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-96.68093645,35.75367219)
FOOTPRINTS=[{'gersId': '3167ce82-24ba-4a15-8b03-ef0eb726e406', 'version': 4, 'outline': [[-96.680919, 35.7537789], [-96.6810236, 35.7537798], [-96.6810264, 35.7535796], [-96.6809121, 35.7535786], [-96.6809113, 35.7536387], [-96.6808899, 35.7536385], [-96.6808891, 35.7536916], [-96.6809202, 35.7536918], [-96.680919, 35.7537789]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000670e492d942b58c01af5b5d37be04140787302e4952b58c055b142db7be041409bedc0ef952b58c06577dc4b75e04140d83c5810942b58c094fb784375e04140853efd0c942b58c0ffbfa03b77e041404f2b3bb3932b58c0d540f33977e04140fc2ce0af932b58c08da262f778e04140e48b5132942b58c0b62110f978e04140670e492d942b58c01af5b5d37be04140",-96.68093645,35.75367219)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=E,W,N,S
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.42)
    s.win(Lf,0.250,1.05,1.15,3.20)
    s.win(Lf,0.750,1.05,1.15,3.20)
    s.win(Rt,0.250,1.05,1.15,3.20)
    s.win(Rt,0.750,1.05,1.15,3.20)
    s.win(Bk,0.250,1.05,1.15,3.20)
    s.win(Bk,0.750,1.05,1.15,3.20)
    s.walls(U1,U1+2.6,-3.2,3.2,0,3.55,sides='NS'); s.roof_gable(U1,U1+2.6,-3.2,3.2,3.55,5.35,axis='u',over=0.3)
    for v in (-2.9,-2.45,2.45,2.9): s.column(U1+2.35,v,0,3.55,0.13,mat='trim')
    s.win(F,0.44,1.05,0.2,2.95,'door'); s.win(F,0.56,1.05,0.2,2.95,'door')
    for t in (0.14,0.28,0.72,0.86): s.win(F,t,1.45,1.25,3.25)
    s.chimney(-2.0,6.5,5.0,7.5,0.8,mat='accent')
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; ribbon/clerestory glazing band across front; entry transom light and continuous sill band; entry steps at central door
    import math as _math
    _F = E; _Bk = W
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.7m from nomination form, photo proportion and footprint height 2.927117347717285.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
