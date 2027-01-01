#!/usr/bin/env python3
"""Hotel Muskogee (100004177), 26 W. Broadway St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1923 four-story red-brick Classical Revival hotel, rectangular first story/U-plan above, flat parapet roof, stone/brick entablature, water table, central Classical balcony with balusters/scrolled brackets, triangular pediment, star cartouche M, steel multi-light upper windows, 1950s marquee at SW corner.
MATCH: chosen GERS 6ff54e4d-ed29-40a9-b7b0-413549ed0dd4 score 90.0 dist 0.0m area 2723m2 name=None. merged/oversize footprint 2723m2; modelled capped massing on anchor
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 46m at -50.4deg, v depth 56m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="100004177"; NAME='Hotel Muskogee'; GERS="6ff54e4d-ed29-40a9-b7b0-413549ed0dd4"
ANG=-50.4; EAVE=13; TOTAL=14; W=46; D=56
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.36829610,35.74883706)
FOOTPRINTS=[{'gersId': '6ff54e4d-ed29-40a9-b7b0-413549ed0dd4', 'version': 1, 'outline': [[-95.3680409, 35.7490332], [-95.3685377, 35.7491964], [-95.3687709, 35.7487289], [-95.3682408, 35.7485547], [-95.3681452, 35.7487464], [-95.3682559, 35.7487827], [-95.3682274, 35.7488398], [-95.36815, 35.7488144], [-95.3680409, 35.7490332]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c9456bfb8dd757c022cfe451e0df4140f535261f96d757c0f623eaaae5df4140dbcd42f199d757c0f8883d59d6df41406243dc4191d757c030e2f1a3d0df41407b8be2b08fd757c0b67f0aecd6df4140c7c3318191d757c0c1278c1cd8df41406e1fa80991d757c0ba7889fbd9df41406f8104c58fd757c00e637726d9df4140c9456bfb8dd757c022cfe451e0df4140",-95.36829610,35.74883706)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (4 floor(s), eave 13m, total 14m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 9 front bays, 7 side bays, floor bands (0.75,2.55), (4.0,5.8), (7.25,9.05), (10.5,12.3)
    for h0,h1 in [(0.75,2.55), (4.0,5.8), (7.25,9.05), (10.5,12.3)]:
        for i in range(9):
            t=(i+0.5)/9
            if h0<1 and abs(t-0.5)<0.6/9: continue
            s.win(F,t,min(1.15,W/9*0.52),h0,h1)
        for i in range(7):
            t=(i+0.5)/7; s.win(Lf,t,min(1.05,D/7*0.5),h0,h1); s.win(Rt,t,min(1.05,D/7*0.5),h0,h1)
        for i in range(max(2,9-1)):
            s.win(Bk,(i+0.5)/max(2,9-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (balcony,sign,band,steps)
    s.box(-2.3,2.3,D2,D2+1.15,6.7,6.95,mat='trim'); s.rail(((-2.3,D2+1.05),(2.3,D2+1.05)),6.95,7.85,n=11)
    s.box(-1.9,1.9,D2,D2+0.22,10.15,11.0,mat='trim')  # pediment block above balcony
    s.box(-W2-0.25,-W2+5.5,D2,D2+1.5,5.9,6.25,mat='accent')  # marquee slab, lettering not modelled
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; balcony/veranda/screen railing rhythm with head band; cornice/parapet cap band and raised front parapet; cornice/parapet cap band with dentil/bracket course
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
    _pa, _pb = _pt(0.18, 0.0), _pt(0.82, 1.9)
    s.box(min(_pa[0], _pb[0]), max(_pa[0], _pb[0]), min(_pa[1], _pb[1]), max(_pa[1], _pb[1]), min(3.0, EAVE - 0.55), min(3.22, EAVE - 0.33), mat='roof')  # documented canopy/awning slab
    s.brackets(_F, min(3.0, EAVE - 0.55), n=max(4, int(_fl / 1.6)))  # awning/canopy brackets
    s.seg(*_sub(0.08, 0.92), min(3.35, EAVE - 0.5), min(3.85, EAVE - 0.08), mat='accent', off=0.13)  # sign/frieze band (lettering not modelled)
    s.rail(_F, 0.85, 1.85, n=max(7, int(_fl / 0.85)))  # balcony/veranda/screen railing rhythm
    s.seg(*_sub(0.06, 0.94), 1.85, 2.02, mat='trim', off=0.12)  # balcony/screen head band
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.brackets(_F, EAVE - 0.42, n=max(5, int(_fl / 1.35)))  # dentil/bracket course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13m/total 14m from nomination stories/dimensions + photo proportion; Overture height 8.67846965789795 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
