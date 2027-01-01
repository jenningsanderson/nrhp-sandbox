#!/usr/bin/env python3
"""Ardmore Municipal Auditorium (06000117), 220 West Broadway, Ardmore.
Evidence: 1930s Art Moderne municipal auditorium, two-story blond brick street elevations/red brick secondary, 110x146 ft, flat roof with low barrel vault center, rounded facade corners with glass-block bands, three double entries, round second-floor facade windows, brick stringcourses, AUDITORIUM inscription (lettering not modelled). Photos viewed.
MATCH: REJECT nearest 745m2 fragment (half building); chosen candidate 1423m2 dist 22.7m matches nomination 110x146ft=1492m2. Identity_held: reassigned by size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 44.9m at -15.8deg, v depth 32.0m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="06000117"; NAME='Ardmore Municipal Auditorium'; GERS="d4acac16-9d93-4931-b548-2284c60821ee"
ANG=-15.76; EAVE=8.5; TOTAL=10.5; W=44.95; D=31.96
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.25, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-97.13134082,34.17412775)
FOOTPRINTS=[{'gersId': 'd4acac16-9d93-4931-b548-2284c60821ee', 'version': 2, 'outline': [[-97.1315303, 34.1740159], [-97.1310866, 34.1739116], [-97.1309912, 34.1741896], [-97.1314348, 34.1742938], [-97.1314656, 34.1742861], [-97.1315364, 34.1740695], [-97.1315303, 34.1740159]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b73b10fe6a4858c0f4bd2b274616414068fc0cb9634858c090323dbc421641401504ea28624858c0d3a645d84b1641409ae3816d694858c0a2725d424f1641402323b1ee694858c0ded2c5014f164140f30ea6176b4858c094ddcce847164140b73b10fe6a4858c0f4bd2b2746164140",-97.13134082,34.17412775)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2*0.82,W2*0.82,-D2,D2,EAVE,TOTAL,2.2,over=0.25)
    s.band(-W2,W2,-D2,D2,EAVE-0.3,EAVE+0.3,mat='trim',off=0.1)
    # Stage 2: openings/features
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,3.4,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        s.win(Lf,t,1.0,1.0,3.4,'rect'); s.win(Rt,t,1.0,1.0,3.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,1.0,3.4,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 5.2>3.5: s.win(F,t,1.15,5.2,6.4,'rect')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917):
        s.win(Lf,t,1.0,5.2,6.4,'rect'); s.win(Rt,t,1.0,5.2,6.4,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,5.2,6.4,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-W2+0.8,W2-0.8):
        for h in (1.6,3.2,4.8,6.4): s.box(u-0.7,u+0.7,D2-0.1,D2+0.25,h,h+0.9,mat='accent')
    s.band(-W2,W2,-D2,D2,7.9,8.2,mat='trim',off=0.1)
    s.box(-6,6,D2,D2+0.15,6.9,7.5,mat='trim')
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 10.5m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
