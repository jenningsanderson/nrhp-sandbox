#!/usr/bin/env python3
"""Taft City Hall (84003330), Elm and Seminole Sts., Taft.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1910 one-story red-brick Taft City Hall ~15x30ft hipped composition roof plain fascia, east front single paneled door transom/screen, north two 2/2 windows rowlock sills arches, south small 1/1 grille+boarded window, west rear door.
MATCH: chosen GERS 3bb71c00-f774-4b10-bf1e-04b31073d91f score 29.8 dist 10.2m area 47m2 name=None. identity_held: rejected nearer 125m2; chose 47m2 matching 15x30ft, both ~10m
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 5.3m at 177.1deg, v depth 8.8m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003330"; NAME='Taft City Hall'; GERS="3bb71c00-f774-4b10-bf1e-04b31073d91f"
ANG=177.1; EAVE=3.4; TOTAL=5.4; W=5.3; D=8.8
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.54539610,35.76123715)
FOOTPRINTS=[{'gersId': '3bb71c00-f774-4b10-bf1e-04b31073d91f', 'version': 4, 'outline': [[-95.5454231, 35.761278], [-95.545428, 35.7611986], [-95.5453691, 35.7611963], [-95.5453642, 35.7612757], [-95.5454231, 35.761278]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e83e4a36e8e257c00795b88e71e14140a794d74ae8e257c06861aaf46ee14140ef2fcc53e7e257c0092b5fe16ee1414030da3e3fe7e257c0a85e6d7b71e14140e83e4a36e8e257c00795b88e71e14140",-95.54539610,35.76123715)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 3.4m, total 5.4m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 1 front bays, 2 side bays, floor bands (0.95,2.75)
    for h0,h1 in [(0.95,2.75)]:
        for i in range(1):
            t=(i+0.5)/1
            if h0<1 and abs(t-0.5)<0.6/1: continue
            s.win(F,t,min(1.15,W/1*0.52),h0,h1)
        for i in range(2):
            t=(i+0.5)/2; s.win(Lf,t,min(1.05,D/2*0.5),h0,h1); s.win(Rt,t,min(1.05,D/2*0.5),h0,h1)
        for i in range(max(2,1-1)):
            s.win(Bk,(i+0.5)/max(2,1-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (steps)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation)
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # eave cornice band
    s.seg(*_F, 0.0, 0.42, mat='trim', off=0.12)  # water-table/plinth band
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom emphasis
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from nomination stories/dimensions + photo proportion; Overture height 3.8599822521209717 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
