#!/usr/bin/env python3
"""Selph Building (83002119), 119 W. 7th Ave., Stillwater.
Evidence: Selph Building 18ft storefront, 85ft deep first floor, second floor 30ft deep, aluminum storefront/entresol windows being restored to original, two-story brick commercial. Text read, photo viewed in Hoke group (left lower block).
MATCH: named 'Selph Building' 139.0m2 5x31m = 18ft storefront x 85ft+ depth; point-in footprint is Hoke lot - identity_held reassignment by name+size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 30.7m at 269.6deg, v depth 4.7m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002119"; NAME='Selph Building'; GERS="b1477feb-0c71-4997-a55e-c76a6b651b6b"
ANG=269.64; EAVE=7.6; TOTAL=8.4; W=30.69; D=4.75
WALL=[0.56, 0.34, 0.27, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.05963080,36.11428792)
FOOTPRINTS=[{'gersId': 'b1477feb-0c71-4997-a55e-c76a6b651b6b', 'version': 1, 'outline': [[-97.0596077, 36.11415], [-97.0596034, 36.1144263], [-97.0596562, 36.1144265], [-97.0596559, 36.1141489], [-97.0596077, 36.11415]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bf85d09cd04358c0516b9a779c0e4240bf6ec78ad04358c0b1266085a50e42403c003d68d14358c0dba50d87a50e4240dce0fa66d14358c0ec2f606e9c0e4240bf85d09cd04358c0516b9a779c0e4240",-97.05963080,36.11428792)
T,_th=uv_transform(ANG)
U0=-15.31; U1=15.38; V0=-2.38; V1=2.37; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,4.3)
    s.walls(U0,U1,V1-D*.34,V1,4.3,EAVE)
    s.box(U0-.2,U1+.2,V0-.2,V1+.2,4.3,4.6,mat='roof')
    s.box(U0-.2,U1+.2,V1-D*.34,V1+.2,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,.5,3.4,.2,3.8,'door')
    for t in (.25,.5,.75): s.win(F,t,1.05,5.2,7.1)
    s.win(Bk,.5,1.2,.15,2.8,'door')
    # Stage 3: materials/refinement
    s.band(U0,U1,V1-D*.34,V1,7.15,7.6,mat='trim',off=.1)
    s.band(U0,U1,V0,V1,3.95,4.3,mat='trim',off=.08)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
