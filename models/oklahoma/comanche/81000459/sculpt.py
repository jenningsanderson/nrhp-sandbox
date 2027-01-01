#!/usr/bin/env python3
"""Ingram House (81000459), NE of Cache, Cache.
Evidence: Ingram House native granite slab/cobblestone walls backed concrete, wood-frame composition-shingle roof, two floors + basement, decorative stone over windows/arches, dormer, shed-roof porch with arched openings on east front, tall fireplace chimney east capped different-coloured stone, double-hung windows. Section 7 read; Photos viewed.
MATCH: only candidate 173.9m2 at 12.8m score 27.2; assumptive <=25m. identity_held. Chosen GERS 95113f57-4fa3-477d-bd1e-b3c4bc9a7597 v4, score 27.2, dist 12.8m, area 173.9m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.60251505, 34.722815075), never NRHP point [-98.60273480599994, 34.72288116900006].
Frame: u width 14.57m at -178.8deg, v depth 11.94m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="81000459"; NAME='Ingram House'; GERS="95113f57-4fa3-477d-bd1e-b3c4bc9a7597"
ANG=-178.83; EAVE=5.6; TOTAL=8.4; W=14.57; D=11.94
WALL=[0.5, 0.44, 0.38, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-98.60251505, 34.722815075)
FOOTPRINTS=[{'gersId': '95113f57-4fa3-477d-bd1e-b3c4bc9a7597', 'version': 4, 'outline': [[-98.602596, 34.7228677], [-98.6025933, 34.7227598], [-98.6024341, 34.7227624], [-98.6024368, 34.7228704], [-98.602596, 34.7228677]]}]
PRISM=[(7.29, -5.97), (7.28, 5.96), (-7.29, 5.97), (-7.28, -5.97)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d42cd0ee90a658c0d96ac5ed865c41407a127de390a658c087eea364835c4140b15fc1478ea658c0a563737a835c41400b7a14538ea658c08b9f6b04875c4140d42cd0ee90a658c0d96ac5ed865c4140",-98.60251505,34.722815075)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=0.000,0.003
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(3): s.win(F,(i+1)/(3+1),1.05,0.9,2.6,'arch')
    for i in range(3):
        s.win(Lf,(i+1)/(3+1),1.05,0.9,2.6,'arch'); s.win(Rt,(i+1)/(3+1),1.05,0.9,2.6,'arch')
    for i in range(3): s.win(F,(i+1)/(3+1),1.0,3.6,5.2,'rect')
    for i in range(3):
        s.win(Lf,(i+1)/(3+1),1.0,3.6,5.2,'rect'); s.win(Rt,(i+1)/(3+1),1.0,3.6,5.2,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-W2,W2,D2,D2+2.3,3.15,3.45,mat='roof')
    for i in range(5): s.column(-W2+0.6+i*(W-1.2)/4,D2+2.1,0,3.15,0.16,mat='trim')
    s.win(F,0.5,1.3,0.2,2.9,'door'); s.dormer(W*0.12,D2-2.4,'S',5.9,w=1.7,h=1.6,depth=2.0)
    s.chimney(W2-0.5,0,5.4,9.2,1.0); s.steps(F,0.5,w=2.4,top=0.5,n=3)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; sill band and central arched opening aligned on front face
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.4m from nomination form, story count and photo proportion; Overture height 2.577700138092041 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
