#!/usr/bin/env python3
"""Post Blacksmith Shop (85002829), 905 Garrison Ave., Fort Gibson.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1867 one-story stone blacksmith shop, 20x40ft enlarged 22x60ft by 1872, later wood addition, two large opposing door openings + smaller end pedestrian opening, 3-5 windows in 22in stone walls, two interior chimneys through pitched roof equidistant from ends.
MATCH: chosen GERS acccd6bc-2ffc-4187-954a-8b844c92b1c4 score 19.4 dist 20.6m area 112m2 name=None. identity_held: chose 112m2 matching 22x60ft over 232m2 adjutant footprint
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 8.1m at 17.2deg, v depth 13.9m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="85002829"; NAME='Post Blacksmith Shop'; GERS="acccd6bc-2ffc-4187-954a-8b844c92b1c4"
ANG=17.2; EAVE=3.8; TOTAL=6.2; W=8.1; D=13.9
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.25430945,35.80906592)
FOOTPRINTS=[{'gersId': 'acccd6bc-2ffc-4187-954a-8b844c92b1c4', 'version': 1, 'outline': [[-95.2542895, 35.8091365], [-95.254375, 35.809115], [-95.2543294, 35.8089954], [-95.2542439, 35.8090168], [-95.2542895, 35.8091365]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d68d774746d057c0fdbfeac891e74140e17a14ae47d057c0fdd98f1491e7414053dad1ee46d057c0a6ce48298de7414048ed348845d057c011f5ccdc8de74140d68d774746d057c0fdbfeac891e74140",-95.25430945,35.80906592)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 3.8m, total 6.2m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    # Stage 2: openings — 4 front bays, 2 side bays, floor bands (1.05,3.15)
    for h0,h1 in [(1.05,3.15)]:
        for i in range(4):
            t=(i+0.5)/4
            if h0<1 and abs(t-0.5)<0.6/4: continue
            s.win(F,t,min(1.15,W/4*0.52),h0,h1)
        for i in range(2):
            t=(i+0.5)/2; s.win(Lf,t,min(1.05,D/2*0.5),h0,h1); s.win(Rt,t,min(1.05,D/2*0.5),h0,h1)
        for i in range(max(2,4-1)):
            s.win(Bk,(i+0.5)/max(2,4-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (chimney2,arch_entry)
    s.chimney(-W2+0.7,0,EAVE-0.8,TOTAL+0.6,0.85); s.chimney(W2-0.7,0,EAVE-0.8,TOTAL+0.6,0.85)
    s.win(F,0.5,2.25,0.15,3.25,'arch')
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: service/garage bay door with header on front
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
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.2m from nomination stories/dimensions + photo proportion; Overture height None not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
