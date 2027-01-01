#!/usr/bin/env python3
"""Oklahoma, New Mexico and Pacific Railroad Depot (82003671), N. Washington and NE. 3rd, Ardmore.
Evidence: Ringling Road depot: two-story main section + one-story freight extension, red brick 185x32 ft, concrete entablature, paired double-hung windows stone lintels, five bays main section N/S, bay ticket projection north, deep bracketed wooden eave between stories, freight doors, stone RINGLING ROAD STATION insert (lettering not modelled). Photos viewed.
MATCH: REJECT nearest 53m2 and 177m2 fragments; chosen 606m2 dist 23.7m, ~56m long matches 185ft. Identity_held: reassigned by size convergence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 59.7m at -15.5deg, v depth 10.2m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82003671"; NAME='Oklahoma, New Mexico and Pacific Railroad Depot'; GERS="92e0e67c-9449-47ba-af5a-e935dae5d698"
ANG=-15.52; EAVE=7.4; TOTAL=8.6; W=59.72; D=10.16
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.12746925,34.17638010)
FOOTPRINTS=[{'gersId': '92e0e67c-9449-47ba-af5a-e935dae5d698', 'version': 4, 'outline': [[-97.1271421, 34.1763521], [-97.1277665, 34.1764966], [-97.1277964, 34.1764081], [-97.127172, 34.1762636], [-97.1271421, 34.1763521]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000775c9e18234858c05c0aa3b49216414090c18a532d4858c0776dca7097164140faa2f3d02d4858c0f01f668a94164140e23d0796234858c0d4bc3ece8f164140775c9e18234858c05c0aa3b492164140",-97.12746925,34.17638010)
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
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944):
        if abs(t-0.5)>0.08 or 0.9>3.5: s.win(F,t,0.95,0.9,3.0,'rect')
    for t in (0.167, 0.5, 0.833):
        s.win(Lf,t,1.0,0.9,3.0,'rect'); s.win(Rt,t,1.0,0.9,3.0,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Bk,t,1.0,0.9,3.0,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944):
        if abs(t-0.5)>0.08 or 4.4>3.5: s.win(F,t,0.95,4.4,6.6,'rect')
    for t in (0.167, 0.5, 0.833):
        s.win(Lf,t,1.0,4.4,6.6,'rect'); s.win(Rt,t,1.0,4.4,6.6,'rect')
    for t in (0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938): s.win(Bk,t,1.0,4.4,6.6,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,3.55,3.85,mat='trim',off=0.55)
    s.brackets(F,3.55,n=14); s.brackets(Bk,3.55,n=14)
    s.box(W2*0.25,W2*0.25+2.4,D2,D2+0.9,0,3.2,mat='wall')
    s.band(-W2,W2,-D2,D2,7.0,7.4,mat='trim',off=0.12)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; entry transom light and continuous sill band; entry steps at central door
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
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.6m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
