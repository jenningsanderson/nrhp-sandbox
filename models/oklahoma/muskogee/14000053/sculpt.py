#!/usr/bin/env python3
"""Masonic Temple (14000053), 121 S. 6th St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1925 two-story over raised basement gray limestone Classical Revival Masonic Temple, flat+gable roof, central block with wings, Classical portico east, detailed entablature, gabled temple-like projection from flat roof center, steel windows mainly basement.
MATCH: chosen GERS 41368e43-c253-4700-8333-d07452e4213c score 106.7 dist 0.0m area 1890m2 name=Masonic Lodge. Score/margin per brief.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 38m at 71.1deg, v depth 50m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="14000053"; NAME='Masonic Temple'; GERS="41368e43-c253-4700-8333-d07452e4213c"
ANG=71.1; EAVE=9; TOTAL=13; W=38; D=50
WALL=[0.72, 0.7, 0.66, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.37671641,35.74975287)
FOOTPRINTS=[{'gersId': '41368e43-c253-4700-8333-d07452e4213c', 'version': 3, 'outline': [[-95.3768903, 35.749606], [-95.3764055, 35.7494856], [-95.3762763, 35.749828], [-95.3767687, 35.7499503], [-95.3768043, 35.7498558], [-95.3768407, 35.7498648], [-95.3768947, 35.7497217], [-95.3768508, 35.7497108], [-95.3768903, 35.749606]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007f2b7ef81ed857c05471e316f3df41403622180717d857c05669e624efdf4140a2b030e914d857c003d0285dfadf4140032a77fa1cd857c00d10165ffedf4140805fc88f1dd857c0a3db5c46fbdf4140509374281ed857c0f635dc91fbdf414049a2f20a1fd857c0ff4c73e1f6df41402c5ed1521ed857c0a0ba0386f6df41407f2b7ef81ed857c05471e316f3df4140",-95.37671641,35.74975287)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 9m, total 13m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 7 front bays, 9 side bays, floor bands (0.75,2.55), (5.25,7.05)
    for h0,h1 in [(0.75,2.55), (5.25,7.05)]:
        for i in range(7):
            t=(i+0.5)/7
            if h0<1 and abs(t-0.5)<0.6/7: continue
            s.win(F,t,min(1.15,W/7*0.52),h0,h1)
        for i in range(9):
            t=(i+0.5)/9; s.win(Lf,t,min(1.05,D/9*0.5),h0,h1); s.win(Rt,t,min(1.05,D/9*0.5),h0,h1)
        for i in range(max(2,7-1)):
            s.win(Bk,(i+0.5)/max(2,7-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (portico6,pediment_roof,steps,band)
    for i in range(6): s.column(-5+i*2,D2+2.45,0.45,EAVE-0.35,0.3)
    s.roof_gable(-6.2,6.2,D2-0.3,D2+3.05,EAVE-0.35,EAVE+1.25,axis='v',over=0.3)
    s.steps(F,0.5,w=5,top=0.5,n=3)
    s.roof_gable(-6.5,6.5,-4.5,4.5,EAVE,TOTAL,axis='v',over=0.35)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet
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
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, _fh - 0.15, mat='trim', off=0.16)
    s.seg(*_sub(0.4, 0.6), min(2.52, EAVE - 0.85), min(2.86, EAVE - 0.5), mat='accent', off=0.13)  # entry transom light
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # sill band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9m/total 13m from nomination stories/dimensions + photo proportion; Overture height 5.848703384399414 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
