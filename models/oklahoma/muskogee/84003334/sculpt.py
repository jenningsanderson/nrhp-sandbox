#!/usr/bin/env python3
"""Trumbo, A. C., House (84003334), 1321 W. Broadway St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 2.5-story stucco house ~60x100ft low hipped roof cross gable front, two-story NW turret conical roof three 1/1 windows/floor, facade setbacks, canopied entry porch, enclosed rear porch, dormers rear/west, two brick chimneys, floriated stained-glass arched centerpiece, blind arcade east wing.
MATCH: chosen GERS 7aef5b08-a93a-4b0a-9546-d84ab2b20774 score 30.2 dist 9.8m area 361m2 name=None. identity_held: nearest 9.8m assumptive
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 20m at 173.1deg, v depth 30m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003334"; NAME='Trumbo, A. C., House'; GERS="7aef5b08-a93a-4b0a-9546-d84ab2b20774"
ANG=173.1; EAVE=8; TOTAL=11; W=20; D=30
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stucco"
ANCHOR=(-95.38408000,35.75398407)
FOOTPRINTS=[{'gersId': '7aef5b08-a93a-4b0a-9546-d84ab2b20774', 'version': 4, 'outline': [[-95.3841093, 35.7539314], [-95.3841293, 35.7538873], [-95.38403, 35.7538576], [-95.3839961, 35.7539324], [-95.3840032, 35.7539345], [-95.3839441, 35.7540649], [-95.3840386, 35.7540931], [-95.3840482, 35.754072], [-95.3841427, 35.7541002], [-95.3841893, 35.7539975], [-95.3841562, 35.7539876], [-95.384173, 35.7539504], [-95.3841093, 35.7539314]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000ba652c3f95d857c0b836f9d280e04140dd3b0f9395d857c0542f09617fe04140b4ab90f293d857c0a8ebe4677ee04140a9d2606493d857c088b25cdb80e04140cc63288293d857c0be69faec80e041407f3f468a92d857c0e047da3285e04140b4d9a21694d857c0d351691f86e041409cc5e63e94d857c0276a696e85e04140d15f43cb95d857c01b74f85a86e0414048beb78e96d857c004e275fd82e0414090e3e20396d857c076cb69aa82e0414066c0594a96d857c02f675b7281e04140ba652c3f95d857c0b836f9d280e04140",-95.38408000,35.75398407)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 8m, total 11m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 5 front bays, 5 side bays, floor bands (0.75,2.55), (4.75,6.55)
    for h0,h1 in [(0.75,2.55), (4.75,6.55)]:
        for i in range(5):
            t=(i+0.5)/5
            if h0<1 and abs(t-0.5)<0.6/5: continue
            s.win(F,t,min(1.15,W/5*0.52),h0,h1)
        for i in range(5):
            t=(i+0.5)/5; s.win(Lf,t,min(1.05,D/5*0.5),h0,h1); s.win(Rt,t,min(1.05,D/5*0.5),h0,h1)
        for i in range(max(2,5-1)):
            s.win(Bk,(i+0.5)/max(2,5-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (turret,canopy,dormer,chimney2)
    s.cyl(-W2+0.55,D2-0.55,2.05,0,7.35,mat='wall',seg=12); s.cone(-W2+0.55,D2-0.55,2.4,7.35,10.05,seg=12)
    s.box(-2.5,2.5,D2,D2+1.65,3.15,3.42,mat='accent')
    s.dormer(0,D2-1.7,'n',EAVE-0.25,w=1.15,h=1.45,depth=1.5)
    s.chimney(-W2+0.7,0,EAVE-0.8,TOTAL+0.6,0.85); s.chimney(W2-0.7,0,EAVE-0.8,TOTAL+0.6,0.85)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; dormer/gable window on front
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
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8m/total 11m from nomination stories/dimensions + photo proportion; Overture height 4.527154922485352 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
