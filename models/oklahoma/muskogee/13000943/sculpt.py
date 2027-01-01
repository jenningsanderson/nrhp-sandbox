#!/usr/bin/env python3
"""St. Philip's Episcopal Church (13000943), 502 N. 9th St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1931 Tudor Revival church, one story over raised basement, tall pedimented front/rear gables, brick+concrete, metal casement windows, one stained-glass window, brick buttresses, concrete copings/water table/label mouldings, faces west long axis N-S.
MATCH: chosen GERS e2ff5f07-2b85-4504-a54f-69aaf6f47d0d score 29.6 dist 10.4m area 138m2 name=None. identity_held: nearest of tight cluster 10.4m, footprint smaller than described church; assumptive
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 9.2m at 72.6deg, v depth 15.0m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="13000943"; NAME="St. Philip's Episcopal Church"; GERS="e2ff5f07-2b85-4504-a54f-69aaf6f47d0d"
ANG=72.6; EAVE=4.6; TOTAL=8.2; W=9.2; D=15.0
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.3, 0.28, 0.3, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.37708530,35.75741710)
FOOTPRINTS=[{'gersId': 'e2ff5f07-2b85-4504-a54f-69aaf6f47d0d', 'version': 4, 'outline': [[-95.3771494, 35.7574769], [-95.37718, 35.7573976], [-95.3770212, 35.7573573], [-95.3769906, 35.7574366], [-95.3771494, 35.7574769]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002fad3c3723d857c0dc7cc800f5e04140232d95b723d857c0d1089167f2e0414084f9861d21d857c085718115f1e0414090792e9d20d857c08fe5b8aef3e041402fad3c3723d857c0dc7cc800f5e04140",-95.37708530,35.75741710)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 4.6m, total 8.2m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.38)
    # Stage 2: openings — 3 front bays, 5 side bays, floor bands (1.05,3.95)
    for h0,h1 in [(1.05,3.95)]:
        for i in range(3):
            t=(i+0.5)/3
            if h0<1 and abs(t-0.5)<0.6/3: continue
            s.win(F,t,min(1.15,W/3*0.52),h0,h1)
        for i in range(5):
            t=(i+0.5)/5; s.win(Lf,t,min(1.05,D/5*0.5),h0,h1); s.win(Rt,t,min(1.05,D/5*0.5),h0,h1)
        for i in range(max(2,3-1)):
            s.win(Bk,(i+0.5)/max(2,3-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (buttress,steps,cross)
    for v in (-D2+1.2,0,D2-1.2):
        s.box(-W2-0.55,-W2,v-0.45,v+0.45,0,EAVE-0.35,mat='wall'); s.box(W2,W2+0.55,v-0.45,v+0.45,0,EAVE-0.35,mat='wall')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.box(-0.07,0.07,D2+0.02,D2+0.16,TOTAL-0.15,TOTAL+0.85,mat='trim'); s.box(-0.38,0.38,D2+0.02,D2+0.16,TOTAL+0.42,TOTAL+0.58,mat='trim')
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: pilaster/buttress strips at front corners and centre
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.2m from nomination stories/dimensions + photo proportion; Overture height 6.732876777648926 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
