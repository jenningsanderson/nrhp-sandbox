#!/usr/bin/env python3
"""Hoke Building (83002118), 121 W. 7th Ave., Stillwater.
Evidence: Hoke Building three-story red paver brick, originally two stories 40x90ft with 1922 addition/third floor, only multi-story office structure in Stillwater, glazed storefront ground floor, paired/triple sash windows upper floors, stone bands. Text read, photo viewed (right, taller block).
MATCH: point-in footprint is 5m-wide Selph lot; reassigned 317.0m2 11x31m = 40x90ft Hoke dimensions, adjacent-lot shift - identity_held reassignment. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 31.2m at 92.0deg, v depth 11.9m, front facade at +v (bearing 180).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002118"; NAME='Hoke Building'; GERS="f5f81ad8-d430-4ab6-beef-3f22342cdb03"
ANG=92.03; EAVE=11.4; TOTAL=12.3; W=31.17; D=11.94
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-97.05953686,36.11426652)
FOOTPRINTS=[{'gersId': 'f5f81ad8-d430-4ab6-beef-3f22342cdb03', 'version': 1, 'outline': [[-97.0594927, 36.1141853], [-97.0594868, 36.1144237], [-97.0596034, 36.1144263], [-97.0596077, 36.11415], [-97.0594937, 36.1141473], [-97.0594927, 36.1141853]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000733678bace4358c08c97b89f9d0e4240cc22b9a1ce4358c094b1906fa50e4240bf6ec78ad04358c0b1266085a50e4240bf85d09cd04358c0516b9a779c0e42405bf4a9bece4358c09e36f4609c0e4240733678bace4358c08c97b89f9d0e4240",-97.05953686,36.11426652)
T,_th=uv_transform(ANG)
U0=-13.31; U1=17.86; V0=-5.12; V1=6.82; CU=(U0+U1)/2; CV=(V0+V1)/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-.25,U1+.25,V0-.25,V1+.25,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    for t in (.14,.32,.5,.68,.86): s.win(F,t,1.9,.25,3.7,'door')
    for h in (4.7,8.3):
        for t in (.18,.5,.82): s.win(F,t,2.1,h,h+2.1)
    for seg in (Lf,Rt):
        for h in (4.7,8.3):
            for t in (.25,.5,.75): s.win(seg,t,1.0,h,h+2.0)
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,3.95,4.35,mat='trim',off=.1)
    s.band(U0,U1,V0,V1,7.7,8.05,mat='trim',off=.08)
    s.band(U0,U1,V0,V1,10.9,11.4,mat='trim',off=.12)
    s.box(CU-1.1,CU+1.1,V1-.05,V1+.2,6.9,7.7,mat='trim')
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4m/total 12.3m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
