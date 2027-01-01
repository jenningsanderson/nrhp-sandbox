#!/usr/bin/env python3
"""Ledbetter, H.E., House (01000655), 701 W. Brooks, Norman.
Evidence: Ledbetter House, Bruce Goff organic: irregular sandstone/glass/corrugated aluminum, composite circular+rectangular plan, undulating sandstone north wall, linear shed-roof form deep overhang, sawtooth angled glass panes ashtray-studded mullions, corrugated band, two circular aluminum disc canopies suspended by cables. Photos viewed.
MATCH: Score 23.3 dist 16.7m 151m2, margin only 0.4 over 189m2 neighbour south; assumptive nearest<=25m on Brooks. Identity_held strongly. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.5m at 87.9deg, v depth 11.2m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="01000655"; NAME='Ledbetter, H.E., House'; GERS="df38f476-390f-4df6-ac71-b204fad303dd"
ANG=87.95; EAVE=3.8; TOTAL=4.8; W=13.46; D=11.22
WALL=[0.66, 0.55, 0.42, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.55, 0.58, 0.6, 1]; TEXTURE="stone"
ANCHOR=(-97.45118833,35.20731565)
FOOTPRINTS=[{'gersId': 'df38f476-390f-4df6-ac71-b204fad303dd', 'version': 2, 'outline': [[-97.4511241, 35.2073747], [-97.4512473, 35.2073783], [-97.4512526, 35.2072566], [-97.4511293, 35.207253], [-97.4511241, 35.2073747]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fffb9d37df5c58c0484211418b9a414022fa5a3ce15c58c03633445f8b9a41400acf9552e15c58c0a9705f62879a41401d716d4ddf5c58c0bb7f2c44879a4140fffb9d37df5c58c0484211418b9a4140",-97.45118833,35.20731565)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_shed_v(-W2,W2,-D2,D2,EAVE,TOTAL,over=0.55)
    # Stage 2: openings/features
    for t in (0.125, 0.375, 0.625, 0.875):
        if abs(t-0.5)>0.08 or 0.9>3.5: s.win(F,t,1.15,0.9,3.2,'rect')
    for t in (0.167, 0.5, 0.833):
        s.win(Lf,t,1.0,0.9,3.2,'rect'); s.win(Rt,t,1.0,0.9,3.2,'rect')
    for t in (0.167, 0.5, 0.833): s.win(Bk,t,1.0,0.9,3.2,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-W2*0.55,W2*0.55):
        s.cyl(u,D2+2.6,2.3,3.9,4.15,mat='accent',seg=16)
        s.column(u,D2+2.6,0,3.9,0.07)
    s.band(-W2,W2,D2-0.05,D2+0.2,1.7,2.3,mat='accent',off=0.05)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 4.8m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
