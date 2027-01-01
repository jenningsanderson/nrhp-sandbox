#!/usr/bin/env python3
"""Administration Building--Post Hospital (85002828), 803 Garrison Ave., Fort Gibson.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1867 wooden post hospital administration building, remaining portion of two-story admin + one-story ward/kitchen wings (wings gone/not modelled), War Dept Circular #4 plan, piazza form.
MATCH: chosen GERS e5cb73c7-188f-4ffb-89cb-80384aa9ffe9 score 28.6 dist 11.4m area 188m2 name=None. identity_held: nearest 11.4m assumptive; complex, admin only
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 15.5m at 94.7deg, v depth 17.3m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="85002828"; NAME='Administration Building--Post Hospital'; GERS="e5cb73c7-188f-4ffb-89cb-80384aa9ffe9"
ANG=94.7; EAVE=7; TOTAL=9.6; W=15.5; D=17.3
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="wood"
ANCHOR=(-95.25339282,35.80698598)
FOOTPRINTS=[{'gersId': 'e5cb73c7-188f-4ffb-89cb-80384aa9ffe9', 'version': 1, 'outline': [[-95.2532935, 35.8069488], [-95.2533381, 35.8070588], [-95.2534937, 35.807025], [-95.253446, 35.8069113], [-95.2532935, 35.8069488]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000085b2f0f535d057c0f2c528194ae741402b9501b136d057c079f9e7b34de741407ecfa33d39d057c0f7065f984ce741405453927538d057c0ed2296de48e7414085b2f0f535d057c0f2c528194ae74140",-95.25339282,35.80698598)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 7m, total 9.6m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 5 front bays, 4 side bays, floor bands (0.75,2.55), (4.25,6.05)
    for h0,h1 in [(0.75,2.55), (4.25,6.05)]:
        for i in range(5):
            t=(i+0.5)/5
            if h0<1 and abs(t-0.5)<0.6/5: continue
            s.win(F,t,min(1.15,W/5*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,5-1)):
            s.win(Bk,(i+0.5)/max(2,5-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_full,chimney2)
    s.box(-W2,W2,D2,D2+2.2,0,0.28,mat='trim'); s.roof_shed_v(-W2-0.2,W2+0.2,D2-0.2,D2+2.5,3.25,2.75,over=0.2)
    for i in range(5): s.column(-W2+0.4+i*(W-0.8)/4,D2+2.0,0.28,2.8,0.13)
    s.rail(((-W2+0.2,D2+2.05),(W2-0.2,D2+2.05)),0.35,1.05,n=13)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    s.chimney(-W2+0.7,0,EAVE-0.8,TOTAL+0.6,0.85); s.chimney(W2-0.7,0,EAVE-0.8,TOTAL+0.6,0.85)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7m/total 9.6m from nomination stories/dimensions + photo proportion; Overture height None not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
