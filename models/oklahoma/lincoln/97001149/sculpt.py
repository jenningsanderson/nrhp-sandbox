#!/usr/bin/env python3
"""Fairview School (97001149), 2.25 NNW of jct. of US 62 and OK 18, Meeker.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). WPA Fairview School rectangular one-story side-gable polychromatic sandstone, south ribbon windows modernized, round-arch front entry gable hood brackets, brick chimney, double windows (photo).
MATCH: assumptive nearest 11.2m score28.8, identity_held; GERS 3b58c79c-a048-4181-9a6f-75245795dc78 v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -5.65..7.87 v -4.89..6.79, front S.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97001149"; NAME="Fairview School"; GERS="3b58c79c-a048-4181-9a6f-75245795dc78"
ANG=0.00; EAVE=3.8; TOTAL=6.4
U0=-5.65; U1=7.87; V0=-4.89; V1=6.79
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-96.90268273,35.53650100)
FOOTPRINTS=[{'gersId': '3b58c79c-a048-4181-9a6f-75245795dc78', 'version': 4, 'outline': [[-96.9025958, 35.5365583], [-96.9027418, 35.5365624], [-96.9027451, 35.5364849], [-96.9027063, 35.5364838], [-96.9027073, 35.5364598], [-96.9026001, 35.5364568], [-96.9025958, 35.5365583]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000072a02c21c43958c0dd723ff1adc44140dcee8a85c63958c0b321a413aec44140f4476293c63958c01f268689abc441402a19a5f0c53958c0baea4b80abc4414012d7d6f4c53958c0324ff8b6aac4414072b73533c43958c0c1dbcd9daac4414072a02c21c43958c0dd723ff1adc44140",-96.90268273,35.53650100)
T,_th=uv_transform(ANG)
N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0)); W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1))
F,Bk,Lf,Rt=S,N,E,W
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.42)
    s.win(Lf,0.250,1.05,1.15,3.10)
    s.win(Lf,0.750,1.05,1.15,3.10)
    s.win(Rt,0.250,1.05,1.15,3.10)
    s.win(Rt,0.750,1.05,1.15,3.10)
    s.win(Bk,0.250,1.05,1.15,3.10)
    s.win(Bk,0.750,1.05,1.15,3.10)
    for i in range(6):
     t=0.18+i*0.13; s.win(F,t,1.25,1.25,3.25)
    s.win(F,0.08,1.15,0.2,2.9,'arch')
    s.box(U0+0.2,U0+2.4,V0-1.6,V0+0.2,3.0,3.22,mat='roof')
    s.chimney(-3.8,1.5,4.8,7.2,0.8,mat='accent')
    # Stage 5 judge fix: ribbon/clerestory glazing band across front; entry steps at central door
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.4m from nomination form, photo proportion and footprint height 3.8969287872314453.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
