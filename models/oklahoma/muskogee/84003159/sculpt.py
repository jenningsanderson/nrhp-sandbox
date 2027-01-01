#!/usr/bin/env python3
"""Coss, V. R., House (84003159), 1315 W. Okmulgee St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). Three-story red-brick house ~50x75ft red-tile hipped roof, two large one-story square porches front/west, two-story enclosed rear porch, east projecting wing leaded glass, two-story four-sided rear bay, hipped dormers each slope, tall brick chimney, four 1/1 facade windows flanking entry.
MATCH: chosen GERS 07de4535-4f12-4c2e-8155-84c97d545f1c score 33.9 dist 6.1m area 252m2 name=None. identity_held: nearest 6.1m assumptive, score33.9
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 13.7m at 68.2deg, v depth 21.6m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003159"; NAME='Coss, V. R., House'; GERS="07de4535-4f12-4c2e-8155-84c97d545f1c"
ANG=68.2; EAVE=9; TOTAL=12; W=13.7; D=21.6
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.62, 0.3, 0.24, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.38464027,35.75304277)
FOOTPRINTS=[{'gersId': '07de4535-4f12-4c2e-8155-84c97d545f1c', 'version': 4, 'outline': [[-95.3845254, 35.7530377], [-95.3846204, 35.7530636], [-95.384612, 35.7530839], [-95.3847372, 35.7531182], [-95.3847835, 35.7530067], [-95.3845631, 35.7529465], [-95.3845254, 35.7530377]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ce5e6c109cd857c0d913138a63e04140f7d7e19e9dd857c06de7566364e041408c69a67b9dd857c073d2a00d65e041407fe3c6889fd857c0de825b2d66e041409622f94aa0d857c09e15078662e04140e56f8cae9cd857c09f91088d60e04140ce5e6c109cd857c0d913138a63e04140",-95.38464027,35.75304277)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (3 floor(s), eave 9m, total 12m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 4 front bays, 4 side bays, floor bands (0.75,2.55), (3.75,5.55), (6.75,8.55)
    for h0,h1 in [(0.75,2.55), (3.75,5.55), (6.75,8.55)]:
        for i in range(4):
            t=(i+0.5)/4
            if h0<1 and abs(t-0.5)<0.6/4: continue
            s.win(F,t,min(1.15,W/4*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,4-1)):
            s.win(Bk,(i+0.5)/max(2,4-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch2,dormer4,chimney1,bay)
    s.box(-W2,-W2+5.5,D2,D2+2.6,0,0.3,mat='trim'); s.roof_hip(-W2-0.2,-W2+5.7,D2-0.2,D2+2.9,3.1,4.0,1.4,over=0.2)
    s.box(W2-5.5,W2,D2,D2+2.6,0,0.3,mat='trim'); s.roof_hip(W2-5.7,W2+0.2,D2-0.2,D2+2.9,3.1,4.0,1.4,over=0.2)
    for u in (-W2+0.4,-W2+5.1,W2-5.1,W2-0.4): s.column(u,D2+2.35,0.3,3.1,0.14)
    s.dormer(0,D2-1.8,'n',EAVE-0.25,w=1.15,h=1.45,depth=1.5); s.dormer(0,-D2+1.8,'s',EAVE-0.25,w=1.15,h=1.45,depth=1.5)
    s.dormer(-W2+1.8,0,'w',EAVE-0.25,w=1.15,h=1.45,depth=1.5); s.dormer(W2-1.8,0,'e',EAVE-0.25,w=1.15,h=1.45,depth=1.5)
    s.chimney(W2-0.7,0,EAVE-0.6,TOTAL+0.55,0.75)
    s.box(-2.5,2.5,-D2-1.25,-D2,0,6.4,mat='wall'); s.roof_hip(-2.7,2.7,-D2-1.45,-D2+0.1,6.4,7.35,1.1,over=0.18)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; dormer/gable window on front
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
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m/total 12m from nomination stories/dimensions + photo proportion; Overture height 5.829592704772949 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
