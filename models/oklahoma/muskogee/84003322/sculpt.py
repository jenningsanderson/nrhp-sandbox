#!/usr/bin/env python3
"""Patterson, A. W., House (84003322), 1320 W. Okmulgee St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). Three-story limestone coursed-ashlar house ~55x85ft full basement, gently pitched red-tile hipped roof large cross gables front/rear, small entry porch, enclosed NW porch, 10x55ft east porch, four 1/1 windows left of entry facade.
MATCH: chosen GERS 9ac335db-ebe6-4eed-8a3c-a47c689c6bdf score 2.6 dist 37.4m area 360m2 name=None. identity_held: NRHP point south across Okmulgee among south-side houses; chose 360m2 north-side footprint (even address 1320)
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 16.3m at 71.2deg, v depth 25.2m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003322"; NAME='Patterson, A. W., House'; GERS="9ac335db-ebe6-4eed-8a3c-a47c689c6bdf"
ANG=71.2; EAVE=9; TOTAL=12.5; W=16.3; D=25.2
WALL=[0.8, 0.76, 0.66, 1]; ROOF=[0.62, 0.3, 0.24, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.38484915,35.75385143)
FOOTPRINTS=[{'gersId': '9ac335db-ebe6-4eed-8a3c-a47c689c6bdf', 'version': 4, 'outline': [[-95.3848028, 35.753901], [-95.3849721, 35.753943], [-95.3850234, 35.7538064], [-95.3847609, 35.7537413], [-95.3847212, 35.7538469], [-95.3848145, 35.75387], [-95.3848028, 35.753901]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000315aec9ba0d857c0fab5f5d37fe04140d6d70462a3d857c02906483481e0414076cc2f39a4d857c0fcc165ba7ce04140e4912eec9fd857c080924c987ae04140fc04ab459fd857c072d8220e7ee04140b421ffcca0d857c0bfb7e9cf7ee04140315aec9ba0d857c0fab5f5d37fe04140",-95.38484915,35.75385143)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (3 floor(s), eave 9m, total 12.5m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 5 front bays, 5 side bays, floor bands (0.75,2.55), (3.75,5.55), (6.75,8.55)
    for h0,h1 in [(0.75,2.55), (3.75,5.55), (6.75,8.55)]:
        for i in range(5):
            t=(i+0.5)/5
            if h0<1 and abs(t-0.5)<0.6/5: continue
            s.win(F,t,min(1.15,W/5*0.52),h0,h1)
        for i in range(5):
            t=(i+0.5)/5; s.win(Lf,t,min(1.05,D/5*0.5),h0,h1); s.win(Rt,t,min(1.05,D/5*0.5),h0,h1)
        for i in range(max(2,5-1)):
            s.win(Bk,(i+0.5)/max(2,5-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch3,chimney1)
    s.box(-2.4,2.4,D2,D2+2.0,0,0.3,mat='trim'); s.roof_hip(-2.6,2.6,D2-0.2,D2+2.3,3.1,3.9,1.2,over=0.2)
    s.box(W2,W2+2.2,-D2,D2,0,0.3,mat='trim'); s.roof_shed_u(W2-0.2,W2+2.5,-D2,D2,3.3,2.8,over=0.2)
    s.chimney(W2-0.7,0,EAVE-0.6,TOTAL+0.55,0.75)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m/total 12.5m from nomination stories/dimensions + photo proportion; Overture height 6.696748733520508 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
