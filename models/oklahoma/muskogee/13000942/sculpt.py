#!/usr/bin/env python3
"""Muskogee Municipal Building (13000942), 229-231 W. Okmulgee Ave., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1930-31 three-story red-brick Municipal Building 120x200ft, ~42ft to parapet, Classical Revival central block with recessed arcade over three entrance doors, restrained Art Deco up-stepped wings, arena west elevation.
MATCH: chosen GERS 892ff9c8-329a-465b-ab56-e1077184f212 score 15.6 dist 175.6m area 2228m2 name=Muskogee City Hall. identity_held: NRHP point ~176m north; named Muskogee City Hall footprint size 2228m2 matches 120x200ft nomination
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 40m at 161.2deg, v depth 62m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="13000942"; NAME='Muskogee Municipal Building'; GERS="892ff9c8-329a-465b-ab56-e1077184f212"
ANG=161.2; EAVE=12.8; TOTAL=13.6; W=40; D=62
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.37157798,35.74822162)
FOOTPRINTS=[{'gersId': '892ff9c8-329a-465b-ab56-e1077184f212', 'version': 4, 'outline': [[-95.3712707, 35.7484474], [-95.371636, 35.7485855], [-95.3719238, 35.7480836], [-95.3715585, 35.7479456], [-95.3715009, 35.748046], [-95.3712707, 35.7484474]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000a29d2ee6c2d757c05ce3d81fcddf41400a815ce2c8d757c0416150a6d1df4140a9667b99cdd757c044561234c1df414041834d9dc7d757c0f39771aebcdf4140d0fbb5abc6d757c0aaf3a8f8bfdf4140a29d2ee6c2d757c05ce3d81fcddf4140",-95.37157798,35.74822162)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (3 floor(s), eave 12.8m, total 13.6m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 9 front bays, 11 side bays, floor bands (0.75,2.55), (5.02,6.82), (9.28,11.08)
    for h0,h1 in [(0.75,2.55), (5.02,6.82), (9.28,11.08)]:
        for i in range(9):
            t=(i+0.5)/9
            if h0<1 and abs(t-0.5)<0.6/9: continue
            s.win(F,t,min(1.15,W/9*0.52),h0,h1)
        for i in range(11):
            t=(i+0.5)/11; s.win(Lf,t,min(1.05,D/11*0.5),h0,h1); s.win(Rt,t,min(1.05,D/11*0.5),h0,h1)
        for i in range(max(2,9-1)):
            s.win(Bk,(i+0.5)/max(2,9-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (arcade,steps,band)
    for i in range(4): s.column(-3.6+i*2.4,D2+0.65,0,5.6,0.34)
    s.box(-4.8,4.8,D2,D2+1.0,5.6,6.25,mat='trim'); s.steps(F,0.5,w=6,top=0.45,n=3)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.8m/total 13.6m from nomination stories/dimensions + photo proportion; Overture height 8.83927059173584 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
