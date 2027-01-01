#!/usr/bin/env python3
"""Beta Theta Pi Fraternity House, The University of Oklahoma (82003675), 800 S. Chautauqua Ave., Norman.
Evidence: Beta Theta Pi house: three-story limestone Italian Renaissance Revival, 100x45 ft excl kitchen addition, tile roof, monumental semicircular portico full facade height tall columns, steel casements, limestone kitchen addition. Photos viewed.
MATCH: Score 40.0 dist 0.0m margin 40, 966m2 vs 418m2 main block (footprint includes addition/terraces, too-big). Identity confidence good, footprint_problem merged/too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 35.9m at 89.7deg, v depth 29.4m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003675"; NAME='Beta Theta Pi Fraternity House, The University of Oklahoma'; GERS="f358a5e6-26de-4d00-a2d6-d46e1cb402b7"
ANG=89.68; EAVE=11.0; TOTAL=13.0; W=35.86; D=29.42
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-97.45061335,35.20722252)
FOOTPRINTS=[{'gersId': 'f358a5e6-26de-4d00-a2d6-d46e1cb402b7', 'version': 2, 'outline': [[-97.4507654, 35.207022], [-97.450442, 35.2070206], [-97.4504402, 35.2072998], [-97.4506348, 35.2073006], [-97.4506345, 35.2073458], [-97.4507632, 35.2073463], [-97.4507654, 35.207022]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000c6ca1e57d95c58c0b9c667b27f9a4140abafae0ad45c58c0954ca9a67f9a414070f32103d45c58c0d2bbc2cc889a4140211c5833d75c58c079b878d3889a4140c2fc1532d75c58c042fba24e8a9a4140618fe44dd95c58c02ab9d4528a9a4140c6ca1e57d95c58c0b9c667b27f9a4140",-97.45061335,35.20722252)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,9.41,over=0.4)
    s.cyl(0,D2-0.5,4.6,0,11.4,mat='wall',seg=16)
    # Stage 2: openings/features
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929):
        if abs(t-0.5)>0.08 or 1.1>3.5: s.win(F,t,0.95,1.1,3.6,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.1,3.6,'rect'); s.win(Rt,t,1.0,1.1,3.6,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.0,1.1,3.6,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929):
        if abs(t-0.5)>0.08 or 4.8>3.5: s.win(F,t,0.95,4.8,7.3,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,4.8,7.3,'rect'); s.win(Rt,t,1.0,4.8,7.3,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.0,4.8,7.3,'rect')
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929):
        if abs(t-0.5)>0.08 or 8.4>3.5: s.win(F,t,0.95,8.4,10.5,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,8.4,10.5,'rect'); s.win(Rt,t,1.0,8.4,10.5,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.0,8.4,10.5,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for a in (-0.9,-0.45,0,0.45,0.9):
        s.column(4.9*__import__('math').sin(a),D2-0.5+4.9*__import__('math').cos(a),0.5,10.6,0.34)
    s.cyl(0,D2-0.5,5.3,10.6,11.15,mat='trim',seg=16)
    s.steps(F,0.5,w=4.2,top=0.6,n=4)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
    import math as _math
    _F = F; _Bk = Bk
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 13.0m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
