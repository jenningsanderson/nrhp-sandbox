#!/usr/bin/env python3
"""Surety Building (86002156), 117 N. Third, Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1910 eight-story red-brick/marble/glazed terra-cotta Surety Building ~55x120ft flat roof, marble first-floor base north/east large display windows canopied entries terra-cotta foliage/gargoyles, ornate second-floor cornice, paired 1/1 windows floors2-8 (east three bands, north seven), elaborate eighth lintels/keys, rear ribbon windows/fire escape.
MATCH: chosen GERS 6c264da1-c902-4f24-96e1-f770d94dd44e score 34.7 dist 5.3m area 478m2 name=Surity Apartments. score34.7 dist5.3m named Surity Apartments
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 20m at 155.9deg, v depth 36m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="86002156"; NAME='Surety Building'; GERS="6c264da1-c902-4f24-96e1-f770d94dd44e"
ANG=155.9; EAVE=25; TOTAL=26.5; W=20; D=36
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.37141176,35.74929370)
FOOTPRINTS=[{'gersId': '6c264da1-c902-4f24-96e1-f770d94dd44e', 'version': 1, 'outline': [[-95.3712261, 35.7493918], [-95.3713826, 35.7494496], [-95.371427, 35.7493706], [-95.3713905, 35.7493571], [-95.3714544, 35.7492431], [-95.3714907, 35.7492565], [-95.3715396, 35.7491693], [-95.3713832, 35.7491116], [-95.3712261, 35.7493918]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fcba1d2bc2d757c0fe710c12ecdf41406c5386bbc4d757c00900e9f6eddf41407d76c075c5d757c0bdca3560ebdf4140e3e2a8dcc4d757c040c3f6eeeadf414024fdace8c5d757c078a0a932e7df414029d1ed80c6d757c060e811a3e7df4140d0ca074ec7d757c0675595c7e4df41402a920abec4d757c0f1868fe3e2df4140fcba1d2bc2d757c0fe710c12ecdf4140",-95.37141176,35.74929370)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (8 floor(s), eave 25m, total 26.5m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 7 front bays, 3 side bays, floor bands (0.75,2.55), (3.88,5.67), (7.0,8.8), (10.12,11.93), (13.25,15.05), (16.38,18.18), (19.5,21.3), (22.62,24.43)
    for h0,h1 in [(0.75,2.55), (3.88,5.67), (7.0,8.8), (10.12,11.93), (13.25,15.05), (16.38,18.18), (19.5,21.3), (22.62,24.43)]:
        for i in range(7):
            t=(i+0.5)/7
            if h0<1 and abs(t-0.5)<0.6/7: continue
            s.win(F,t,min(1.15,W/7*0.52),h0,h1)
        for i in range(3):
            t=(i+0.5)/3; s.win(Lf,t,min(1.05,D/3*0.5),h0,h1); s.win(Rt,t,min(1.05,D/3*0.5),h0,h1)
        for i in range(max(2,7-1)):
            s.win(Bk,(i+0.5)/max(2,7-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (band,canopy,steps)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.box(-2.5,2.5,D2,D2+1.65,3.15,3.42,mat='accent')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: storefront/display glazing either side of entry with sign/frieze band; ribbon/clerestory glazing band across front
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
    s.win(_F, 0.27, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')  # storefront/display glazing
    s.win(_F, 0.73, max(1.6, _fl * 0.3), 0.45, min(2.75, EAVE - 0.65), 'rect', mat='accent')
    s.seg(*_sub(0.08, 0.92), min(2.95, EAVE - 0.5), min(3.55, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.win(_F, 0.5, max(2.4, _fl * 0.72), max(1.7, EAVE - 1.35), max(2.3, EAVE - 0.75), 'rect')  # ribbon/clerestory glazing band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 25m/total 26.5m from nomination stories/dimensions + photo proportion; Overture height None not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
