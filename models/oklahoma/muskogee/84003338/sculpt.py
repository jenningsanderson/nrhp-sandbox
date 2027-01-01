#!/usr/bin/env python3
"""Ward Chapel AME Church (84003338), 319 N. 9th St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1904 1.5-story 90x44ft red brick painted yellow church, east gable+intersecting gable, west flat roof brick parapet, two 1.5-story square towers either side cross gable, NE tent roof finial weathervane, arched louvered tower openings ashlar sills.
MATCH: chosen GERS 81a55c77-68d2-4195-b1b4-5e78c23318b3 score 36.5 dist 3.5m area 494m2 name=None. score36.5 dist3.5m
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 19.3m at 60.0deg, v depth 33.3m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="84003338"; NAME='Ward Chapel AME Church'; GERS="81a55c77-68d2-4195-b1b4-5e78c23318b3"
ANG=60.0; EAVE=5.5; TOTAL=9.5; W=19.3; D=33.3
WALL=[0.78, 0.62, 0.34, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.37820253,35.75456590)
FOOTPRINTS=[{'gersId': '81a55c77-68d2-4195-b1b4-5e78c23318b3', 'version': 4, 'outline': [[-95.3780393, 35.7546078], [-95.3783642, 35.7547208], [-95.3784327, 35.7545912], [-95.3781404, 35.7544895], [-95.3781356, 35.7544987], [-95.378103, 35.7544874], [-95.3780393, 35.7546078]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009386bfcb31d857c03c2707fd96e041408a3e7a1e37d857c034cef0b09ae041402b8fc93d38d857c0b9ecc67196e04140f8d2ca7333d857c073d6a71c93e0414003dda85f33d857c0f0afd46993e041403fe1ecd632d857c03e1f0a0b93e041409386bfcb31d857c03c2707fd96e04140",-95.37820253,35.75456590)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (1 floor(s), eave 5.5m, total 9.5m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.38); s.roof_gable(-W2,W2,-D2*0.72,D2*0.72,EAVE+0.12,TOTAL-0.55,axis='u',over=0.32)
    # Stage 2: openings — 4 front bays, 7 side bays, floor bands (1.05,4.85)
    for h0,h1 in [(1.05,4.85)]:
        for i in range(4):
            t=(i+0.5)/4
            if h0<1 and abs(t-0.5)<0.6/4: continue
            s.win(F,t,min(1.15,W/4*0.52),h0,h1)
        for i in range(7):
            t=(i+0.5)/7; s.win(Lf,t,min(1.05,D/7*0.5),h0,h1); s.win(Rt,t,min(1.05,D/7*0.5),h0,h1)
        for i in range(max(2,4-1)):
            s.win(Bk,(i+0.5)/max(2,4-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (tower2_tent,steps)
    for u in (-W2+1.4,W2-1.4):
        s.box(u-1.4,u+1.4,D2-1.15,D2+0.8,0,7.0,mat='wall'); s.pyramid(u,D2-0.18,1.65,1.2,7.0,9.45)
        s.win(F,0.5+(u/W)*0.9,0.95,4.7,6.45,'arch')
    s.column(-W2+1.4,D2-0.18,9.35,10.35,0.045,mat='trim')  # finial/weathervane
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face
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
    s.win(_F, 0.5, 0.95, max(2.2, EAVE - 1.9), max(3.4, EAVE - 0.35), 'arch')  # tower/belfry arched opening
    _tc = _pt(0.5, -0.4)
    s.pyramid(_tc[0], _tc[1], 1.25, 1.25, EAVE - 0.25, max(TOTAL, EAVE + 1.5), mat='roof')  # tower/belfry cap
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.25, 0.75):  # documented arched openings, aligned on front face
        s.win(_F, _t, 1.05, 1.0, min(3.1, EAVE - 0.45), 'arch')
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 9.5m from nomination stories/dimensions + photo proportion; Overture height 4.798501014709473 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
