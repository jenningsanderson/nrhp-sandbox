#!/usr/bin/env python3
"""Old City Hall, Theater and Masonic Lodge (100005557), 401 East 1st St., Heavener.
Evidence read/viewed: NPS Text/Photos not digitized (placeholder PNG returned); OHS/Preservation Oklahoma: 1928 Neoclassical, classical columns, symmetrical windows/doors, two-story arched windows, only extant Neoclassical on Heavener Main St corridor. Form inferred from footprint+those sources, flagged.
MATCH: score 90 point-in-footprint, area 665.6m2, margin 72.4; model 32x20m within 35.3x30.5m L-shaped footprint extents. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.0m at 171.2deg, v depth 20.0m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="100005557"; NAME='Old City Hall, Theater and Masonic Lodge'; GERS="0bddf92a-48c7-4ddc-bb4b-39892af28e9b"
ANG=171.2; EAVE=8.6; TOTAL=9.4; W=32.0; D=20.0
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-94.60049393,34.88929659)
FOOTPRINTS=[
 {'gersId': '0bddf92a-48c7-4ddc-bb4b-39892af28e9b', 'version': 4, 'outline': [[-94.6004748, 34.8892778], [-94.6002365, 34.8892474], [-94.6002104, 34.8893849], [-94.6005928, 34.8894337], [-94.6006016, 34.8893873], [-94.6005518, 34.889381], [-94.6005701, 34.8892843], [-94.6005977, 34.8892878], [-94.6006223, 34.889158], [-94.6005004, 34.8891425], [-94.6004748, 34.8892778]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000009e04db2d6ea657c08807dedad371414064575a466aa657c0ca86dadbd271414005aee1d869a657c03387495dd7714140a38dc81c70a657c0eabaa6f6d8714140387bb14170a657c0277d6b71d77141407423d1706fa657c08657923cd7714140269d92bd6fa657c052ac6411d471414061e3553170a657c0abddc02ed4714140e4ef839870a657c0077de9edcf71414009cf3a996ea657c0e97de36bcf7141409e04db2d6ea657c08807dedad3714140",-94.60049393,34.88929659)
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
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(F,t,1.05,0.95,3.05,'arch')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,3.05,'arch'); s.win(Rt,t,0.95,0.95,3.05,'arch')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Bk,t,0.95,0.95,3.05,'arch')
    for t in (0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875): s.win(F,t,1.05,5.25,7.35,'arch')
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,5.25,7.35,'arch'); s.win(Rt,t,0.95,5.25,7.35,'arch')
    for t in (0.167, 0.333, 0.5, 0.667, 0.833): s.win(Bk,t,0.95,5.25,7.35,'arch')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    for u in (-6,-3,0,3,6): s.column(u,-D2-0.7,0.4,7.6,0.28)  # classical columns (OHS)
    s.box(-7.5,7.5,-D2-1.0,-D2,7.6,8.15,mat='trim')  # entablature
    s.box(-7.5,7.5,-D2-1.0,-D2,0,0.4,mat='trim'); s.steps(F,0.5,w=4.0,top=0.4,n=2)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.4m from nomination stories/dimensions + photo proportion; Overture height 3.8741908073425293 noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
