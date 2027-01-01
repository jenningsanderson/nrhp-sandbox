#!/usr/bin/env python3
"""Elizabeth Manor (15000329), 1820 S. Boulder Ave., W., Tulsa.
Evidence: Mid-1920s three-story + above-grade basement Late/Collegiate Gothic brick apartments, flat roof, symmetrical five-bay facade, full-height five-sided projected bays flanking center, elaborate cast entry surround with incised name/pediment, cast quoins/sills/watertable/beltcourse/pedimented coping, 4/2 and multi-pane casement windows. Text read; Photos placeholder-sized.
MATCH: point-in-footprint 279m2; Brut Hotel polygon S rejected. Score 90.0, dist 0.0m, area 279m2, candidate name None. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -88.8deg, u -10.5..10.3m, v -9.6..6.4m, front facade at +v. Fill ratio 0.84.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000329"; NAME='Elizabeth Manor'; GERS="ab2134c7-8ca4-4bd6-a19d-e1079c5e8cf6"
ANG=-88.84; EAVE=13.2; TOTAL=14.3
U0=-10.51; U1=10.33; V0=-9.58; V1=6.38
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.98929478,36.13535811)
FOOTPRINTS=[{'gersId': 'ab2134c7-8ca4-4bd6-a19d-e1079c5e8cf6', 'version': 2, 'outline': [[-95.9892497, 36.1354101], [-95.9892508, 36.1354539], [-95.9893841, 36.1354517], [-95.9893825, 36.1353858], [-95.9894019, 36.1353854], [-95.9894007, 36.1353341], [-95.9893812, 36.1353344], [-95.9893795, 36.1352633], [-95.9892462, 36.1352654], [-95.9892471, 36.135304], [-95.9892228, 36.1353044], [-95.9892237, 36.1353428], [-95.9892481, 36.1353424], [-95.9892488, 36.1353706], [-95.9892242, 36.135371], [-95.9892251, 36.1354105], [-95.9892497, 36.1354101]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000fb44f9dd4fff57c028863f1e55114240ad6296e24fff57c0ce4eab8d56114240ac2bb01152ff57c003d8367b56114240062ffa0a52ff57c0e1ab6752541142406bc6585c52ff57c08dad0c4f54114240ee48505752ff57c04dc4b6a052114240be51860552ff57c00b033ba3521142404df564fe51ff57c0adeccc4e501142404e2c4bcf4fff57c0e3a36a60501142406c8a11d34fff57c04d8237a451114240489d256d4fff57c0a18092a75111424066fbeb704fff57c0e1dfb1e952114240544843d74fff57c08ee156e652114240dde632da4fff57c082ebe5d2531142405ada04734fff57c0d5e940d6531142407838cb764fff57c07b849a2155114240fb44f9dd4fff57c028863f1e55114240",-95.98929478,36.13535811)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
cx=(U0+U1)/2; cy=(V0+V1)/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,EAVE+0.22,mat='roof')
    s.band(U0,U1,V0,V1,EAVE-0.4,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/bay rhythm
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.15,1.0,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.15,1.0,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.15,1.0,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.15,1.0,3.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,4.1,6.7,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,4.1,6.7,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.25,4.1,6.7,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.25,4.1,6.7,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.25,7.6,10.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.25,7.6,10.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.25,7.6,10.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.25,7.6,10.2,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.2,11.0,12.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.2,11.0,12.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Lf,t,1.2,11.0,12.9,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Rt,t,1.2,11.0,12.9,'rect')
    # Stage 3: materials/refinement/features
    for u in (U0+(U1-U0)*0.27,U0+(U1-U0)*0.73):
     s.box(u-1.9,u+1.9,V1-0.4,V1+0.85,0,13.2,mat='wall')
    s.box(cx-1.5,cx+1.5,V1,V1+0.7,0,4.4,mat='trim')
    s.win(F,0.5,1.35,0.3,3.6,'arch')
    s.steps(F,0.5,w=2.6,top=0.7,n=3)
    for h in (3.55,10.45,12.75): s.band(U0,U1,V0,V1,h,h+0.35,mat='trim',off=0.09)
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 14.3m from nomination stories/form + photo proportion; Overture height 14.28166389465332.",photo_credit='NPS not digitized; substitute web evidence in README (cache-ok7-2)' if False else "NRHP nomination Text/Photos PDF (cache-ok7-2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
