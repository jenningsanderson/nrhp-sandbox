#!/usr/bin/env python3
"""First Methodist Episcopal Church (14000052), 518 E. Houston St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). Two-and-half-story brick Classical Revival church, full-height eight-column portico, cross-gabled roof, limestone window/door crowns, octagonal cupola, bay window, 50+ stained-glass windows, terra-cotta roof replaced composition. Now Trinity UMC.
MATCH: chosen GERS 0b15bd6a-965f-44a3-8adc-f52508762c05 score 15.1 dist 81.8m area 1513m2 name=Trinity United Methodist Church. identity_held: NRHP point 82m north; named Trinity United Methodist Church footprint, text confirms later name; complex footprint capped
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 30m at 28.6deg, v depth 42m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="14000052"; NAME='First Methodist Episcopal Church'; GERS="0b15bd6a-965f-44a3-8adc-f52508762c05"
ANG=28.6; EAVE=8.5; TOTAL=13.5; W=30; D=42
WALL=[0.5, 0.27, 0.22, 1]; ROOF=[0.42, 0.36, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.35879398,35.75285244)
FOOTPRINTS=[{'gersId': '0b15bd6a-965f-44a3-8adc-f52508762c05', 'version': 1, 'outline': [[-95.3584318, 35.752872], [-95.3586654, 35.7529291], [-95.3586846, 35.7528775], [-95.3587293, 35.7528884], [-95.3586838, 35.7530107], [-95.3588872, 35.7530604], [-95.3589018, 35.7530211], [-95.3589719, 35.7530382], [-95.3589966, 35.7529719], [-95.3589288, 35.7529553], [-95.3590238, 35.7526999], [-95.3589168, 35.7526737], [-95.358893, 35.7527377], [-95.3588101, 35.7527174], [-95.3587639, 35.7528418], [-95.3586975, 35.7528255], [-95.3587665, 35.7526395], [-95.3585388, 35.7525838], [-95.3584318, 35.752872]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000002cb6ee8bf0d657c07d09151c5ee041403ccdb85ff4d657c0765a12fb5fe041400ca540b0f4d657c07632384a5ee041407ce7bc6bf5d657c0d6c4a7a55ee04140b8a6e5acf4d657c0df0495a762e04140febc0402f8d657c0d3f47e4864e041406f5e413ff8d657c056d9d2fe62e04140b6ab4665f9d657c0c1d1448e63e041400318e0ccf9d657c04ba71a6261e04140ec6580b0f8d657c0c96cdad660e0414015dff53efad657c0eb19677858e041400a7f2b7ef8d657c098079f9c57e04140da70581af8d657c0aefb7db559e041405e3ea3bef6d657c0a910340b59e04140115fdcfcf5d657c0e807bf1e5de041400cea5be6f4d657c0240c03965ce04140a019c407f6d657c0c216bb7d56e041403716b94cf2d657c0ec3f7caa54e041402cb6ee8bf0d657c07d09151c5ee04140",-95.35879398,35.75285244)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 8.5m, total 13.5m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.38); s.roof_gable(-W2,W2,-D2*0.72,D2*0.72,EAVE+0.12,TOTAL-0.55,axis='u',over=0.32)
    # Stage 2: openings — 5 front bays, 6 side bays, floor bands (0.75,2.55), (5.0,6.8)
    for h0,h1 in [(0.75,2.55), (5.0,6.8)]:
        for i in range(5):
            t=(i+0.5)/5
            if h0<1 and abs(t-0.5)<0.6/5: continue
            s.win(F,t,min(1.15,W/5*0.52),h0,h1)
        for i in range(6):
            t=(i+0.5)/6; s.win(Lf,t,min(1.05,D/6*0.5),h0,h1); s.win(Rt,t,min(1.05,D/6*0.5),h0,h1)
        for i in range(max(2,5-1)):
            s.win(Bk,(i+0.5)/max(2,5-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (portico8,cupola,steps)
    for i in range(8): s.column(-W2+1+i*(W-2)/7,D2+2.5,0.45,EAVE+0.65,0.3)
    s.roof_gable(-W2-0.25,W2+0.25,D2-0.3,D2+3.1,EAVE+0.65,TOTAL-0.7,axis='v',over=0.3)
    s.steps(F,0.5,w=5,top=0.5,n=3)
    s.cyl(0,0,1.65,TOTAL-1.15,TOTAL+0.75,mat='trim',seg=8); s.cone(0,0,1.95,TOTAL+0.75,TOTAL+2.25,seg=8)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 13.5m from nomination stories/dimensions + photo proportion; Overture height None not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
