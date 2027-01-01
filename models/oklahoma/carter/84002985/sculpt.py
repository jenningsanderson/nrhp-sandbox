#!/usr/bin/env python3
"""Dunbar School (84002985), 13 SE G St., Ardmore.
Evidence: Dunbar School: one-story red brick ~60x80 ft flat roof 2ft parapet plus 30x55 ft NE addition, bands of seven fixed nine-light windows, Tudor-arch main entry double doors, stepped parapet wings, masonry frieze/crest elements, rowlock watertable. Photos viewed.
MATCH: Two adjacent footprints 297+294m2 (split original+addition, combined 591m2 vs ~600m2 documented) sculpted together; primary GERS is first, second recorded in FOOTPRINTS. Identity_held merged/split. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 41.5m at -68.6deg, v depth 21.5m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84002985"; NAME='Dunbar School'; GERS="099251e8-348a-4f47-bdb2-ea36a2f75b4a"
ANG=-68.61; EAVE=4.4; TOTAL=5.2; W=41.54; D=21.54
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.12088116,34.16962374)
FOOTPRINTS=[{'gersId': '099251e8-348a-4f47-bdb2-ea36a2f75b4a', 'version': 4, 'outline': [[-97.120777, 34.1696866], [-97.1208474, 34.1698398], [-97.1210138, 34.1697875], [-97.1209434, 34.1696343], [-97.120777, 34.1696866]]}, {'gersId': '6f7e9821-22a7-40b6-b274-f919d6afda1a', 'version': 4, 'outline': [[-97.120904, 34.1695971], [-97.1209034, 34.169596], [-97.1209733, 34.1695735], [-97.1209018, 34.1694212], [-97.1207377, 34.169474], [-97.1208098, 34.1696274], [-97.120904, 34.1695971]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fa4674cfba4758c0e3c85e4ab8154140a0b3bbf6bb4758c09347814fbd1541405757aab0be4758c082e2c798bb154140b1ea6289bd4758c0d263a593b6154140fa4674cfba4758c0e3c85e4ab8154140",-97.12088116,34.16962374)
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
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        if abs(t-0.5)>0.08 or 1.3>3.5: s.win(F,t,1.15,1.3,3.5,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        s.win(Lf,t,1.0,1.3,3.5,'rect'); s.win(Rt,t,1.0,1.3,3.5,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,1.3,3.5,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,3.9,4.25,mat='trim',off=0.1)
    s.box(-1.1,1.1,D2-0.2,D2+0.15,4.4,5.3,mat='trim')
    s.win(F,0.62,1.7,0.15,3.0,'arch')
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
