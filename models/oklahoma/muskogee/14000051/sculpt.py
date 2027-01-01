#!/usr/bin/env python3
"""Beth Israel Temple (14000051), 320 S. 9th St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1938 Mission Revival temple, one story, shaped Mission pedimented front/rear gables, brick stuccoed/painted white, arch-topped wood windows, small circular window main elevation, battered buttresses.
MATCH: chosen GERS 3d8fcf4e-101a-4d4d-ac91-c6ef22836f64 score 90.0 dist 0.0m area 189m2 name=None. Score/margin per brief.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 10.5m at 66.4deg, v depth 17.9m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="14000051"; NAME='Beth Israel Temple'; GERS="3d8fcf4e-101a-4d4d-ac91-c6ef22836f64"
ANG=66.4; EAVE=4.4; TOTAL=7.6; W=10.5; D=17.9
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.5, 0.42, 0.36, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stucco"
ANCHOR=(-95.38070905,35.74871130)
FOOTPRINTS=[{'gersId': '3d8fcf4e-101a-4d4d-ac91-c6ef22836f64', 'version': 4, 'outline': [[-95.3807769, 35.7487871], [-95.3808237, 35.7487001], [-95.3806412, 35.7486355], [-95.3805944, 35.7487225], [-95.3807769, 35.7487871]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a02413a65ed857c056157541d8df4140ab425e6a5fd857c08701a667d5df4140a760e86c5cd857c0f38fbe49d3df41409c429da85bd857c0c2a38d23d6df4140a02413a65ed857c056157541d8df4140",-95.38070905,35.74871130)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 4.4m, total 7.6m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.38)
    # Stage 2: openings — 3 front bays, 5 side bays, floor bands (1.05,3.75)
    for h0,h1 in [(1.05,3.75)]:
        for i in range(3):
            t=(i+0.5)/3
            if h0<1 and abs(t-0.5)<0.6/3: continue
            s.win(F,t,min(1.15,W/3*0.52),h0,h1)
        for i in range(5):
            t=(i+0.5)/5; s.win(Lf,t,min(1.05,D/5*0.5),h0,h1); s.win(Rt,t,min(1.05,D/5*0.5),h0,h1)
        for i in range(max(2,3-1)):
            s.win(Bk,(i+0.5)/max(2,3-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (buttress,disc,steps)
    for v in (-D2+1.2,0,D2-1.2):
        s.box(-W2-0.55,-W2,v-0.45,v+0.45,0,EAVE-0.35,mat='wall'); s.box(W2,W2+0.55,v-0.45,v+0.45,0,EAVE-0.35,mat='wall')
    s.win(F,0.5,0.85,EAVE+0.7,EAVE+1.55,'disc')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.6m from nomination stories/dimensions + photo proportion; Overture height 3.934998035430908 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
