#!/usr/bin/env python3
"""Sooner Theater Building (78002227), 101 E. Main St., Norman.
Evidence: Sooner Theater: three-story brick/tile, 50 ft Main St front stretching 140 ft north, stage house loft ~47 ft, Spanish tile/stone facade, marquee, stained-glass second-floor windows, tile false-front first floor. Photos viewed.
MATCH: REJECT point-in 281m2 fragment; chosen named 'Sooner Theatre' 712m2 dist 5.5m vs 50x140ft=650m2. Identity_held reassigned by name/size. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.1m at 27.9deg, v depth 45.9m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78002227"; NAME='Sooner Theater Building'; GERS="c71c1252-ec84-4ed1-9641-19be90cfc1e6"
ANG=27.90; EAVE=11.0; TOTAL=14.5; W=16.10; D=45.92
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.3, 0.28, 0.3, 1]; TEXTURE="stone"
ANCHOR=(-97.44324711,35.22124659)
FOOTPRINTS=[{'gersId': 'c71c1252-ec84-4ed1-9641-19be90cfc1e6', 'version': 2, 'outline': [[-97.4433265, 35.2215265], [-97.4434834, 35.2214592], [-97.4432702, 35.2211278], [-97.443259, 35.2211214], [-97.4431688, 35.2211262], [-97.4431121, 35.2211752], [-97.4431098, 35.2211898], [-97.4433265, 35.2215265]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000008000000cfbc1c765f5c58c04359f8fa5a9c414069d43208625c58c0fcb26ac6589c4140a612f9895e5c58c0439e6eea4d9c4140172aff5a5e5c58c00eb9beb44d9c4140e2a6abe05c5c58c0f6a402dd4d9c41408f7ddaf25b5c58c0d7570d784f9c414060e234e95b5c58c0b99a86f24f9c4140cfbc1c765f5c58c04359f8fa5a9c4140",-97.44324711,35.22124659)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.25,mat='wall',off=0.09)
    s.box(-W2,W2,-D2,-D2*0.35,EAVE,14.5,mat='wall')
    # Stage 2: openings/features
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 0.8>3.5: s.win(F,t,1.15,0.8,3.4,'arch')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938):
        s.win(Lf,t,1.0,0.8,3.4,'arch'); s.win(Rt,t,1.0,0.8,3.4,'arch')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,0.8,3.4,'arch')
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 5.0>3.5: s.win(F,t,1.15,5.0,8.2,'arch')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938):
        s.win(Lf,t,1.0,5.0,8.2,'arch'); s.win(Rt,t,1.0,5.0,8.2,'arch')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,5.0,8.2,'arch')
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 9.2>3.5: s.win(F,t,1.15,9.2,10.6,'arch')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938):
        s.win(Lf,t,1.0,9.2,10.6,'arch'); s.win(Rt,t,1.0,9.2,10.6,'arch')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,9.2,10.6,'arch')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.box(-W2*0.85,W2*0.85,D2,D2+2.2,3.7,4.15,mat='accent')
    s.box(-W2*0.6,W2*0.6,D2+1.9,D2+2.25,4.15,5.6,mat='trim')
    s.band(-W2,W2,D2-0.05,D2+0.2,10.5,11.0,mat='roof',off=0.05)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.5m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
