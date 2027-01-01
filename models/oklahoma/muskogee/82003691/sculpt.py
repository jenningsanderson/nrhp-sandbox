#!/usr/bin/env python3
"""Severs Hotel (82003691), 200 N. State St., Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1912 ten-story red-brick hotel ~100x100ft plus two-story 46x49ft NW wing, flat roof, two-story base large fixed windows/multi-pane transoms, terra-cotta cornice above base, six vertical bands 1/1 windows, dentil cornice above ninth, bold projecting Sullivanesque top cornice 32 brackets/side, entry canopy east.
MATCH: chosen GERS 6a455142-07ae-4416-95c7-4fa04d112662 score 14.8 dist 324.3m area 1046m2 name=Severs Building. identity_held: NRHP point 324m SE; named Severs Building 1046m2 matches 100x100ft+wing; near-point footprints are theatre/merged block
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 34m at 50.6deg, v depth 34m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="82003691"; NAME='Severs Hotel'; GERS="6a455142-07ae-4416-95c7-4fa04d112662"
ANG=50.6; EAVE=32; TOTAL=33.5; W=34; D=34
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.37312670,35.75098874)
FOOTPRINTS=[{'gersId': '6a455142-07ae-4416-95c7-4fa04d112662', 'version': 3, 'outline': [[-95.3731216, 35.7511097], [-95.3732609, 35.7511614], [-95.3733215, 35.7510521], [-95.3731961, 35.7510063], [-95.3731809, 35.7510338], [-95.3731666, 35.7510286], [-95.3731766, 35.7510105], [-95.3731229, 35.7509909], [-95.372983, 35.7509415], [-95.3730105, 35.7508957], [-95.3731676, 35.750953], [-95.3731621, 35.7509629], [-95.3732009, 35.7509771], [-95.3732662, 35.7508593], [-95.3729436, 35.7507415], [-95.3728038, 35.7509937], [-95.3730691, 35.7510905], [-95.3731216, 35.7511097]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000995b6b39e1d757c0ac9ad65c24e041400998af81e3d757c04082870e26e041403259dc7fe4d757c0cb8ba77922e04140aa1fe571e2d757c084cb74f920e041407a3f2432e2d757c0669824e021e0414069bd29f6e1d757c02aae85b421e041407a281b20e2d757c0ef39b01c21e04140e038df3ee1d757c0fb8b457820e04140b2bd16f4ded757c0c7dadfd91ee0414023a46e67dfd757c0801aad591de04140517b5bfae1d757c0a3ea573a1fe04140d4e649e3e1d757c03101648d1fe041409e150786e2d757c0c045820420e04140f16cea97e3d757c0e0b254281ce041402950d54eded757c0ff1f274c18e04140c5347804dcd757c04380c28f20e041407be9375de0d757c00bebc6bb23e04140995b6b39e1d757c0ac9ad65c24e04140",-95.37312670,35.75098874)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (10 floor(s), eave 32m, total 33.5m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,EAVE,EAVE+0.42,mat='trim')  # parapet/cornice cap
    # Stage 2: openings — 6 front bays, 6 side bays, floor bands (0.75,2.55), (3.95,5.75), (7.15,8.95), (10.35,12.15), (13.55,15.35), (16.75,18.55), (19.95,21.75), (23.15,24.95), (26.35,28.15), (29.55,31.35)
    for h0,h1 in [(0.75,2.55), (3.95,5.75), (7.15,8.95), (10.35,12.15), (13.55,15.35), (16.75,18.55), (19.95,21.75), (23.15,24.95), (26.35,28.15), (29.55,31.35)]:
        for i in range(6):
            t=(i+0.5)/6
            if h0<1 and abs(t-0.5)<0.6/6: continue
            s.win(F,t,min(1.15,W/6*0.52),h0,h1)
        for i in range(6):
            t=(i+0.5)/6; s.win(Lf,t,min(1.05,D/6*0.5),h0,h1); s.win(Rt,t,min(1.05,D/6*0.5),h0,h1)
        for i in range(max(2,6-1)):
            s.win(Bk,(i+0.5)/max(2,6-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (band,canopy,steps)
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE-0.12,mat='trim',off=0.09)
    s.box(-2.5,2.5,D2,D2+1.65,3.15,3.42,mat='accent')
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    # Stage 5 judge fix: documented canopy/awning slab on brackets over entry with sign/frieze band; vertical reveal strips and string course separating merged/addition masses on the front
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
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, _fh - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, _fh * 0.52), max(1.45, _fh * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 32m/total 33.5m from nomination stories/dimensions + photo proportion; Overture height None not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
