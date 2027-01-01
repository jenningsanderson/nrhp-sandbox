#!/usr/bin/env python3
"""Lawton National Guard Armory (07000519), 600 Northwest Cache Rd., Lawton.
Evidence: Modern armory: dominant circular drill hall 146 ft diameter with concrete domed roof, 16+8 domed skylights, central ventilator, aluminum panel walls, attached rectangular office via glass vestibule, brick end/perpendicular walls, flat office roof, ribbon windows, red signs. Section 7 read; Photos viewed.
MATCH: REJECTED nearest 162m2 fragment (16.6m, too small for 146ft-diameter drill hall); chose 2061.9m2 candidate at 20.6m by size/form convergence, score 19.4. identity_held assumptive. Chosen GERS 89d90fd8-0906-4ab9-8c9e-854e614086d5 v2, score 19.4, dist 20.6m, area 2061.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.397146075, 34.622564545), never NRHP point [-98.39774418199994, 34.622576630000026].
Frame: u width 74.94m at 166.2deg, v depth 44.89m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000519"; NAME='Lawton National Guard Armory'; GERS="89d90fd8-0906-4ab9-8c9e-854e614086d5"
ANG=166.24; EAVE=5.0; TOTAL=8.1; W=74.94; D=44.89
WALL=[0.62, 0.64, 0.66, 1]; ROOF=[0.78, 0.78, 0.75, 1]; ACCENT=[0.55, 0.25, 0.2, 1]; TEXTURE="metal"
ANCHOR=(-98.397146075, 34.622564545)
FOOTPRINTS=[{'gersId': '89d90fd8-0906-4ab9-8c9e-854e614086d5', 'version': 2, 'outline': [[-98.3969711, 34.6225689], [-98.397015, 34.6225779], [-98.3970369, 34.6226652], [-98.3971027, 34.622742], [-98.397196, 34.6227856], [-98.3973075, 34.6227931], [-98.3974246, 34.622757], [-98.3974886, 34.6226953], [-98.3975197, 34.622593], [-98.3974886, 34.6224907], [-98.3973935, 34.6224109], [-98.3972691, 34.6223823], [-98.3971667, 34.6224019], [-98.3970808, 34.6224606], [-98.3970588, 34.6224907], [-98.3970076, 34.6224786], [-98.397004, 34.6224485], [-98.3967407, 34.6224019], [-98.3966913, 34.6225463], [-98.3969583, 34.6226005], [-98.3969711, 34.6225689]]}]
PRISM=[(-11.98, -4.08), (-7.84, -4.09), (-3.59, -12.99), (4.28, -19.8), (13.73, -22.45), (23.85, -20.82), (33.32, -14.39), (37.39, -6.37), (37.47, 5.29), (32.01, 15.59), (21.45, 22.09), (9.63, 22.45), (1.03, 18.11), (-5.07, 9.94), (-6.23, 6.23), (-11.11, 6.41), (-12.22, 9.56), (-36.87, 8.83), (-37.47, -7.75), (-12.29, -7.75)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001500000042fd78f9679958c0db807456b04f41405f419ab1689958c02fdbf3a1b04f41408933750d699958c0bc2d477eb34f4140d06971216a9958c03eec8502b64f41408786c5a86b9958c0ba354470b74f414027bd6f7c6d9958c055562eafb74f41400ee896676f9958c0732d5a80b64f41401a620674709958c0bb6fc67ab44f414002c177f6709958c0f9db9e20b14f41401a620674709958c0364877c6ad4f4140278925e56e9958c043160e29ab4f4140870d60db6c9958c0fc0d2439aa4f4140dbe3e02d6b9958c0f0bb8eddaa4f4140a67796c5699958c03606f8c9ac4f4140b2255069699958c0364877c6ad4f4140dc909092689958c0ddbaf660ad4f414065187783689958c0dd787764ac4f41407fdf1a33649958c0f0bb8eddaa4f4140e506e863639958c0775fdf98af4f41400c18c9c3679958c093fc885fb14f414042fd78f9679958c0db807456b04f4140",-98.397146075,34.622564545)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-3.476,-0.199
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
    for i in range(8): s.win(F,(i+1)/(8+1),1.6,2.6,4.2,'rect')
    for i in range(6):
        s.win(Lf,(i+1)/(6+1),1.6,2.6,4.2,'rect'); s.win(Rt,(i+1)/(6+1),1.6,2.6,4.2,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.cyl(-W*0.18,0,min(W,D)*0.42,4.9,6.2,mat='roof',seg=24)
    s.cone(-W*0.18,0,min(W,D)*0.42,6.2,7.6,mat='roof',seg=24)
    s.cyl(-W*0.18,0,1.6,7.3,8.1,mat='trim',seg=12)
    for a in range(8):
        s.cyl(-W*0.18+math.cos(a*math.pi/4)*min(W,D)*0.30,math.sin(a*math.pi/4)*min(W,D)*0.30,0.55,6.4,6.9,mat='accent',seg=8)
    s.box(W*0.18,W*0.30,D2-0.2,D2+1.6,0,3.6,mat='accent')
    s.win(F,0.62,2.2,0.2,3.2,'door'); s.box(W*0.05,W*0.42,D2,D2+0.15,3.7,4.5,mat='accent')
    s.column(-W2+1,D2+2,0,9,0.05,mat='trim')
    # Stage 5 judge fix: existing drill-hall dome raised into a cone volume with central ventilator, ring of domed skylights and office-link vestibule emphasis; ribbon/clerestory glazing band across front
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
    # raise existing drill-hall dome (centre -W*0.18,0 in stage 3) into volume
    s.cone(-W * 0.18, 0, min(W, D) * 0.34, 6.0, 8.7, mat='roof', seg=24)  # domed roof volume
    s.cyl(-W * 0.18, 0, 1.7, 8.2, 9.0, mat='trim', seg=12)  # central ventilator
    for _a in range(8):  # domed skylights on dome slope
        s.cyl(-W * 0.18 + _math.cos(_a * _math.pi / 4) * min(W, D) * 0.22, _math.sin(_a * _math.pi / 4) * min(W, D) * 0.22, 0.65, 6.9, 7.55, mat='accent', seg=8)
    _ol2 = _pt(0.72, 1.2)  # office-link glass vestibule emphasis
    s.box(_ol2[0] - 2.6, _ol2[0] + 2.6, _ol2[1] - 0.9, _ol2[1] + 0.9, 0, 3.4, mat='accent')
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 8.1m from nomination form, story count and photo proportion; Overture height 6.674039363861084 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
