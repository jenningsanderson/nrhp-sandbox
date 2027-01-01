#!/usr/bin/env python3
"""Black Theater of Ardmore (84002978), 536 E. Main St., Ardmore.
Evidence: Black Theater of Ardmore: 34x62 ft two-story red brick, flat roof stepped parapet with raised central north parapet ~5ft, toothing/dentil frieze, double door gothic-arch lights + transoms, row of twelve fixed lights above, 1/1 sash windows, some bricked openings. Photos viewed.
MATCH: REJECT nearest 37m2 fragment; chosen 177m2 dist 33.9m vs nomination 34x62ft=196m2, long edge 16.6m. Identity_held: reassigned by size convergence, point offset SW. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.7m at 75.2deg, v depth 16.6m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84002978"; NAME='Black Theater of Ardmore'; GERS="99a78845-906e-4b7b-aea3-33b747813f6a"
ANG=75.19; EAVE=7.2; TOTAL=8.4; W=10.68; D=16.59
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-97.12346570,34.17027842)
FOOTPRINTS=[{'gersId': '99a78845-906e-4b7b-aea3-33b747813f6a', 'version': 4, 'outline': [[-97.1233938, 34.1702127], [-97.1233638, 34.1703059], [-97.1235376, 34.1703442], [-97.1235676, 34.1702509], [-97.1233938, 34.1702127]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dee11bafe54758c093ee9d87c9154140a9a04731e54758c06e686f95cc154140e3f43f0ae84758c01a08b8d6cd15414018361488e84758c0aace0fc8ca154140dee11bafe54758c093ee9d87c9154140",-97.12346570,34.17027842)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.25,mat='wall',off=0.09)
    # Stage 2: openings/features
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 0.9>3.5: s.win(F,t,1.15,0.9,3.1,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,0.9,3.1,'rect'); s.win(Rt,t,1.0,0.9,3.1,'rect')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,0.9,3.1,'rect')
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 4.3>3.5: s.win(F,t,1.15,4.3,6.3,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,4.3,6.3,'rect'); s.win(Rt,t,1.0,4.3,6.3,'rect')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,4.3,6.3,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.box(-3.2,3.2,D2-0.25,D2+0.05,7.2,9.0,mat='wall')
    s.band(-W2,W2,-D2,D2,6.55,6.9,mat='trim',off=0.08)
    for i in range(6): s.win(F,0.2+i*0.12,0.75,3.35,3.95)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band with dentil/bracket course and raised front parapet; entry transom light and continuous sill band; entry steps at central door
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
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
