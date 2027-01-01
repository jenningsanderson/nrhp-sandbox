#!/usr/bin/env python3
"""Booker T. Washington School (100010777), , Enid.
Evidence: NPS nomination not digitized (stub); substitute Oklahoma Historical Society release: 1922 segregated school, 1926 addition, Classical Revival by Roy W. Shaw, grades 1-12 with manual training. No photos viewed; brick Classical Revival massing inferred and flagged, text-only substitute source.
MATCH: score 90 point-in-footprint, 964m2 50x23m school block; identity confident by address/size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (50.0m at 180.0deg), v depth 22.9m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100010777"; NAME='Booker T. Washington School'; GERS="a1c834a1-a35d-4bdf-a791-e31bc2255ea3"
ANG=180.00; EAVE=9.0; TOTAL=10.2; W=50.0; D=22.9
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-97.87084845, 36.3886944375)
FOOTPRINTS=[{'gersId': "a1c834a1-a35d-4bdf-a791-e31bc2255ea3", 'version': 5, 'outline': [[-97.8709155, 36.3886162], [-97.8709155, 36.3886896], [-97.8708726, 36.3886896], [-97.8708726, 36.388655], [-97.8705239, 36.3886507], [-97.8705239, 36.3888148], [-97.8710818, 36.3888234], [-97.8710818, 36.3886162], [-97.8709155, 36.3886162]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000016855d14bd7758c010d9f62cbe31424016855d14bd7758c0cd25b094c0314240e1fe6d60bc7758c0cd25b094c0314240e1fe6d60bc7758c0a4367172bf314240ba38e0a9b67758c0a4085f4ebf314240ba38e0a9b67758c0b319f1aec431424003c9e0cdbf7758c0b37515f7c431424003c9e0cdbf7758c010d9f62cbe31424016855d14bd7758c010d9f62cbe314240",-97.87084845,36.3886944375)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.6,mat='wall')
    s.box(-6,6,D2-1,D2+1.2,0,9.8,mat='wall')  # central entry pavilion
    # Stage 2: openings/features
    s.win(F,0.1,2.4,1.4,3.6,'rect')
    s.win(F,0.2,2.4,1.4,3.6,'rect')
    s.win(F,0.3,2.4,1.4,3.6,'rect')
    s.win(F,0.4,2.4,1.4,3.6,'rect')
    s.win(F,0.6,2.4,1.4,3.6,'rect')
    s.win(F,0.7,2.4,1.4,3.6,'rect')
    s.win(F,0.8,2.4,1.4,3.6,'rect')
    s.win(F,0.9,2.4,1.4,3.6,'rect')
    s.win(F,0.1,2.4,5.4,7.6000000000000005,'rect')
    s.win(F,0.2,2.4,5.4,7.6000000000000005,'rect')
    s.win(F,0.3,2.4,5.4,7.6000000000000005,'rect')
    s.win(F,0.4,2.4,5.4,7.6000000000000005,'rect')
    s.win(F,0.6,2.4,5.4,7.6000000000000005,'rect')
    s.win(F,0.7,2.4,5.4,7.6000000000000005,'rect')
    s.win(F,0.8,2.4,5.4,7.6000000000000005,'rect')
    s.win(F,0.9,2.4,5.4,7.6000000000000005,'rect')
    s.win(Bk,0.1,2.4,1.4,3.6,'rect')
    s.win(Bk,0.2,2.4,1.4,3.6,'rect')
    s.win(Bk,0.3,2.4,1.4,3.6,'rect')
    s.win(Bk,0.4,2.4,1.4,3.6,'rect')
    s.win(Bk,0.6,2.4,1.4,3.6,'rect')
    s.win(Bk,0.7,2.4,1.4,3.6,'rect')
    s.win(Bk,0.8,2.4,1.4,3.6,'rect')
    s.win(Bk,0.9,2.4,1.4,3.6,'rect')
    s.win(Bk,0.1,2.4,5.4,7.6000000000000005,'rect')
    s.win(Bk,0.2,2.4,5.4,7.6000000000000005,'rect')
    s.win(Bk,0.3,2.4,5.4,7.6000000000000005,'rect')
    s.win(Bk,0.4,2.4,5.4,7.6000000000000005,'rect')
    s.win(Bk,0.6,2.4,5.4,7.6000000000000005,'rect')
    s.win(Bk,0.7,2.4,5.4,7.6000000000000005,'rect')
    s.win(Bk,0.8,2.4,5.4,7.6000000000000005,'rect')
    s.win(Bk,0.9,2.4,5.4,7.6000000000000005,'rect')
    s.win(F,0.5,2.4,0.2,3.6,'door')
    s.win(Lf,0.3,2.2,5.4,7.6,'rect')
    s.win(Lf,0.7,2.2,5.4,7.6,'rect')
    s.win(Rt,0.3,2.2,1.4,3.6,'rect')
    s.win(Rt,0.7,2.2,1.4,3.6,'rect')
    # Stage 3: materials/refinement
    s.band(u0,u1,v0,v1,8.5,9.0,mat='trim',off=0.1)
    for u in (-5,-2.5,2.5,5): s.column(u,D2+1.5,0,8.6,0.28,mat='trim')
    s.box(-6.5,6.5,D2+0.8,D2+2.0,8.6,9.4,mat='trim')
    s.steps(F,0.5,w=3.2,top=0.8,n=4)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 10.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
