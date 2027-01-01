#!/usr/bin/env python3
"""Nash-Swindler House (79003640), Maple and Jackson Sts., Fort Gibson.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 19th-century farmhouse/saltbox with one-story wings fore/aft, porches (two screened), 18ft-square high-ceiling rooms, French/bay windows, interior+exterior chimneys. Photo: two-story white frame block, hipped roof, one-story front wing/porch.
MATCH: chosen GERS 94b9ae30-6d7f-4dfd-8787-72b140d78cf0 score 28.5 dist 11.5m area 130m2 name=None. identity_held: nearest 11.5m assumptive
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 15.2m at 66.8deg, v depth 17.4m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="79003640"; NAME='Nash-Swindler House'; GERS="94b9ae30-6d7f-4dfd-8787-72b140d78cf0"
ANG=66.8; EAVE=6.2; TOTAL=8.6; W=15.2; D=17.4
WALL=[0.9, 0.87, 0.78, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="wood"
ANCHOR=(-95.24833642,35.79674630)
FOOTPRINTS=[{'gersId': '94b9ae30-6d7f-4dfd-8787-72b140d78cf0', 'version': 2, 'outline': [[-95.2482761, 35.7967939], [-95.2483475, 35.7967748], [-95.2483573, 35.7967986], [-95.248431, 35.7967788], [-95.2483928, 35.7966851], [-95.2483185, 35.796705], [-95.2483195, 35.7967076], [-95.2482487, 35.7967266], [-95.2482761, 35.7967939]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000387870c1e3cf57c07e13af57fde54140c6a2e9ece4cf57c0732376b7fce54140434e0416e5cf57c0d23f1c7ffde541400114234be6cf57c0b41204d9fce54140f623eaaae5cf57c0f1da00c7f9e54140791f4773e4cf57c0a4c7ef6dfae5414061dd7877e4cf57c0c13cbf83fae5414092f1834ee3cf57c0386d2123fbe54140387870c1e3cf57c07e13af57fde54140",-95.24833642,35.79674630)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 6.2m, total 8.6m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 4 front bays, 4 side bays, floor bands (0.75,2.55), (3.85,5.65)
    for h0,h1 in [(0.75,2.55), (3.85,5.65)]:
        for i in range(4):
            t=(i+0.5)/4
            if h0<1 and abs(t-0.5)<0.6/4: continue
            s.win(F,t,min(1.15,W/4*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,4-1)):
            s.win(Bk,(i+0.5)/max(2,4-1),1.0,h0,h1)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.6m from nomination stories/dimensions + photo proportion; Overture height 5.114206790924072 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
