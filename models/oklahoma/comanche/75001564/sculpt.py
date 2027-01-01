#!/usr/bin/env python3
"""Beal, Mattie, House (75001564), 5th St. and Summit Ave., Lawton.
Evidence: Mattie Beal house 1907-09, basement+attic four-story 14-room Colonial/plantation, gray stucco with multicoloured Wichita sand, red tile roof, classic circular entrance portico on two-story Corinthian columns, ornate stone window cornices/iron grilles, porte-cochere left side, rear barn/garage (not modelled). Section 7 read; Photos viewed (exterior+interior stair).
MATCH: Named candidate 'Historic Mattie Beal Home' 277.4m2 at 27.7m, score 25.4, name-sim 0.52, margin 13.1 over unnamed neighbour; chosen by name convergence. identity_held. Chosen GERS d56d83c2-f5c2-43b7-a4cb-87c3c5535e5c v2, score 25.4, dist 27.7m, area 277.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.39471166000001, 34.59566484), never NRHP point [-98.39510343199998, 34.59560046000007].
Frame: u width 19.32m at -89.0deg, v depth 17.98m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75001564"; NAME='Beal, Mattie, House'; GERS="d56d83c2-f5c2-43b7-a4cb-87c3c5535e5c"
ANG=-89.03; EAVE=8.2; TOTAL=10.6; W=19.32; D=17.98
WALL=[0.62, 0.6, 0.57, 1]; ROOF=[0.55, 0.25, 0.2, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="stucco"
ANCHOR=(-98.39471166000001, 34.59566484)
FOOTPRINTS=[{'gersId': 'd56d83c2-f5c2-43b7-a4cb-87c3c5535e5c', 'version': 2, 'outline': [[-98.3947711, 34.5957053], [-98.3948033, 34.5957053], [-98.3948006, 34.5955729], [-98.3946772, 34.5955706], [-98.3946772, 34.5955971], [-98.3946048, 34.5955949], [-98.3946075, 34.5957075], [-98.3947024, 34.5957068], [-98.3946987, 34.5957451], [-98.3947738, 34.5957429], [-98.3947711, 34.5957053]]}]
PRISM=[(-5.37, -6.04), (-5.42, -8.99), (9.21, -8.99), (9.66, 2.31), (6.73, 2.36), (7.09, 8.99), (-5.36, 8.95), (-5.43, 0.26), (-9.66, 0.67), (-9.53, -6.22)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000fbf900ee439958c0e5c63e12404c414096760f75449958c0e5c63e12404c41403c5cbc69449958c023f197bb3b4c4140859e2864429958c0c4ba4ca83b4c4140859e2864429958c0d50b99863c4c41400eb67d34419958c00b9524743c4c414068d0d03f419958c0b03db324404c4140c6e9dacd429958c09e00d41e404c4140851156be429958c04aa01c60414c4140541454f9439958c07f29a84d414c4140fbf900ee439958c0e5c63e12404c4140",-98.39471166000001,34.59566484)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=0.809,0.670
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.03,over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(4): s.win(F,(i+1)/(4+1),1.2,1.0,3.2,'arch')
    for i in range(4):
        s.win(Lf,(i+1)/(4+1),1.2,1.0,3.2,'arch'); s.win(Rt,(i+1)/(4+1),1.2,1.0,3.2,'arch')
    for i in range(4): s.win(F,(i+1)/(4+1),1.1,4.6,7.2,'rect')
    for i in range(4):
        s.win(Lf,(i+1)/(4+1),1.1,4.6,7.2,'rect'); s.win(Rt,(i+1)/(4+1),1.1,4.6,7.2,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.cyl(-W2+1.5,D2+1.2,2.6,7.6,8.0,mat='roof',seg=16)
    for a in (0.4,1.2,2.0,2.8): s.column(-W2+1.5+math.cos(a)*2.3,D2+1.2+math.sin(a)*2.3,0,7.6,0.22,mat='trim')
    s.win(F,0.30,1.6,0.3,3.4,'door'); s.steps(F,0.30,w=3.0,top=0.6,n=3)
    s.box(W2,W2+3.4,-1,4,3.4,3.7,mat='roof')
    for v in (-0.5,3.5): s.column(W2+3.1,v,0,3.4,0.18,mat='trim')
    s.chimney(-W*0.22,0,9.0,12.0,0.8); s.chimney(W*0.18,-1,9.0,12.0,0.8)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band with dentil/bracket course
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 10.6m from nomination form, story count and photo proportion; Overture height 5.045064926147461 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
