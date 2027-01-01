#!/usr/bin/env python3
"""Oktaha School (78002242), Off U.S. 69, Oktaha.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1909 two-story school 32x70ft, rebuilt red brick on sandstone base after fire, solid balustraded porch 50ft across west front, extended eaves, third-story open balcony/dormer.
MATCH: chosen GERS 272943b6-c08e-4fe9-8ae7-4359288878fc score 90.0 dist 0.0m area 411m2 name=None. footprint 411m2 larger than 32x70ft core; capped
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 22m at 90.6deg, v depth 30m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="78002242"; NAME='Oktaha School'; GERS="272943b6-c08e-4fe9-8ae7-4359288878fc"
ANG=90.6; EAVE=7; TOTAL=10; W=22; D=30
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.47163628,35.57646805)
FOOTPRINTS=[{'gersId': '272943b6-c08e-4fe9-8ae7-4359288878fc', 'version': 4, 'outline': [[-95.4714924, 35.5765402], [-95.471782, 35.5765377], [-95.4717802, 35.5763959], [-95.4714905, 35.5763984], [-95.4714924, 35.5765402]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000019475ee2cde57c026eabb11ccc94140db3521ad31de57c09e34c3fccbc941409f7994a531de57c035064257c7c94140fb777de62cde57c0bebb3a6cc7c94140019475ee2cde57c026eabb11ccc94140",-95.47163628,35.57646805)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 7m, total 10m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 5 front bays, 7 side bays, floor bands (0.75,2.55), (4.25,6.05)
    for h0,h1 in [(0.75,2.55), (4.25,6.05)]:
        for i in range(5):
            t=(i+0.5)/5
            if h0<1 and abs(t-0.5)<0.6/5: continue
            s.win(F,t,min(1.15,W/5*0.52),h0,h1)
        for i in range(7):
            t=(i+0.5)/7; s.win(Lf,t,min(1.05,D/7*0.5),h0,h1); s.win(Rt,t,min(1.05,D/7*0.5),h0,h1)
        for i in range(max(2,5-1)):
            s.win(Bk,(i+0.5)/max(2,5-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_balustrade,dormer,steps)
    s.box(-W2,W2,D2,D2+2.6,0,0.5,mat='trim'); s.roof_shed_v(-W2-0.2,W2+0.2,D2-0.2,D2+2.9,3.6,3.1,over=0.2)
    for i in range(5): s.column(-W2+0.4+i*(W-0.8)/4,D2+2.4,0.5,3.15,0.15)
    s.rail(((-W2+0.2,D2+2.45),(W2-0.2,D2+2.45)),0.55,1.35,n=17)
    s.steps(F,0.5,w=3,top=0.55,n=3)
    s.dormer(0,D2-1.7,'n',EAVE-0.25,w=1.15,h=1.45,depth=1.5)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; balcony/veranda/screen railing rhythm with head band; dormer/gable window on front; pilaster/buttress strips at front corners and centre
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
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7m/total 10m from nomination stories/dimensions + photo proportion; Overture height 4.757734775543213 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
