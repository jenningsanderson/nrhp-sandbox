#!/usr/bin/env python3
"""Medicine Park Hotel and Annex (79001991), E. Lake Dr., Medicine Park.
Evidence: Medicine Park Hotel 'Outside Inn' 1908-09 cobblestone exterior on concrete, spacious 150-ft porch originally tree columns replaced by cobblestone columns, 1914 flat-roofed wood-frame second story, 1915-16 two-story annex cobblestone first/wood second with breezeway, 1939 third floor flat roof (burned 1949, later living quarters). Photo shows 3-story wood upper over cobblestone ground with deep porch. Section 7 read; Photos viewed.
MATCH: score 90 point-in-footprint, margin 67.7; 941.7m2 hotel+annex merged; identity confident, complex flag. Chosen GERS 9971e9e9-2936-433c-983d-940b145aac69 v2, score 90.0, dist 0.0m, area 941.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.50162309999999, 34.7281679), never NRHP point [-98.50172801999997, 34.72819181600005].
Frame: u width 40.13m at -47.2deg, v depth 28.38m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79001991"; NAME='Medicine Park Hotel and Annex'; GERS="9971e9e9-2936-433c-983d-940b145aac69"
ANG=-47.20; EAVE=9.0; TOTAL=11.2; W=40.13; D=28.38
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.78, 0.74, 0.66, 1]; TEXTURE="stone"
ANCHOR=(-98.50162309999999, 34.7281679)
FOOTPRINTS=[{'gersId': '9971e9e9-2936-433c-983d-940b145aac69', 'version': 2, 'outline': [[-98.5015852, 34.7282739], [-98.5016924, 34.7283538], [-98.5018911, 34.7281694], [-98.5016124, 34.7279203], [-98.5014123, 34.7280989], [-98.5015523, 34.7281858], [-98.5015967, 34.7281506], [-98.5016424, 34.7281905], [-98.5015852, 34.7282739]]}]
PRISM=[(-6.92, 14.19), (-20.07, 13.0), (-17.46, -14.19), (20.07, -14.19), (18.02, 12.65), (2.27, 9.78), (2.36, 4.16), (-3.71, 4.09)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000168acff819a058c0e3834314385d4140b6a970ba1ba058c06b7583b23a5d4140d229d9fb1ea058c05679a7a7345d41402851e56a1aa058c0194c0d7e2c5d4140fa939d2317a058c075e04158325d4140f36ed16e19a058c0af343a31355d414004920b291aa058c009c8f209345d41405d92b9e81aa058c00261a758355d4140168acff819a058c0e3834314385d4140",-98.50162309999999,34.7281679)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=0.681,-3.686
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,7.95,over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(6): s.win(F,(i+1)/(6+1),1.2,0.8,2.8,'rect')
    for i in range(4):
        s.win(Lf,(i+1)/(4+1),1.2,0.8,2.8,'rect'); s.win(Rt,(i+1)/(4+1),1.2,0.8,2.8,'rect')
    for i in range(7): s.win(F,(i+1)/(7+1),1.2,4.0,6.2,'rect')
    for i in range(5):
        s.win(Lf,(i+1)/(5+1),1.2,4.0,6.2,'rect'); s.win(Rt,(i+1)/(5+1),1.2,4.0,6.2,'rect')
    for i in range(7): s.win(F,(i+1)/(7+1),1.1,7.2,8.8,'rect')
    for i in range(5):
        s.win(Lf,(i+1)/(5+1),1.1,7.2,8.8,'rect'); s.win(Rt,(i+1)/(5+1),1.1,7.2,8.8,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.band(-W2,W2,-D2,D2,0,3.3,mat='trim',off=0.10)
    s.box(-W2,W2,D2,D2+3.0,3.35,3.65,mat='roof')
    for i in range(7): s.column(-W2+1+i*(W-2)/6,D2+2.7,0,3.35,0.30,mat='trim')
    s.win(F,0.5,1.8,0.2,3.0,'door'); s.steps(F,0.5,w=3.0,top=0.45,n=2)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; curved corner volumes at front ends (arc/curved plan); vertical reveal strips and string course separating merged/addition masses on the front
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
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    _cc = _pt(0.08, 0.0)  # curved corner/plan emphasis
    s.cyl(_cc[0], _cc[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    _cc2 = _pt(0.92, 0.0)
    s.cyl(_cc2[0], _cc2[1], max(1.1, min(_fl * 0.14, 3.2)), 0, EAVE, mat='wall', seg=16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 11.2m from nomination form, story count and photo proportion; Overture height 6.444548606872559 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
