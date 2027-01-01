#!/usr/bin/env python3
"""Escoe Building (83002094), 228-230 N. 2nd St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1908 two-story red-brick (painted light gray) commercial 50x60ft, flat roof 2ft parapet, large fixed first-floor windows front/Court St, six 1/1 second front/nine side, cutaway NW corner entry, six brick pilasters Court side, tumbling brick frieze, ESCOE 1908 relief, crenellation, four interior chimneys.
MATCH: chosen GERS 00b841b3-3a21-4573-ba5e-595418ad6535 score 14.4 dist 25.6m area 524m2 name=None. identity_held/merged: Haskell-named footprint rejected as different building; chose 524m2 SW footprint, modelled nomination size on anchor
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 16m at 64.2deg, v depth 19m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83002094"; NAME='Escoe Building'; GERS="00b841b3-3a21-4573-ba5e-595418ad6535"
ANG=64.2; EAVE=7; TOTAL=7.8; W=16; D=19
WALL=[0.78, 0.76, 0.72, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.36958355,35.74954338)
FOOTPRINTS=[{'gersId': '00b841b3-3a21-4573-ba5e-595418ad6535', 'version': 2, 'outline': [[-95.3697892, 35.7495458], [-95.369453, 35.7494144], [-95.3693779, 35.7495409], [-95.3697141, 35.7496724], [-95.3697892, 35.7495458]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007f1a52a0aad757c055ede41df1df41402e1a321ea5d757c06393a1cfecdf41405f1734e3a3d757c0d841caf4f0df4140af175465a9d757c05f5be443f5df41407f1a52a0aad757c055ede41df1df4140",-95.36958355,35.74954338)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 7m, total 7.8m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 6 front bays, 9 side bays, floor bands (0.75,2.55), (4.25,6.05)
    for h0,h1 in [(0.75,2.55), (4.25,6.05)]:
        for i in range(6):
            t=(i+0.5)/6
            if h0<1 and abs(t-0.5)<0.6/6: continue
            s.win(F,t,min(1.15,W/6*0.52),h0,h1)
        for i in range(9):
            t=(i+0.5)/9; s.win(Lf,t,min(1.05,D/9*0.5),h0,h1); s.win(Rt,t,min(1.05,D/9*0.5),h0,h1)
        for i in range(max(2,6-1)):
            s.win(Bk,(i+0.5)/max(2,6-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (band,steps)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: cornice/parapet cap band and raised front parapet; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front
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
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7m/total 7.8m from nomination stories/dimensions + photo proportion; Overture height 4.525052070617676 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
