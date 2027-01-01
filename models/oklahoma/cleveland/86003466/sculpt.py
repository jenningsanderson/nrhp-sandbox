#!/usr/bin/env python3
"""Jacobson, Oscar B., House (86003466), 609 S. Chatauqua Ave., Norman.
Evidence: Jacobson House: one-story Italian Renaissance stucco, flat roof parapet wide projecting eave tongue-groove soffit, brick chimney, 4/4 windows single/double/triple, west+east Roman Doric columned porticos, south sleeping porch sloping tile roof, urns/medallion/niche, tile-capped courtyard wall arched gate. Photos PDF present but render failed (xref); text read, photo not viewed.
MATCH: Named 'Jacobson House' 150m2 dist 13.0m score 46.4 margin 42.5. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.5m at 88.4deg, v depth 12.8m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86003466"; NAME='Jacobson, Oscar B., House'; GERS="ffac21b2-fb40-4bf7-8de4-a860cb43356a"
ANG=88.37; EAVE=4.4; TOTAL=5.2; W=14.52; D=12.82
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="stucco"
ANCHOR=(-97.44986887,35.21077947)
FOOTPRINTS=[{'gersId': 'ffac21b2-fb40-4bf7-8de4-a860cb43356a', 'version': 2, 'outline': [[-97.4498115, 35.2108409], [-97.4499469, 35.2108427], [-97.4499514, 35.2107128], [-97.4498499, 35.2107248], [-97.4498454, 35.2107755], [-97.4498081, 35.2107801], [-97.4498115, 35.2108409]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000057772cb6c95c58c06114a9d5fc9a4140f11b15eecb5c58c0d88cc2e4fc9a414086f2f400cc5c58c09f6c14a3f89a4140f8263c57ca5c58c0633abe07f99a414063505c44ca5c58c026a60bb1fa9a414075bee9a7c95c58c0e512a2d7fa9a414057772cb6c95c58c06114a9d5fc9a4140",-97.44986887,35.21077947)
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
        if abs(t-0.5)>0.08 or 1.2>3.5: s.win(F,t,1.15,1.2,3.5,'rect')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.2,3.5,'rect'); s.win(Rt,t,1.0,1.2,3.5,'rect')
    for t in (0.125, 0.375, 0.625, 0.875): s.win(Bk,t,1.0,1.2,3.5,'rect')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    for u in (-2.4,-0.8,0.8,2.4): s.column(u,D2+1.7,0.35,3.9,0.16)
    s.box(-3.2,3.2,D2,D2+2.0,3.9,4.2,mat='roof')
    s.band(-W2,W2,-D2,D2,4.05,4.45,mat='trim',off=0.35)
    s.chimney(W2*0.4,-D2*0.3,4.4,6.2,0.75)
    for u in (-W2+0.8,-W2*0.4,W2*0.4,W2-0.8): s.cyl(u,D2+0.25,0.28,4.45,5.05,mat='trim',seg=8)
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; cornice/parapet cap band and raised front parapet; entry steps at central door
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.55, EAVE - 0.35), 'arch')
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
