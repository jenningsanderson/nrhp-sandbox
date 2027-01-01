#!/usr/bin/env python3
"""Rock Island Depot (79003639), , Enid.
Evidence: 1926 depot, documented ~195x26ft, Spanish/Italian eclectic: stucco walls, red-tile hip roofs, central mission parapet gable with arched window, arched openings, long low wings. Photos viewed (SE, SW).
MATCH: nearest 7.3m score 32.7, 455m2; documented area converges but footprint shorter/wider than 59x8m plan, identity_held, footprint_problem too-small. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (39.5m at -103.2deg), v depth 11.8m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003639"; NAME='Rock Island Depot'; GERS="bbe2e2b1-629a-47a8-b21d-4b4934bccf8c"
ANG=-103.25; EAVE=4.8; TOTAL=7.4; W=39.5; D=11.8
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.55, 0.32, 0.24, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-97.87754486, 36.3904644)
FOOTPRINTS=[{'gersId': "bbe2e2b1-629a-47a8-b21d-4b4934bccf8c", 'version': 5, 'outline': [[-97.8775406, 36.3902917], [-97.877503, 36.3904212], [-97.877444, 36.3906371], [-97.8775674, 36.3906587], [-97.8776693, 36.3903133], [-97.8775406, 36.3902917]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000627a0ca0297858c03bb31314f531424015c95702297858c021d56652f93142409204e10a287858c0598d8065003242404ac274102a7858c0ee32b21a01324240010ddbbb2b7858c0d05845c9f5314240627a0ca0297858c03bb31314f5314240",-97.87754486,36.3904644)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_hip(u0,u1,v0,v1,EAVE,6.6,5.0)
    s.box(-4.5,4.5,v0,v1,0,6.4,mat='wall')  # central block
    s.roof_gable(-4.5,4.5,v0,v1,6.4,TOTAL,axis='v')
    # Stage 2: openings/features
    s.win(F,0.1,1.5,1.2,3.8,'arch')
    s.win(F,0.22,1.5,1.2,3.8,'arch')
    s.win(F,0.34,1.5,1.2,3.8,'arch')
    s.win(F,0.66,1.5,1.2,3.8,'arch')
    s.win(F,0.78,1.5,1.2,3.8,'arch')
    s.win(F,0.9,1.5,1.2,3.8,'arch')
    s.win(F,0.5,2.0,0.2,3.6,'door')
    s.win(F,0.5,1.6,4.6,6.4,'arch')
    s.win(Bk,0.15,1.5,1.2,3.8,'arch')
    s.win(Bk,0.35,1.5,1.2,3.8,'arch')
    s.win(Bk,0.65,1.5,1.2,3.8,'arch')
    s.win(Bk,0.85,1.5,1.2,3.8,'arch')
    # Stage 3: materials/refinement
    s.box(-4.8,4.8,D2-0.2,D2+0.35,6.2,7.0,mat='trim')  # mission parapet
    s.band(u0,u1,v0,v1,4.45,4.8,mat='trim',off=0.08)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; cornice/parapet cap band and raised front parapet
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
