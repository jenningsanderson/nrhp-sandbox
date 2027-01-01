#!/usr/bin/env python3
"""Ardmore Carnegie Library (00000620), 511 Stanley SW., Ardmore.
Evidence: 1905 Carnegie library cut to one story 1926: brown cast-stone, ~60x54 ft, flat parapeted roof, Craftsman pent over windows, four Ionic columns supporting entablature portico on north front, tripartite 1/1 window bays, 1941 south addition in matching stone. Photos viewed.
MATCH: Score 33.6 dist 6.4m margin 28.2; 405m2 vs 60x54ft (300m2) plus 1941 addition; nearest defensible, identity_held (score<34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 26.5m at -89.3deg, v depth 18.2m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000620"; NAME='Ardmore Carnegie Library'; GERS="8ab0b683-b993-4748-b165-93ccdeb196bf"
ANG=-89.34; EAVE=4.6; TOTAL=5.4; W=26.49; D=18.19
WALL=[0.6, 0.5, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stone"
ANCHOR=(-97.13564188,34.17067532)
FOOTPRINTS=[{'gersId': '8ab0b683-b993-4748-b165-93ccdeb196bf', 'version': 2, 'outline': [[-97.1356836, 34.1707591], [-97.1357452, 34.1707585], [-97.1357431, 34.1706076], [-97.1356958, 34.170608], [-97.1356948, 34.1705393], [-97.1355768, 34.1705404], [-97.1355777, 34.1706036], [-97.1355456, 34.1706039], [-97.1355478, 34.1707626], [-97.1356041, 34.1707621], [-97.1356043, 34.1707798], [-97.1356838, 34.170779], [-97.1356836, 34.1707591]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a026440aaf4858c048ff266fdb154140b2a5a20cb04858c0cb811e6adb15414017cad303b04858c07a394778d615414017cd6f3daf4858c0ce37a27bd61541402f0f3e39af4858c06417563bd41541402a86504aad4858c0c9529044d415414048e4164ead4858c0394ab956d615414078c773c7ac4858c0f8883d59d6154140dd02aed0ac4858c0a230838cdb15414006add1bcad4858c0b9725188db1541409b6ca8bdad4858c0a1e8cb1cdc15414035e61a0baf4858c0fbeb1516dc154140a026440aaf4858c048ff266fdb154140",-97.13564188,34.17067532)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL,mat='roof')
    s.band(-W2,W2,-D2,D2,EAVE-0.25,EAVE+0.25,mat='wall',off=0.09)
    # Stage 2: openings/features
    for t in (0.167, 0.5, 0.833):
        if abs(t-0.5)>0.08 or 1.2>3.5: s.win(F,t,1.15,1.2,3.6,'rect')
    for t in (0.167, 0.5, 0.833):
        s.win(Lf,t,1.0,1.2,3.6,'rect'); s.win(Rt,t,1.0,1.2,3.6,'rect')
    for t in (0.25, 0.75): s.win(Bk,t,1.0,1.2,3.6,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-3.6,-1.2,1.2,3.6): s.column(u,D2+1.6,0.4,4.2,0.28)
    s.box(-4.6,4.6,D2+0.6,D2+2.1,4.2,4.65,mat='trim')
    s.band(-W2,W2,-D2,D2,3.85,4.05,mat='roof',off=0.35)
    s.steps(F,0.5,w=3.0,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.4m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
