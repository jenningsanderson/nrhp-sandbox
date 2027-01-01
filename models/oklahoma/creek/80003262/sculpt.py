#!/usr/bin/env python3
"""McClung House (80003262), 708 S. Main St., Sapulpa.
Evidence: 1909 two-story frame/clapboard McClung House, 31x58ft incl porches, sandstone foundation, Boston hip-and-ridge roof flared at eaves, gabled dormers three sides (curved-wall front dormer), full front entrance porch Ionic columns/balustrade, bay east, oriel west, three brick chimneys stone caps, double-hung sash.
MATCH: GERS 8bf153fd-5863-4374-b4c5-cdc87452c7f8 v4 score 28.2 dist 11.8m area 203.2m2 sources ['Microsoft ML Buildings']; identity_held: assumptive nearest 11.8m, score28.2; footprint squarer than 31x58ft plan. Anchor=footprint ring vertex-mean, never NRHP point [-96.11438399699995, 35.99071046900008].
Frame: ANG 0 (u=east width 15.1m, v=north depth 14.2m), front S. Bbox centre offset (1.43,1.42)m from anchor absorbed in W/D.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80003262"; NAME="McClung House"; GERS="8bf153fd-5863-4374-b4c5-cdc87452c7f8"
ANG=0.0; EAVE=6.4; TOTAL=9.2; W=15.1; D=14.2; CX=1.435; CY=1.416
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.6, 0.5, 0.42, 1]; TEXTURE="clapboard"
ANCHOR=(-96.11418648,35.99068774)
FOOTPRINTS=[{'gersId': '8bf153fd-5863-4374-b4c5-cdc87452c7f8', 'version': 4, 'outline': [[-96.1142502, 35.9906364], [-96.1140867, 35.99064], [-96.1140909, 35.9907647], [-96.1142544, 35.9907612], [-96.1142502, 35.9906364]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef2312e04f0758c0141d6e2ccdfe4140265a4d324d0758c0020ea14acdfe41405b11eb434d0758c00044b060d1fe414024dbaff14f0758c0a7125443d1fe4140ef2312e04f0758c0141d6e2ccdfe4140",-96.11418648,35.99068774)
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
    # Stage 2: openings/bay rhythm (4 bays x 2 floors front, documented rhythm; unseen elevations follow it)
    for fl in range(2):
            for i in range(4): s.win(F,(i+0.5)/4,1.15,0.55+fl*3.20,2.65+fl*3.20)
    for fl in range(2):
            for i in range(4): s.win(Bk,(i+0.5)/4,1.05,0.6+fl*3.20,2.60+fl*3.20)
    s.win(F,0.5,1.5,0.2,2.75,'door')
    # Stage 3: materials/refinement + identity features
    s.box(-W2+0.6,W2-0.6,-D2-2.2,-D2,0.45,0.75,mat='trim')  # front porch deck
    for u in (-W2+1.2,-2.5,0,2.5,W2-1.2): s.column(u,-D2-2.0,0.75,3.55,0.14)
    s.roof_hip(-W2+0.4,W2-0.4,-D2-2.4,-D2+0.2,3.55,4.35,2.2)
    s.dormer(0,-D2+1.2,'S',6.0,w=2.2,h=1.7,depth=1.8); s.dormer(-W2+1.2,0,'W',6.0,w=1.6,h=1.5); s.dormer(W2-1.2,0,'E',6.0,w=1.6,h=1.5)
    for u,v in ((-3,2),(0,-1),(3.5,2.5)): s.chimney(u,v,7.6,9.6,0.7)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; entry steps at central door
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
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form/story count + photo proportion; Overture height 3.8968851566314697 noted not adopted where it conflicts.",photo_credit="NRHP nomination Photos PDF (or substitute source where flagged)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
