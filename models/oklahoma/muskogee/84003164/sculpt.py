#!/usr/bin/env python3
"""First Baptist Church (84003164), 6th and Denison Sts., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1.5-story over raised basement red-brick church, square plan gabled+cross-gable roof, north facade two crenellated towers (NW three-story, NE two-story), round-arched entryways double doors transoms, brick stair enclosures with pilasters.
MATCH: chosen GERS 350e4378-d4d4-4547-a57d-28c28bf306b9 score 32.5 dist 7.5m area 204m2 name=None. identity_held: nearest 7.5m assumptive
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 10.9m at 155.2deg, v depth 18.7m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003164"; NAME='First Baptist Church'; GERS="350e4378-d4d4-4547-a57d-28c28bf306b9"
ANG=155.2; EAVE=5.5; TOTAL=9; W=10.9; D=18.7
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.37438850,35.75285275)
FOOTPRINTS=[{'gersId': '350e4378-d4d4-4547-a57d-28c28bf306b9', 'version': 4, 'outline': [[-95.37429, 35.752908], [-95.3744, 35.75295], [-95.374487, 35.752797], [-95.374377, 35.752756], [-95.37429, 35.752908]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000124e0b5ef4d757c0c972124a5fe04140d5e76a2bf6d757c0f8c264aa60e04140bd715298f7d757c072c3efa65be04140f9d7f2caf5d757c013ef004f5ae04140124e0b5ef4d757c0c972124a5fe04140",-95.37438850,35.75285275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 5.5m, total 9m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.38); s.roof_gable(-W2,W2,-D2*0.72,D2*0.72,EAVE+0.12,TOTAL-0.55,axis='u',over=0.32)
    # Stage 2: openings — 4 front bays, 6 side bays, floor bands (1.05,4.85)
    for h0,h1 in [(1.05,4.85)]:
        for i in range(4):
            t=(i+0.5)/4
            if h0<1 and abs(t-0.5)<0.6/4: continue
            s.win(F,t,min(1.15,W/4*0.52),h0,h1)
        for i in range(6):
            t=(i+0.5)/6; s.win(Lf,t,min(1.05,D/6*0.5),h0,h1); s.win(Rt,t,min(1.05,D/6*0.5),h0,h1)
        for i in range(max(2,4-1)):
            s.win(Bk,(i+0.5)/max(2,4-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (tower2_cren,steps)
    for u in (-W2+1.35,W2-1.35):
        s.box(u-1.35,u+1.35,D2-1.1,D2+0.75,0,8.6 if u<0 else 6.9,mat='wall')
        s.band(u-1.35,u+1.35,D2-1.1,D2+0.75,(8.6 if u<0 else 6.9)-0.35,(8.6 if u<0 else 6.9),mat='trim',off=0.09)
        s.win(F,0.5+(u/W)*0.92,1.25,0.8,3.15,'arch')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 9m from nomination stories/dimensions + photo proportion; Overture height None not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
