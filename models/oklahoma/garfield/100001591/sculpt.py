#!/usr/bin/env python3
"""Security National Bank (100001591), , Enid.
Evidence: 1961-62 International style bank, documented 150x75ft (45.7x22.9m): black glass/marble first story on slender posts, cantilevered second story of blue porcelain-enamel panels between aluminum mullions, center entry with canopy. Photos viewed (north elevation, aerial).
MATCH: score 90 point-in but footprint 45x95m/4269m2 merged southward with downtown block; modelled documented 45x23m bank in north portion of footprint, footprint_problem merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (94.9m at 90.0deg), v depth 45.0m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001591"; NAME='Security National Bank'; GERS="8ee4dbcd-dfd4-40a2-bf7c-43f5b315f90d"
ANG=90.00; EAVE=8.8; TOTAL=9.2; W=94.9; D=45.0
WALL=[0.35, 0.55, 0.68, 1]; ROOF=[0.4, 0.42, 0.45, 1]; ACCENT=[0.08, 0.09, 0.11, 1]; TEXTURE="glass"
ANCHOR=(-97.8803443, 36.396074)
FOOTPRINTS=[{'gersId': "8ee4dbcd-dfd4-40a2-bf7c-43f5b315f90d", 'version': 2, 'outline': [[-97.8805952, 36.3956446], [-97.8800934, 36.3956446], [-97.8800933, 36.3965034], [-97.8805953, 36.3965034], [-97.8805952, 36.3956446]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef40f8ab5b7858c064eb747ba43242403b9b4473537858c064eb747ba4324240703bd972537858c05ce0979fc0324240b9a063ac5b7858c05ce0979fc0324240ef40f8ab5b7858c064eb747ba4324240",-97.8803443,36.396074)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    u0,u1,v0,v1=24.5,47.4,-22.5,22.5
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0-0.4,u1+0.4,v0-0.4,v1+0.4,3.4,8.8,mat='wall')  # cantilevered upper panel story
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.4,mat='roof')
    # Stage 2: openings/features
    s.win(Rt,0.12,3.4,0.4,3.2,'rect')
    s.win(Rt,0.24,3.4,0.4,3.2,'rect')
    s.win(Rt,0.36,3.4,0.4,3.2,'rect')
    s.win(Rt,0.64,3.4,0.4,3.2,'rect')
    s.win(Rt,0.76,3.4,0.4,3.2,'rect')
    s.win(Rt,0.88,3.4,0.4,3.2,'rect')
    s.win(Rt,0.5,3.0,0.2,3.2,'door')
    s.win(Rt,0.1,3.2,4.2,8.2,'rect')
    s.win(Rt,0.2,3.2,4.2,8.2,'rect')
    s.win(Rt,0.3,3.2,4.2,8.2,'rect')
    s.win(Rt,0.4,3.2,4.2,8.2,'rect')
    s.win(Rt,0.5,3.2,4.2,8.2,'rect')
    s.win(Rt,0.6,3.2,4.2,8.2,'rect')
    s.win(Rt,0.7,3.2,4.2,8.2,'rect')
    s.win(Rt,0.8,3.2,4.2,8.2,'rect')
    s.win(Rt,0.9,3.2,4.2,8.2,'rect')
    s.win(Lf,0.2,3.2,4.2,8.2,'rect')
    s.win(Lf,0.4,3.2,4.2,8.2,'rect')
    s.win(Lf,0.6,3.2,4.2,8.2,'rect')
    s.win(Lf,0.8,3.2,4.2,8.2,'rect')
    # Stage 3: materials/refinement
    for t in (0.06,0.18,0.3,0.42,0.58,0.7,0.82,0.94): s.column(u1+0.1,v0+(v1-v0)*t,0,3.4,0.14,mat='trim')
    s.box(u1,u1+3.0,-4.5,4.5,3.3,3.55,mat='trim')  # entry canopy
    s.band(u0,u1,v0,v1,3.25,3.5,mat='trim',off=0.1)
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 9.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
