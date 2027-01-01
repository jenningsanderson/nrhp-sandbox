#!/usr/bin/env python3
"""Lawton High School (97000197), 809 C Ave., Lawton.
Evidence: Lawton High School 1909-10 + 1922-23 north addition + 1939 PWA annex, irregular c.250x300 ft four-story brick Classical Revival, massive Ionic columns, copper-covered dome on lipped circular base with crown finial+flagpole, concrete basement band, dentil cornice, false-front gable dormers, 80-ft front porch twin columns triangular pediment, east pediment entry Doric columns, rows of recessed windows. Section 7 read; Photos viewed (dome/portico). Now Lawton City Hall in Overture name.
MATCH: score 103.2 point-in-footprint, named Lawton City Hall (same building), 3517.2m2, margin 103.2; identity confident, complex/additions flag. Chosen GERS 496a16dd-e2c8-41a7-b043-53d3a94711fa v2, score 103.2, dist 0.0m, area 3517.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.40088276666667, 34.60588954666667), never NRHP point [-98.40070019699999, 34.60590832300005].
Frame: u width 54.77m at -179.5deg, v depth 74.14m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="97000197"; NAME='Lawton High School'; GERS="496a16dd-e2c8-41a7-b043-53d3a94711fa"
ANG=-179.48; EAVE=13.0; TOTAL=21.4; W=54.77; D=74.14
WALL=[0.52, 0.32, 0.26, 1]; ROOF=[0.42, 0.55, 0.5, 1]; ACCENT=[0.86, 0.84, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-98.40088276666667, 34.60588954666667)
FOOTPRINTS=[{'gersId': '496a16dd-e2c8-41a7-b043-53d3a94711fa', 'version': 2, 'outline': [[-98.4011081, 34.6057973], [-98.4011162, 34.6055624], [-98.4009303, 34.6055602], [-98.4005237, 34.6055668], [-98.4005264, 34.6057973], [-98.4006933, 34.6057907], [-98.4006907, 34.6060412], [-98.4005237, 34.6060478], [-98.4005291, 34.606234], [-98.4011135, 34.6062296], [-98.4011108, 34.6060256], [-98.4010838, 34.6060323], [-98.4011027, 34.6059636], [-98.4011027, 34.605886], [-98.4010865, 34.6058084], [-98.4011081, 34.6057973]]}]
PRISM=[(26.41, 10.72), (27.39, 36.67), (10.36, 37.07), (-26.9, 36.68), (-26.89, 11.2), (-11.59, 11.79), (-12.08, -15.9), (-27.39, -16.49), (-27.08, -37.07), (26.47, -37.07), (26.43, -14.52), (23.95, -15.24), (25.75, -7.66), (25.82, 0.92), (24.42, 9.51)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001000000049ea4ec1ab9958c0a7c013c48a4d4140553948e3ab9958c0f8d79711834d41406e9e8fd7a89958c02e6123ff824d41407731282ea29958c08dc58036834d4140d14b7b39a29958c0a7c013c48a4d41407cce82f5a49958c0485cb68c8a4d4140ed139beaa49958c0a9030fc2924d41407731282ea29958c008686cf9924d41402a66ce44a29958c094dc6113994d4140fb1ef5d7ab9958c0ffee78ee984d4140a204a2ccab9958c0f744323f924d414025fd625bab9958c0eb686677924d414096b5a8aaab9958c081481a37904d414096b5a8aaab9958c0588d25ac8d4d41407f17b666ab9958c030d230218b4d414049ea4ec1ab9958c0a7c013c48a4d4140",-98.40088276666667,34.60588954666667)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-5.671,-0.708
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.prism(PRISM,EAVE,EAVE+0.35,mat='roof',cap='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.35,EAVE,mat='trim',off=0.08)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(7): s.win(F,(i+1)/(7+1),1.3,2.0,4.2,'rect')
    for i in range(6):
        s.win(Lf,(i+1)/(6+1),1.3,2.0,4.2,'rect'); s.win(Rt,(i+1)/(6+1),1.3,2.0,4.2,'rect')
    for i in range(7): s.win(F,(i+1)/(7+1),1.3,5.6,8.2,'rect')
    for i in range(6):
        s.win(Lf,(i+1)/(6+1),1.3,5.6,8.2,'rect'); s.win(Rt,(i+1)/(6+1),1.3,5.6,8.2,'rect')
    for i in range(7): s.win(F,(i+1)/(7+1),1.2,9.4,11.8,'rect')
    for i in range(6):
        s.win(Lf,(i+1)/(6+1),1.2,9.4,11.8,'rect'); s.win(Rt,(i+1)/(6+1),1.2,9.4,11.8,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-W*0.32,W*0.32,D2,D2+2.6,11.8,12.3,mat='trim'); s.pyramid(0,D2+1.3,W*0.34,1.7,12.3,14.2)
    for i in range(6): s.column(-W*0.27+i*W*0.108,D2+2.3,1.0,11.8,0.45,mat='trim')
    s.win(F,0.5,2.6,0.4,4.6,'door'); s.steps(F,0.5,w=W*0.5,top=1.0,n=5)
    s.cyl(0,0,5.2,13.0,15.2,mat='trim',seg=20); s.cone(0,0,5.4,15.2,19.6,mat='roof',seg=20)
    s.column(0,0,19.4,21.4,0.07,mat='trim')
    s.band(-W2,W2,-D2,D2,12.35,13.0,mat='trim',off=0.14)
    for u in (-W*0.28,0,W*0.28): s.dormer(u,D2-3.2,'S',12.6,w=2.0,h=1.7,depth=2.2)
    # Stage 5 judge fix: dome/cupola volume with drum, cone and finial; central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    _dr = max(1.2, min(_fl * 0.22, 6.0))
    s.cyl(_c[0], _c[1], _dr, EAVE - 0.3, EAVE + 0.9, mat='wall', seg=20)  # dome/cupola drum
    s.cone(_c[0], _c[1], _dr, EAVE + 0.9, max(TOTAL, EAVE + 2.2), mat='roof', seg=20)  # dome volume
    s.cyl(_c[0], _c[1], 0.45, max(TOTAL, EAVE + 2.2) - 0.4, max(TOTAL, EAVE + 2.2) + 0.5, mat='trim', seg=10)  # ventilator/finial
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 21.4m from nomination form, story count and photo proportion; Overture height 13.641702651977539 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
