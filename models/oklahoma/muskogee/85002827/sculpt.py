#!/usr/bin/env python3
"""Post Adjutant's Office (85002827), 905 Garrison Ave., Fort Gibson.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1867-68 one-story native stone adjutant office, initially 54x34ft incl piazzas, extended 88ft by 1872, north porch lost, wood-frame shingle roof assumed in nomination, two matching room sets.
MATCH: chosen GERS 75772e92-a9c1-424e-9715-e1e4f9f4a25f score 25.0 dist 15.0m area 232m2 name=None. identity_held: nearest 15m assumptive; distinct from blacksmith 112m2
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 8.4m at 109.4deg, v depth 27.6m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="85002827"; NAME="Post Adjutant's Office"; GERS="75772e92-a9c1-424e-9715-e1e4f9f4a25f"
ANG=109.4; EAVE=3.8; TOTAL=6.0; W=8.4; D=27.6
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.25460225,35.80895317)
FOOTPRINTS=[{'gersId': '75772e92-a9c1-424e-9715-e1e4f9f4a25f', 'version': 2, 'outline': [[-95.2544729, 35.8090303], [-95.2547626, 35.8089476], [-95.2547316, 35.8088761], [-95.2544419, 35.8089587], [-95.2544729, 35.8090303]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f8cdb34849d057c08efc0b4e8ee741409dcfca074ed057c0bf164f988be741407fd0c4854dd057c00d02864089e74140dbceadc648d057c047286cf58be74140f8cdb34849d057c08efc0b4e8ee74140",-95.25460225,35.80895317)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 3.8m, total 6.0m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    # Stage 2: openings — 6 front bays, 3 side bays, floor bands (1.05,3.15)
    for h0,h1 in [(1.05,3.15)]:
        for i in range(6):
            t=(i+0.5)/6
            if h0<1 and abs(t-0.5)<0.6/6: continue
            s.win(F,t,min(1.15,W/6*0.52),h0,h1)
        for i in range(3):
            t=(i+0.5)/3; s.win(Lf,t,min(1.05,D/3*0.5),h0,h1); s.win(Rt,t,min(1.05,D/3*0.5),h0,h1)
        for i in range(max(2,6-1)):
            s.win(Bk,(i+0.5)/max(2,6-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_full,chimney2)
    s.box(-W2,W2,D2,D2+2.2,0,0.28,mat='trim'); s.roof_shed_v(-W2-0.2,W2+0.2,D2-0.2,D2+2.5,3.25,2.75,over=0.2)
    for i in range(5): s.column(-W2+0.4+i*(W-0.8)/4,D2+2.0,0.28,2.8,0.13)
    s.rail(((-W2+0.2,D2+2.05),(W2-0.2,D2+2.05)),0.35,1.05,n=13)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    s.chimney(-W2+0.7,0,EAVE-0.8,TOTAL+0.6,0.85); s.chimney(W2-0.7,0,EAVE-0.8,TOTAL+0.6,0.85)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.0m from nomination stories/dimensions + photo proportion; Overture height 4.109048366546631 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
