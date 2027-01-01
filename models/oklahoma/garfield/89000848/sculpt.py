#!/usr/bin/env python3
"""Jackson School (89000848), , Enid.
Evidence: Mission Revival one-story buff-brick school: central curvilinear mission parapet with cast-stone coping/quatrefoil, six-window 9/9 group, round-arch entries with red-tile shed roofs, vertical parapet elements with crosses, simulated tile roofs. Photos viewed (north facade, NW).
MATCH: chose south candidate (208m2, score 34.2, dist 5.8m) over north neighbour: north facade fronts Illinois St so building sits south of street; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (16.3m at 61.1deg), v depth 15.8m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000848"; NAME='Jackson School'; GERS="972ed5ce-4e3e-4619-a095-c01c8657dea1"
ANG=61.15; EAVE=5.6; TOTAL=7.8; W=16.3; D=15.8
WALL=[0.78, 0.64, 0.44, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.84, 0.79, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-97.828738425, 36.3851627125)
FOOTPRINTS=[{'gersId': "972ed5ce-4e3e-4619-a095-c01c8657dea1", 'version': 4, 'outline': [[-97.8286499, 36.3852085], [-97.8287483, 36.3852524], [-97.8287916, 36.3851897], [-97.828808, 36.385197], [-97.8288535, 36.385131], [-97.8286997, 36.3850623], [-97.8286587, 36.3851217], [-97.8286977, 36.3851391], [-97.8286499, 36.3852085]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005b159799087558c013d21a834e31424066474f360a7558c04e5a5df34f314240c54ceceb0a7558c0c62066e54d31424071aab5300b7558c037c2a2224e31424035eb8cef0b7558c080d6fcf84b3142401f6d776a097558c016b6b0b849314240f00280be087558c06e3df9aa4b3142404ff11362097558c09874ef3c4c3142405b159799087558c013d21a834e314240",-97.828738425,36.3851627125)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.4,mat='roof')
    s.box(-4.5,4.5,D2-0.6,D2+0.4,0,7.4,mat='wall')  # mission parapet block
    # Stage 2: openings/features
    s.win(F,0.38,1.5,1.4,4.6,'rect')
    s.win(F,0.46,1.5,1.4,4.6,'rect')
    s.win(F,0.54,1.5,1.4,4.6,'rect')
    s.win(F,0.62,1.5,1.4,4.6,'rect')
    s.win(F,0.14,1.4,1.4,4.2,'rect')
    s.win(F,0.86,1.4,1.4,4.2,'rect')
    s.win(F,0.26,1.9,0.3,3.6,'arch')
    s.win(F,0.74,1.9,0.3,3.6,'arch')
    s.win(Bk,0.25,2.2,1.4,4.4,'rect')
    s.win(Bk,0.5,2.2,1.4,4.4,'rect')
    s.win(Bk,0.75,2.2,1.4,4.4,'rect')
    s.win(Lf,0.5,2.0,1.4,4.4,'rect')
    s.win(Rt,0.5,2.0,1.4,4.4,'rect')
    # Stage 3: materials/refinement
    s.box(-4.8,4.8,D2+0.1,D2+0.65,7.0,7.8,mat='trim')
    for u in (-7.5,7.5):
     s.box(u-0.7,u+0.7,D2-0.3,D2+0.4,0,7.2,mat='wall')
     s.box(u-1.9,u+1.9,D2,D2+1.7,3.8,4.05,mat='roof')  # entry tile shed
    s.win(F,0.5,0.8,5.9,6.7,'disc')  # quatrefoil approx
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 7.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
