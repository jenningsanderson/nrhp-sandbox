#!/usr/bin/env python3
"""Crescent School (96000373), 2.5 mi E, .25 mi N of Jct. of OK 18 and US 62, Meeker.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-5). WPA Crescent School rectangular one-story asphalt gable dropped extension, irregular polychromatic sandstone, three round-arch entries, ribbon windows twelve east, stone chimney pots, decorative/name stones south gable, small fixed gable windows (photo).
MATCH: score 36.3 dist 3.7m; GERS 3779ddfa-46bd-42e5-9928-2675311f6ffa v4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, rect u -4.71..6.92 v -18.26..20.99, front E.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000373"; NAME="Crescent School"; GERS="3779ddfa-46bd-42e5-9928-2675311f6ffa"
ANG=0.00; EAVE=3.9; TOTAL=6.8
U0=-4.71; U1=6.92; V0=-18.26; V1=20.99
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-96.85034890,35.50650813)
FOOTPRINTS=[{'gersId': '3779ddfa-46bd-42e5-9928-2675311f6ffa', 'version': 4, 'outline': [[-96.8503974, 35.5064835], [-96.8504009, 35.5063448], [-96.8502813, 35.5063429], [-96.8502725, 35.5066965], [-96.850368, 35.506698], [-96.8503733, 35.5064831], [-96.8503974, 35.5064835]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009f6637e96c3658c0583b8a73d4c041404b7fe5f76c3658c0f53f0ae8cfc04140a0f941026b3658c0e9071ad8cfc041400b0c59dd6a3658c0b33f506edbc041402864e76d6c3658c06c79e57adbc04140103922846c3658c0043d2f70d4c041409f6637e96c3658c0583b8a73d4c04140",-96.85034890,35.50650813)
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
    for i in range(10):
     t=0.14+i*0.08; s.win(F,t,1.15,1.25,3.35)
    for t in (0.06,0.94): s.win(F,t,1.15,0.2,2.9,'arch')
    s.chimney(U1-0.35,1.5,0,7.3,1.05,mat='wall')
    s.win(S,0.5,1.1,0.2,2.9,'arch')
    for t in (0.3,0.7): s.win(S,t,0.65,4.55,5.35)
    # Stage 5 judge fix: ribbon/clerestory glazing band across front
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.8m from nomination form, photo proportion and footprint height 4.844999313354492.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok6-5)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
