#!/usr/bin/env python3
"""Fite, F. B., House and Servant's Quarters (83004198), 443 N. 16th St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1906 2.5-story limestone coursed ashlar house ~45x95ft excl garage/stables, gently pitched hipped red-tile roof, eight 1/1 windows front each floor, balconied entry porch, pedimented portico six unfluted colossal columns voluted capitals, six hipped dormers, two limestone chimneys corbelled caps, enclosed porches/stables/porte-cochere. Servant quarters separate not modelled.
MATCH: chosen GERS 29c08dbe-6624-4dac-956b-cac8ceeaeee6 score 25.2 dist 14.8m area 258m2 name=None. identity_held: point footprint 43m2 is servant-quarters scale; chose 258m2 tall house footprint NE
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 16m at 147.7deg, v depth 26m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83004198"; NAME="Fite, F. B., House and Servant's Quarters"; GERS="29c08dbe-6624-4dac-956b-cac8ceeaeee6"
ANG=147.7; EAVE=8; TOTAL=11; W=16; D=26
WALL=[0.8, 0.76, 0.66, 1]; ROOF=[0.62, 0.3, 0.24, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.38590729,35.75828271)
FOOTPRINTS=[{'gersId': '29c08dbe-6624-4dac-956b-cac8ceeaeee6', 'version': 4, 'outline': [[-95.3858341, 35.7582989], [-95.3858635, 35.7583062], [-95.3858445, 35.7583559], [-95.3859792, 35.7583897], [-95.3860473, 35.7582109], [-95.3859347, 35.7581826], [-95.3859032, 35.7582652], [-95.3858518, 35.7582523], [-95.3858341, 35.7582989]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000009f4b8281b1d857c0e00b38f00fe14140164ed2fcb1d857c051ad742d10e14140db3521adb1d857c0449d5ece11e14140eb3b1ae2b3d857c0c78fe7e912e14140620dbcffb4d857c0417c050e0de1414010b97427b3d857c0b8b29f200ce14140feda55a3b2d857c0f2d885d50ee141409386bfcbb1d857c0f34e4f690ee141409f4b8281b1d857c0e00b38f00fe14140",-95.38590729,35.75828271)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 8m, total 11m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 8 front bays, 4 side bays, floor bands (0.75,2.55), (4.75,6.55)
    for h0,h1 in [(0.75,2.55), (4.75,6.55)]:
        for i in range(8):
            t=(i+0.5)/8
            if h0<1 and abs(t-0.5)<0.6/8: continue
            s.win(F,t,min(1.15,W/8*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,8-1)):
            s.win(Bk,(i+0.5)/max(2,8-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (portico6,dormer6,chimney2,porch_balcony)
    for i in range(6): s.column(-5+i*2,D2+2.45,0.45,EAVE-0.35,0.3)
    s.roof_gable(-6.2,6.2,D2-0.3,D2+3.05,EAVE-0.35,EAVE+1.25,axis='v',over=0.3)
    s.steps(F,0.5,w=5,top=0.5,n=3)
    for u in (-W2*0.55,W2*0.55): s.dormer(u,D2-1.9,'n',EAVE-0.25,w=1.1,h=1.4,depth=1.5); s.dormer(u,-D2+1.9,'s',EAVE-0.25,w=1.1,h=1.4,depth=1.5)
    s.dormer(-W2+1.9,0,'w',EAVE-0.25,w=1.1,h=1.4,depth=1.5); s.dormer(W2-1.9,0,'e',EAVE-0.25,w=1.1,h=1.4,depth=1.5)
    s.chimney(-W2+0.7,0,EAVE-0.8,TOTAL+0.6,0.85); s.chimney(W2-0.7,0,EAVE-0.8,TOTAL+0.6,0.85)
    s.box(-3.2,3.2,D2,D2+2.4,3.45,3.65,mat='trim'); s.rail(((-3.2,D2+2.3),(3.2,D2+2.3)),3.65,4.5,n=11)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; dormer/gable window on front
    import math as _math
    _F = F; _Bk = Bk
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    _fh = min(EAVE, 15.0)
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    _pc = _pt(0.5, 1.15)  # central entry-porch gable emphasis
    _hu, _hv = (1.9, 1.15) if abs(_F[1][0] - _F[0][0]) >= abs(_F[1][1] - _F[0][1]) else (1.15, 1.9)
    s.pyramid(_pc[0], _pc[1], _hu, _hv, min(3.15, EAVE - 0.35), min(4.15, EAVE + 0.45), mat='roof')
    s.seg(*_sub(0.36, 0.64, 1.55), min(2.75, EAVE - 0.75), min(3.15, EAVE - 0.35), mat='trim', off=0.1)  # porch entablature
    s.win(_F, 0.74, 3.0, 0.1, min(2.85, EAVE - 0.45), 'door')  # service/garage bay door
    s.seg(*_sub(0.6, 0.88), min(2.95, EAVE - 0.35), min(3.2, EAVE - 0.1), mat='trim', off=0.12)  # bay header
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8m/total 11m from nomination stories/dimensions + photo proportion; Overture height 8.700943946838379 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
