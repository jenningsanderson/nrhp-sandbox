#!/usr/bin/env python3
"""Foreman, Grant, House (73001565), 1419 W. Okmulgee St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1898 comfortable frame house, later fireplace/attic finished, minor exterior changes; photo shows one-story white frame cottage, cross-gable/hipped roof forms, front porch, tall narrow windows, trellis. Photos viewed.
MATCH: chosen GERS df79333f-7dcf-4470-a5af-9cb5c6b760b9 score 19.3 dist 20.7m area 332m2 name=None. identity_held: nearest 64m2 is outbuilding-sized; chose 332m2 house footprint 20.7m south, assumptive
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 19.9m at 63.7deg, v depth 23.2m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="73001565"; NAME='Foreman, Grant, House'; GERS="df79333f-7dcf-4470-a5af-9cb5c6b760b9"
ANG=63.7; EAVE=3.4; TOTAL=5.6; W=19.9; D=23.2
WALL=[0.88, 0.85, 0.76, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="wood"
ANCHOR=(-95.38663195,35.75320453)
FOOTPRINTS=[{'gersId': 'df79333f-7dcf-4470-a5af-9cb5c6b760b9', 'version': 4, 'outline': [[-95.3865445, 35.7531941], [-95.3865611, 35.753199], [-95.3865342, 35.7532584], [-95.3866051, 35.7532796], [-95.3866068, 35.7532757], [-95.38675, 35.7533184], [-95.3867998, 35.7532082], [-95.3866982, 35.7531779], [-95.3867187, 35.7531327], [-95.3866133, 35.7531014], [-95.3865877, 35.753158], [-95.386564, 35.753151], [-95.3865445, 35.7531941]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b77c2425bdd857c024850daa68e04140f899c46abdd857c0a13028d368e0414046f2f0f9bcd857c0f9b770c56ae04140e03d5123bed857c03a5f47776be04140519a722abed857c08e2f90566be04140986e1283c0d857c0cebcc1bc6ce041405cc6f253c1d857c01e0a552069e04140039bcea9bfd857c0f448282268e041401b50caffbfd857c02b06fea666e04140b6ecb545bed857c031c96da065e041404c2256dabdd857c0425c397b67e04140e773ee76bdd857c090f9804067e04140b77c2425bdd857c024850daa68e04140",-95.38663195,35.75320453)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 3.4m, total 5.6m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.38)
    # Stage 2: openings — 5 front bays, 4 side bays, floor bands (0.95,2.75)
    for h0,h1 in [(0.95,2.75)]:
        for i in range(5):
            t=(i+0.5)/5
            if h0<1 and abs(t-0.5)<0.6/5: continue
            s.win(F,t,min(1.15,W/5*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,5-1)):
            s.win(Bk,(i+0.5)/max(2,5-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_full,chimney1)
    s.box(-W2,W2,D2,D2+2.2,0,0.28,mat='trim'); s.roof_shed_v(-W2-0.2,W2+0.2,D2-0.2,D2+2.5,3.25,2.75,over=0.2)
    for i in range(5): s.column(-W2+0.4+i*(W-0.8)/4,D2+2.0,0.28,2.8,0.13)
    s.rail(((-W2+0.2,D2+2.05),(W2-0.2,D2+2.05)),0.35,1.05,n=13)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    s.chimney(W2-0.7,0,EAVE-0.6,TOTAL+0.55,0.75)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns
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
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination stories/dimensions + photo proportion; Overture height 4.810035228729248 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
