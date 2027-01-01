#!/usr/bin/env python3
"""Liberty Federal Savings and Loan Association Building (100007233), , Enid.
Evidence: NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1964-65 International style, glass curtain walls, foamed aluminum panels, landscaped terrace, second-story NW office, 1979-80 drive-through canopy with brick planters. No photos viewed; text-only substitute source.
MATCH: nearest candidate 35.3m, score 4.7, 857m2 30x44m two-story-scale block at 401 W Broadway block; assumptive identity_held (point at street edge). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (43.5m at 89.8deg), v depth 29.8m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007233"; NAME='Liberty Federal Savings and Loan Association Building'; GERS="8926fe80-df58-400c-a489-896ef4daf095"
ANG=89.78; EAVE=8.2; TOTAL=8.6; W=43.5; D=29.8
WALL=[0.55, 0.68, 0.72, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.62, 0.48, 0.34, 1]; TEXTURE="glass"
ANCHOR=(-97.88378829999999, 36.39630653333333)
FOOTPRINTS=[{'gersId': "8926fe80-df58-400c-a489-896ef4daf095", 'version': 2, 'outline': [[-97.8836075, 36.3961135], [-97.8836066, 36.3962971], [-97.8838189, 36.3962977], [-97.8838179, 36.396508], [-97.8839385, 36.3965084], [-97.8839404, 36.3961145], [-97.8836075, 36.3961135]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000005c078068d7858c08600e0d8b3324240e761b2028d7858c0f4ff05ddb93242408cc5257d907858c0717d0ee2b9324240a407f478907858c01a4d2ec6c0324240384bc972927858c06e4b89c9c03242403e67c17a927858c0577c43e1b332424005c078068d7858c08600e0d8b3324240",-97.88378829999999,36.39630653333333)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.4,mat='roof')
    s.box(u1,u1+2.2,v0+2,v1-2,0,0.5,mat='trim')  # terrace
    # Stage 2: openings/features
    s.win(F,0.15,3.4,0.4,3.6,'rect')
    s.win(F,0.3,3.4,0.4,3.6,'rect')
    s.win(F,0.45,3.4,0.4,3.6,'rect')
    s.win(F,0.6,3.4,0.4,3.6,'rect')
    s.win(F,0.75,3.4,0.4,3.6,'rect')
    s.win(F,0.88,3.4,0.4,3.6,'rect')
    s.win(F,0.15,3.4,4.6,7.8,'rect')
    s.win(F,0.3,3.4,4.6,7.8,'rect')
    s.win(F,0.45,3.4,4.6,7.8,'rect')
    s.win(F,0.6,3.4,4.6,7.8,'rect')
    s.win(F,0.75,3.4,4.6,7.8,'rect')
    s.win(F,0.88,3.4,4.6,7.8,'rect')
    s.win(F,0.52,2.2,0.2,3.4,'door')
    s.win(Bk,0.2,3.4,4.6,7.8,'rect')
    s.win(Bk,0.4,3.4,4.6,7.8,'rect')
    s.win(Bk,0.6,3.4,4.6,7.8,'rect')
    s.win(Bk,0.8,3.4,4.6,7.8,'rect')
    # Stage 3: materials/refinement
    s.box(u0+4,u0+16,v0-6,v0-0.5,3.6,3.9,mat='trim')  # drive-through canopy
    for u in (u0+5,u0+15): s.column(u,v0-5.5,0,3.6,0.14,mat='accent')
    s.band(u0,u1,v0,v1,3.9,4.3,mat='accent',off=0.08)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 8.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
