#!/usr/bin/env python3
"""Bristow Tire Shop (95000033), 115 W. Fourth St., Bristow.
Evidence: c.1923 Bristow Tire Shop, one-story Italian Renaissance Revival, white/blue glazed brick, hipped pressed-tin roof resembling clay mission tile, small square office + two-pump porte-cochere under same hip, massive brick corner columns, pressed-tin ceiling, paneled/glazed entry, rounded-arch multi-pane windows flanking + sides, rear additions north/west forming L.
MATCH: GERS 770580f1-2b04-457d-98ff-626605aba1de v2 score 25.8 dist 14.2m area 497.7m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']; identity_held: assumptive 14.2m score25.8, rival 792m2 at 14.4m; additions merged. Anchor=footprint ring vertex-mean, never NRHP point [-96.39156378899997, 35.83102481700007].
Frame: ANG 0 (u=east width 35.4m, v=north depth 32.4m), front S. Bbox centre offset (-3.68,-4.47)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000033"; NAME="Bristow Tire Shop"; GERS="770580f1-2b04-457d-98ff-626605aba1de"
ANG=0.0; EAVE=4.6; TOTAL=6.6; W=35.4; D=32.4; CX=-3.677; CY=-4.473
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.5, 0.32, 0.26, 1]; ACCENT=[0.2, 0.35, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-96.39135786,35.83121337)
FOOTPRINTS=[{'gersId': '770580f1-2b04-457d-98ff-626605aba1de', 'version': 2, 'outline': [[-96.3912032, 35.8312452], [-96.3912025, 35.831317], [-96.391594, 35.8313195], [-96.3915947, 35.8312478], [-96.3914043, 35.8312465], [-96.3914065, 35.8310269], [-96.3913072, 35.8310263], [-96.3913051, 35.8312459], [-96.3912032, 35.8312452]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cc852579091958c07e7a223e66ea414043e73576091958c0eecd6f9868ea4140d4d347e00f1958c0778368ad68ea41405d7237e30f1958c09ceff15366ea4140e2009fc40c1958c00d350a4966ea4140473cd9cd0c1958c052cce6165fea41401eac5a2d0b1958c0d54ede115fea414083d08b240b1958c090b7014466ea4140cc852579091958c07e7a223e66ea4140",-96.39135786,35.83121337)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame so bbox centred on footprint bbox centre
_T=T
def T(u,v):
    x,y=_T(u,v); return [x+CX,y+CY]
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.45)
    # Stage 2: openings/bay rhythm (3 bays x 1 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(1):
            for i in range(3): s.win(F,(i+0.5)/3,1.15,0.55+fl*4.60,4.05+fl*4.60)
    for fl in range(1):
            for i in range(3): s.win(Bk,(i+0.5)/3,1.05,0.6+fl*4.60,4.00+fl*4.60)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    s.box(-4.5,4.5,-D2-5.5,-D2+1,0.25,0.5,mat='trim')  # porte-cochere slab
    for u,v in ((-4.2,-D2-5.2),(4.2,-D2-5.2)): s.box(u-0.55,u+0.55,v-0.55,v+0.55,0.5,3.9,mat='wall')
    s.roof_hip(-5.2,5.2,-D2-6.2,-D2+2.2,3.9,5.9,2.6)
    s.win(F,0.5,1.35,0.2,2.9,'door')
    for t in (0.3,0.7): s.win(F,t,1.25,1.0,3.1,'arch')
    s.band(-W2,W2,-D2,D2,4.25,4.6,mat='accent',off=0.09)
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.6m from nomination form/story count + photo proportion; Overture height 3.026495933532715 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
