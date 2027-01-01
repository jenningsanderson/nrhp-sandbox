#!/usr/bin/env python3
"""Railroad Exchange Building (83002096), 2nd and Court Sts., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). Eight-story red brick/masonry Railway Exchange ~75x115ft flat roof, facade two 50ft wings floors3-8, two-story base white terra-cotta ornament+ornate cornice, paired transomed first windows, Chicago windows second, vertical banding above, recessed entries.
MATCH: chosen GERS 03d97879-5412-4dae-a3e4-96090a5a74f7 score 90.0 dist 0.0m area 2514m2 name=None. merged footprint 2514m2 point-in (whole block); modelled nomination size on anchor
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 24m at 156.5deg, v depth 36m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="83002096"; NAME='Railroad Exchange Building'; GERS="03d97879-5412-4dae-a3e4-96090a5a74f7"
ANG=156.5; EAVE=25; TOTAL=26.5; W=24; D=36
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.37003572,35.74998808)
FOOTPRINTS=[{'gersId': '03d97879-5412-4dae-a3e4-96090a5a74f7', 'version': 2, 'outline': [[-95.3699252, 35.7495886], [-95.369597, 35.7501751], [-95.3699462, 35.7503038], [-95.3700863, 35.7500535], [-95.3701479, 35.7500762], [-95.3701866, 35.7500069], [-95.3701236, 35.7499837], [-95.370273, 35.7497168], [-95.3699252, 35.7495886]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d7fdbedaacd757c02b3aed84f2df4140c8ec2c7aa7d757c00363d8bc05e04140e391d332add757c0428875f409e04140a6cc727eafd757c00b60cac001e04140b84bd180b0d757c00541367f02e04140b71a2323b1d757c01ea3e13900e04140945ee51ab0d757c03c044477ffdf4140e065868db2d757c082a158b8f6df4140d7fdbedaacd757c02b3aed84f2df4140",-95.37003572,35.74998808)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (8 floor(s), eave 25m, total 26.5m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 6 front bays, 8 side bays, floor bands (0.75,2.55), (3.88,5.67), (7.0,8.8), (10.12,11.93), (13.25,15.05), (16.38,18.18), (19.5,21.3), (22.62,24.43)
    for h0,h1 in [(0.75,2.55), (3.88,5.67), (7.0,8.8), (10.12,11.93), (13.25,15.05), (16.38,18.18), (19.5,21.3), (22.62,24.43)]:
        for i in range(6):
            t=(i+0.5)/6
            if h0<1 and abs(t-0.5)<0.6/6: continue
            s.win(F,t,min(1.15,W/6*0.52),h0,h1)
        for i in range(8):
            t=(i+0.5)/8; s.win(Lf,t,min(1.05,D/8*0.5),h0,h1); s.win(Rt,t,min(1.05,D/8*0.5),h0,h1)
        for i in range(max(2,6-1)):
            s.win(Bk,(i+0.5)/max(2,6-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (band,canopy,steps)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.box(-2.5,2.5,D2,D2+1.65,3.15,3.42,mat='accent')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 25m/total 26.5m from nomination stories/dimensions + photo proportion; Overture height 5.895822048187256 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
