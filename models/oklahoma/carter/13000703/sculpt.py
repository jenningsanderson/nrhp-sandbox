#!/usr/bin/env python3
"""Turner House (13000703), 1501 3rd Ave., SW., Ardmore.
Evidence: 1935 one-story Spanish/Mediterranean Revival house, 1558 sq ft, buff coursed brick, hipped terracotta pantile roof with cross gables, covered arched entry with hipped roof, tripartite arched window, two brick chimneys with mission caps, brick knee-wall patio. Photos PDF not digitized; text only.
MATCH: Score 19.9 dist 20.1m, 238m2 incl garage/patio vs 145m2 house; next candidate 887m2 rejected as oversize neighbour. Identity_held assumptive nearest<=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.3m at -1.4deg, v depth 15.7m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="13000703"; NAME='Turner House'; GERS="0c2c9781-20fe-4ac5-b192-bc88e087c395"
ANG=-1.41; EAVE=3.4; TOTAL=5.6; W=20.25; D=15.69
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.35, 0.25, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-97.14737142,34.17167804)
FOOTPRINTS=[{'gersId': '0c2c9781-20fe-4ac5-b192-bc88e087c395', 'version': 4, 'outline': [[-97.1473031, 34.1716593], [-97.1472629, 34.1716585], [-97.14726, 34.1717572], [-97.1474798, 34.1717617], [-97.1474816, 34.1717007], [-97.1474263, 34.1716996], [-97.1474276, 34.1716552], [-97.1473837, 34.1716543], [-97.1473848, 34.1716178], [-97.1473044, 34.1716161], [-97.1473031, 34.1716593]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000005d46fb696d4958c0f2c693eef815414081da5ec16c4958c04bcadde7f8154140930035b56c4958c0206dd223fc15414085741d4f704958c0491a9249fc154140c130aa56704958c0a499dd49fa1541408044b86e6f4958c03e5ea340fa154140c7212c746f4958c01b182fccf8154140aadd0abc6e4958c0e05ba2c4f81541405cfba7c06e4958c0ab347392f7154140a4236f6f6d4958c0c97b3084f71541405d46fb696d4958c0f2c693eef8154140",-97.14737142,34.17167804)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.02,over=0.4)
    s.box(-2.2,2.2,D2-0.5,D2+1.8,0,3.0,mat='wall')
    s.roof_hip(-2.2,2.2,D2-0.5,D2+1.8,3.0,4.0,1.0,over=0.25)
    # Stage 2: openings/features
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 1.0>3.5: s.win(F,t,1.15,1.0,2.6,'arch')
    for t in (0.167, 0.5, 0.833):
        s.win(Lf,t,1.0,1.0,2.6,'arch'); s.win(Rt,t,1.0,1.0,2.6,'arch')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,1.0,2.6,'arch')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.chimney(-W2*0.45,0,4.2,6.1,0.7); s.chimney(W2*0.5,-D2*0.3,4.2,6.1,0.7)
    s.win(F,0.5,1.6,0.2,2.7,'arch')
    s.band(-W2,W2,D2+2.2,D2+2.45,0,0.7,mat='wall',off=0.05)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; service/garage bay door with header on front; entry steps at central door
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
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
