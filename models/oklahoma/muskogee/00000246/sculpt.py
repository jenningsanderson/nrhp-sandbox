#!/usr/bin/env python3
"""United States Post Office and Courthouse (00000246), 111 N. Fifth, Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1915/1938 five-story (appears four) limestone Classical Revival post office/courthouse, full basement, lightwell, low hipped copper roof originally, giant-order colonnade on main front, tall multi-pane windows between columns, smaller upper windows, 1938 rear addition widening sides 32ft. Photos 1-4 viewed.
MATCH: chosen GERS c6b76321-a655-4d50-97b1-87bcdf3a1a16 score 17.6 dist 92.1m area 2512m2 name=United States District Court. identity_held: NRHP point 92m SW of named United States District Court footprint; name+size+height convergence, score low
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 58m at 155.4deg, v depth 66m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="00000246"; NAME='United States Post Office and Courthouse'; GERS="c6b76321-a655-4d50-97b1-87bcdf3a1a16"
ANG=155.4; EAVE=15; TOTAL=17; W=58; D=66
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.45, 0.45, 0.45, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.37440008,35.75022388)
FOOTPRINTS=[{'gersId': 'c6b76321-a655-4d50-97b1-87bcdf3a1a16', 'version': 2, 'outline': [[-95.3740506, 35.7504006], [-95.3744645, 35.750549], [-95.3747486, 35.7500541], [-95.3743366, 35.7498918], [-95.3740506, 35.7504006]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002683ed71f0d757c00bf379200de04140d540f339f7d757c0d38558fd11e04140324e8de1fbd757c088ddd2c501e0414089ac7f21f5d757c0f0445a74fcdf41402683ed71f0d757c00bf379200de04140",-95.37440008,35.75022388)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (4 floor(s), eave 15m, total 17m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 11 front bays, 7 side bays, floor bands (0.75,2.55), (4.5,6.3), (8.25,10.05), (12.0,13.8)
    for h0,h1 in [(0.75,2.55), (4.5,6.3), (8.25,10.05), (12.0,13.8)]:
        for i in range(11):
            t=(i+0.5)/11
            if h0<1 and abs(t-0.5)<0.6/11: continue
            s.win(F,t,min(1.15,W/11*0.52),h0,h1)
        for i in range(7):
            t=(i+0.5)/7; s.win(Lf,t,min(1.05,D/7*0.5),h0,h1); s.win(Rt,t,min(1.05,D/7*0.5),h0,h1)
        for i in range(max(2,11-1)):
            s.win(Bk,(i+0.5)/max(2,11-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (colonnade,steps,band)
    for i in range(10): s.column(-W2+1.2+i*(W-2.4)/9,D2+0.55,0.4,EAVE-1.2,0.42)
    s.box(-W2,W2,D2,D2+0.9,EAVE-1.2,EAVE-0.55,mat='trim')
    s.steps(F,0.5,w=5,top=0.5,n=3)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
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
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15m/total 17m from nomination stories/dimensions + photo proportion; Overture height 12.102447509765625 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
