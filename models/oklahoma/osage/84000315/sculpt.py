#!/usr/bin/env python3
"""Osage Bank of Fairfax (84000315), 250 N. Main St., Fairfax.
Evidence read/viewed: Section 7 + photo: Osage Bank of Fairfax two-story native sandstone coursed ashlar ~35x55ft flat roof 3ft parapet, adjoined east one-story + south two-story, west facade display windows + cutaway entry, second floor three recessed 1/1 near entry + band of four smaller, north side six recessed 1/1 second floor, deeply set openings.
MATCH: score 90 point-in-footprint but 609.6m2 extents 42x14.5m merged commercial row; modelled nomination block 16.8x10.7m only, footprintProblem merged, identity_held placement. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.8m at -179.8deg, v depth 10.7m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84000315"; NAME='Osage Bank of Fairfax'; GERS="55fbb2e7-2c7d-4872-885b-2bd5946f3ade"
ANG=-179.8; EAVE=7.4; TOTAL=8.3; W=16.8; D=10.7
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-96.70383428,36.57048830)
FOOTPRINTS=[
 {'gersId': '55fbb2e7-2c7d-4872-885b-2bd5946f3ade', 'version': 2, 'outline': [[-96.7036468, 36.5705415], [-96.7041162, 36.5705399], [-96.7041155, 36.5704085], [-96.7036461, 36.5704101], [-96.7036468, 36.5705415]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d87b968c082d58c061c1fd80074942405de5643d102d58c014c8917307494240d446753a102d58c0226e4e25034942404fdda689082d58c06f67ba3203494240d87b968c082d58c061c1fd8007494240",-96.70383428,36.57048830)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE-0.3,EAVE,mat='roof')  # flat roof
    s.band(-W2,W2,-D2,D2,EAVE-0.15,TOTAL,mat='wall',off=0.1)  # parapet
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.2, 0.4, 0.6, 0.8): s.win(F,t,1.05,0.95,3.05,'rect')
    for t in (0.143, 0.286, 0.429, 0.571, 0.714, 0.857): s.win(Lf,t,0.95,0.95,3.05,'rect'); s.win(Rt,t,0.95,0.95,3.05,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,0.95,3.05,'rect')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(F,t,1.05,4.65,6.75,'rect')
    for t in (0.143, 0.286, 0.429, 0.571, 0.714, 0.857): s.win(Lf,t,0.95,4.65,6.75,'rect'); s.win(Rt,t,0.95,4.65,6.75,'rect')
    for t in (0.333, 0.667): s.win(Bk,t,0.95,4.65,6.75,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.win(F,0.06,1.8,0.3,3.6,'arch')  # cutaway entry approx
    s.box(-3,3,-D2-0.1,-D2,6.6,7.2,mat='accent')
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.3m from nomination stories/dimensions + photo proportion; Overture height 3.5865020751953125 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
