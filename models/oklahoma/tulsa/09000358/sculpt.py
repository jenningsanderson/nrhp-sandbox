#!/usr/bin/env python3
"""Atlas Life Building (09000358), 415 S. Boston Ave., Tulsa.
Evidence: 1922 twelve-story Classical Revival Atlas Life Building, seven bays at two-story limestone base narrowing to three-bay red/brown tapestry-brick tower floors 3-12 (50x140ft), terra-cotta cap, seven ground bays 2-1-1-1-2 shopfronts/center entry, dark granite foundation, utility penthouse. Text read.
MATCH: REJECTED point-in-footprint Tulsa Performing Arts Center; chose exact-name Atlas Life Building 742m2 186m S (100x140ft base). identity_held point-displaced. Score 25.0, dist 185.5m, area 742m2, candidate name 'Atlas Life Building'. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 113.4deg, u -8.6..8.6m, v -26.0..17.4m, front facade at +v. Fill ratio 1.00.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="09000358"; NAME='Atlas Life Building'; GERS="26be3035-093d-471d-bf5a-3f24a9ab878f"
ANG=113.39; EAVE=38.0; TOTAL=40.5
U0=-8.57; U1=8.57; V0=-26.02; V1=17.36
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.4, 0.36, 0.3, 1]; ACCENT=[0.82, 0.76, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-95.98883996,36.15247612)
FOOTPRINTS=[{'gersId': '26be3035-093d-471d-bf5a-3f24a9ab878f', 'version': 3, 'outline': [[-95.988613, 36.1526404], [-95.9890551, 36.1524849], [-95.9890168, 36.1524139], [-95.9889785, 36.152343], [-95.9885364, 36.1524984], [-95.988613, 36.1526404]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000a1d9756f45ff57c031067bb8891342404a1cc3ad4cff57c021510da08413424074cc1e0d4cff57c058fa754c821342409e7c7a6c4bff57c02463b5f97f134240f5392d2e44ff57c09e584c1185134240a1d9756f45ff57c031067bb889134240",-95.98883996,36.15247612)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,6.8)
    s.walls(U0+(U1-U0)*0.31,U1-(U1-U0)*0.31,V0,V1,6.8,EAVE)
    s.box(U0,U1,V0,V1,6.8,7.15,mat='roof')
    s.band(U0,U1,V0,V1,6.45,6.8,mat='trim',off=0.1)
    # Stage 2: openings/bay rhythm
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.4,7.2,10.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.4,7.2,10.0,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,7.2,10.0,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,7.2,10.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.4,10.8,13.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.4,10.8,13.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,10.8,13.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,10.8,13.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.4,14.4,17.2,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.4,14.4,17.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,14.4,17.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,14.4,17.2,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.4,18.0,20.8,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.4,18.0,20.8,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,18.0,20.8,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,18.0,20.8,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.4,21.6,24.4,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.4,21.6,24.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,21.6,24.4,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,21.6,24.4,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.4,25.2,28.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.4,25.2,28.0,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,25.2,28.0,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,25.2,28.0,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.4,28.8,31.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.4,28.8,31.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,28.8,31.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,28.8,31.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.4,32.4,35.2,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.4,32.4,35.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.4,32.4,35.2,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.4,32.4,35.2,'rect')
    for t in (0.167, 0.5, 0.833): s.win(F,t,1.3,35.8,37.6,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.3,35.8,37.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Lf,t,1.3,35.8,37.6,'rect')
    for t in (0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944): s.win(Rt,t,1.3,35.8,37.6,'rect')
    # Stage 3: materials/refinement/features
    s.box(U0,U1,V0,V1,0,6.8,mat='trim')
    for t in (0.14,0.3,0.5,0.7,0.86): s.win(F,t,2.6,0.2,4.6,'door')
    s.box(U0,U1,V0,V1,35.4,38.0,mat='accent')
    s.box(cx-5,cx+5,cy-4,cy+4,38.0,40.8,mat='wall')
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 38.0m/total 40.5m from nomination stories/form + photo proportion; Overture height None.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
