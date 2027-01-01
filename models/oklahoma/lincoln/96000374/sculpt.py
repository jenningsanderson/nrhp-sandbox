#!/usr/bin/env python3
"""Meeker Town Hall (96000374), 115 N. Fowler St., Meeker.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). WPA Meeker Town Hall rectangular one-story asphalt gable polychromatic sandstone, west facade central door transom paired 1/1 windows, exposed rafter tails, rear vent, attached garage/addition weatherboard similar size (photo).
MATCH: score 38.7 dist 1.3m; GERS b91d9214-749c-40eb-aa69-b47adf3f2554 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -11.37..9.19 v -7.77..8.24, front W.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000374"; NAME="Meeker Town Hall"; GERS="b91d9214-749c-40eb-aa69-b47adf3f2554"
ANG=0.00; EAVE=3.8; TOTAL=6.4
U0=-11.37; U1=9.19; V0=-7.77; V1=8.24
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-96.90246890,35.50386502)
FOOTPRINTS=[{'gersId': 'b91d9214-749c-40eb-aa69-b47adf3f2554', 'version': 4, 'outline': [[-96.9023675, 35.503935], [-96.90259, 35.5039396], [-96.9025944, 35.5037977], [-96.9024469, 35.5037947], [-96.9024448, 35.5038623], [-96.9023698, 35.5038608], [-96.9023675, 35.503935]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004a5e9d63c03958c0a6272cf180c0414096ecd808c43958c06594c21781c0414060634d1bc43958c067a66a717cc041401a78a4b0c13958c0f63240587cc041407f9cd5a7c13958c0fb17528f7ec041407af9426dc03958c042debc827ec041404a5e9d63c03958c0a6272cf180c04140",-96.90246890,35.50386502)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=W,E,S,N
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.42)
    s.win(Lf,0.125,1.05,1.15,3.10)
    s.win(Lf,0.375,1.05,1.15,3.10)
    s.win(Lf,0.625,1.05,1.15,3.10)
    s.win(Lf,0.875,1.05,1.15,3.10)
    s.win(Rt,0.125,1.05,1.15,3.10)
    s.win(Rt,0.375,1.05,1.15,3.10)
    s.win(Rt,0.625,1.05,1.15,3.10)
    s.win(Rt,0.875,1.05,1.15,3.10)
    s.win(Bk,0.125,1.05,1.15,3.10)
    s.win(Bk,0.375,1.05,1.15,3.10)
    s.win(Bk,0.625,1.05,1.15,3.10)
    s.win(Bk,0.875,1.05,1.15,3.10)
    s.win(F,0.5,1.2,0.2,2.95,'door')
    for t in (0.2,0.8): s.win(F,t,1.7,1.15,3.05)
    s.win(E,0.5,0.7,4.35,5.1)
    s.brackets(N,3.75,n=10); s.brackets(S,3.75,n=10)
    # Stage 5 judge fix: entry transom light and continuous sill band; entry steps at central door
    import math as _math
    _F = W; _Bk = E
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.4m from nomination form, photo proportion and footprint height 3.105437755584717.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
