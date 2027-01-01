#!/usr/bin/env python3
"""Manhattan Building (83002095), 325 W. Broadway, Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1911 eight-story light-gray pressed brick/stone Sullivanesque, ~65x120ft, flat roof+1957 penthouse, two-story base, colossal columns flanking recessed main entry, bands of three 1/1 windows, paired upper windows in vertical bands, dentil second-floor cornice.
MATCH: chosen GERS 7e102064-6e5a-44ae-964d-577ca4ca6c66 score 52.1 dist 2.3m area 530m2 name=Manhattan Apartments. Score/margin per brief.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 22m at 157.1deg, v depth 36m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83002095"; NAME='Manhattan Building'; GERS="7e102064-6e5a-44ae-964d-577ca4ca6c66"
ANG=157.1; EAVE=25; TOTAL=27; W=22; D=36
WALL=[0.78, 0.76, 0.7, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.37206875,35.74953108)
FOOTPRINTS=[{'gersId': '7e102064-6e5a-44ae-964d-577ca4ca6c66', 'version': 2, 'outline': [[-95.3719156, 35.7496492], [-95.372071, 35.7497025], [-95.3722219, 35.749413], [-95.3720665, 35.7493596], [-95.3719156, 35.7496492]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d2b71677cdd757c07dbc4681f4df41409032e202d0d757c05e9d6340f6df4140b8d6cd7bd2d757c03f19e3c3ecdf4140fb5b02f0cfd757c0c978ef03ebdf4140d2b71677cdd757c07dbc4681f4df4140",-95.37206875,35.74953108)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (8 floor(s), eave 25m, total 27m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 6 front bays, 6 side bays, floor bands (0.75,2.55), (3.88,5.67), (7.0,8.8), (10.12,11.93), (13.25,15.05), (16.38,18.18), (19.5,21.3), (22.62,24.43)
    for h0,h1 in [(0.75,2.55), (3.88,5.67), (7.0,8.8), (10.12,11.93), (13.25,15.05), (16.38,18.18), (19.5,21.3), (22.62,24.43)]:
        for i in range(6):
            t=(i+0.5)/6
            if h0<1 and abs(t-0.5)<0.6/6: continue
            s.win(F,t,min(1.15,W/6*0.52),h0,h1)
        for i in range(6):
            t=(i+0.5)/6; s.win(Lf,t,min(1.05,D/6*0.5),h0,h1); s.win(Rt,t,min(1.05,D/6*0.5),h0,h1)
        for i in range(max(2,6-1)):
            s.win(Bk,(i+0.5)/max(2,6-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (colonnade2,band,canopy,steps)
    for i in range(6): s.column(-W2+1+i*(W-2)/5,D2+0.35,0,7.2,0.34)
    s.band(-W2,W2,-D2,D2,7.0,7.45,mat='trim',off=0.1)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.box(-2.5,2.5,D2,D2+1.65,3.15,3.42,mat='accent')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: cornice/parapet cap band with dentil/bracket course; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 25m/total 27m from nomination stories/dimensions + photo proportion; Overture height 18.687564849853516 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
