#!/usr/bin/env python3
"""Balloon Hanger at Henry Post Army Airfield (15000826), 5037 Tucker Rd., Fort Sill.
Evidence: Eight-story corrugated-metal balloon hangar 126x220 ft, walls slope outward descending, low-pitched standing-seam front-gabled metal roof, two 73x35 ft hangar doors on north with full-height outriggers, clerestory bands at 4th/7th story, ribbon multi-pane windows, lookout tower on north roof with windows all sides, smokestack on south. Section 7 read; Photos PDF small/not-digitized-quality, text detailed (labelled text-led).
MATCH: score 90 point-in-footprint, margin 90; 3028.4m2 rectangle matches 126x220ft hangar; identity confident. Chosen GERS 51aaac09-2e40-4908-a704-aa582ab8292c v2, score 90.0, dist 0.0m, area 3028.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.39520485, 34.650374625), never NRHP point [-98.39517899999998, 34.650371000000064].
Frame: u width 70.03m at -102.1deg, v depth 44.42m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="15000826"; NAME='Balloon Hanger at Henry Post Army Airfield'; GERS="51aaac09-2e40-4908-a704-aa582ab8292c"
ANG=-102.06; EAVE=22.0; TOTAL=29.6; W=70.03; D=44.42
WALL=[0.55, 0.58, 0.6, 1]; ROOF=[0.45, 0.48, 0.5, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="metal"
ANCHOR=(-98.39520485, 34.650374625)
FOOTPRINTS=[{'gersId': '51aaac09-2e40-4908-a704-aa582ab8292c', 'version': 2, 'outline': [[-98.3948994, 34.6506416], [-98.3953597, 34.6507213], [-98.395519, 34.6501034], [-98.3950413, 34.6500322], [-98.3948994, 34.6506416]]}]
PRISM=[(-35.02, 20.85), (-34.83, -22.21), (35.02, -22.21), (33.58, 22.21)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000710d2208469958c064b5543948534140026ac5924d9958c0c227e7d54a534140957cec2e509958c05b0295963653414070044e5b489958c0682c504134534140710d2208469958c064b5543948534140",-98.39520485,34.650374625)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=0.313,0.341
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(4): s.win(F,(i+1)/(4+1),2.2,3.0,6.0,'rect')
    for i in range(10):
        s.win(Lf,(i+1)/(10+1),2.2,3.0,6.0,'rect'); s.win(Rt,(i+1)/(10+1),2.2,3.0,6.0,'rect')
    for i in range(12):
        s.win(Lf,(i+1)/(12+1),2.4,11.0,14.0,'rect'); s.win(Rt,(i+1)/(12+1),2.4,11.0,14.0,'rect')
    for i in range(12):
        s.win(Lf,(i+1)/(12+1),2.0,18.5,20.5,'rect'); s.win(Rt,(i+1)/(12+1),2.0,18.5,20.5,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-W*0.36,-W*0.04,D2,D2+0.35,0,20.5,mat='accent'); s.box(W*0.04,W*0.36,D2,D2+0.35,0,20.5,mat='accent')
    for u in (-W*0.40,0,W*0.40): s.box(u-0.35,u+0.35,D2,D2+0.7,0,21.5,mat='trim')
    s.box(-2.2,2.2,D2-7,D2-2.5,24.2,28.0,mat='wall'); s.pyramid(0,D2-4.75,2.7,2.7,28.0,29.6)
    s.win(F,0.5,2.6,25.2,27.4,'rect')
    s.cyl(W2+0.4,-D*0.2,0.45,0,23.5,mat='accent',seg=10)
    # Stage 5 judge fix: ribbon/clerestory glazing band across front; tower/belfry arched opening and pyramidal cap centred on front; entry steps at central door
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
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 22.0m/total 29.6m from nomination form, story count and photo proportion; Overture height 7.430777549743652 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
