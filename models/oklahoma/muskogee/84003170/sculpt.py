#!/usr/bin/env python3
"""Murphy, George A., House (84003170), 1321 W. Okmulgee St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). Three-story light-stucco house ~45x50ft red-tile hipped roof, one-story 15x60ft porch across front, SW/east porches, NW carport, front hipped dormer, central stucco chimney, large fixed windows sidelights flanking door, blind/open arcades west.
MATCH: chosen GERS 9914fdc0-ca6b-490b-81a1-497761768376 score 27.9 dist 12.1m area 208m2 name=None. identity_held: nearest 12.1m, area208 matches 45x50ft exactly
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 13.1m at 67.6deg, v depth 15.9m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003170"; NAME='Murphy, George A., House'; GERS="9914fdc0-ca6b-490b-81a1-497761768376"
ANG=67.6; EAVE=9; TOTAL=12; W=13.1; D=15.9
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.62, 0.3, 0.24, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stucco"
ANCHOR=(-95.38499340,35.75314890)
FOOTPRINTS=[{'gersId': '9914fdc0-ca6b-490b-81a1-497761768376', 'version': 4, 'outline': [[-95.3848843, 35.7531763], [-95.3850472, 35.7532306], [-95.3851025, 35.7531215], [-95.3849396, 35.7530672], [-95.3848843, 35.7531763]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009b4fc2f1a1d857c0a74fbc1468e04140a6da029da4d857c059ac3cdc69e04140e7c6f484a5d857c00d350a4966e04140dc3bb4d9a2d857c05bd8898164e041409b4fc2f1a1d857c0a74fbc1468e04140",-95.38499340,35.75314890)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (3 floor(s), eave 9m, total 12m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 4 front bays, 4 side bays, floor bands (0.75,2.55), (3.75,5.55), (6.75,8.55)
    for h0,h1 in [(0.75,2.55), (3.75,5.55), (6.75,8.55)]:
        for i in range(4):
            t=(i+0.5)/4
            if h0<1 and abs(t-0.5)<0.6/4: continue
            s.win(F,t,min(1.15,W/4*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,4-1)):
            s.win(Bk,(i+0.5)/max(2,4-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_full,dormer,chimney1)
    s.box(-W2,W2,D2,D2+2.2,0,0.28,mat='trim'); s.roof_shed_v(-W2-0.2,W2+0.2,D2-0.2,D2+2.5,3.25,2.75,over=0.2)
    for i in range(5): s.column(-W2+0.4+i*(W-0.8)/4,D2+2.0,0.28,2.8,0.13)
    s.rail(((-W2+0.2,D2+2.05),(W2-0.2,D2+2.05)),0.35,1.05,n=13)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    s.dormer(0,D2-1.7,'n',EAVE-0.25,w=1.15,h=1.45,depth=1.5)
    s.chimney(W2-0.7,0,EAVE-0.6,TOTAL+0.55,0.75)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; dormer/gable window on front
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
    s.win(_F, 0.5, 0.95, max(1.8, EAVE - 1.35), max(2.9, EAVE - 0.2), 'rect')  # dormer/gable window on front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m/total 12m from nomination stories/dimensions + photo proportion; Overture height 6.349788188934326 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
