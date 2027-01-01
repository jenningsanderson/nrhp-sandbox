#!/usr/bin/env python3
"""Panola High School and Gymnasium (88001397), Off US 270, on the southside of the railroad tracks, Panola, Oklahoma.
Evidence: Section 7 + Photo viewed: 1936 Panola high school+gymnasium, single-story essentially rectangular (76x106ft reading) poured concrete painted white, flat roof parapets except arched roof over gym, pilasters exterior, windows by twos reaching ceiling level, recessed entries, Art Deco allusion. Photo: long white block paired tall windows, projecting entry bay.
MATCH: score 38.6 dist 1.4m area 5255.1m2 margin 24.5; footprint 96.9x98.9m merged campus far larger than documented ~23x32m - modelled school/gym block portion, flagged merged/too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.0deg, modelled rect u[-17,17] v[-13,13] (footprint u[-48.0,48.9] v[-46.6,52.3]), eave 4.2m total 6.4m.
Held: footprint merged campus/too-big; awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="88001397"; NAME='Panola High School and Gymnasium'; GERS="5b09af08-afa2-405d-9d86-6ef07df94638"
ANG=-1.0; EAVE=4.2; TOTAL=6.4
WALL=[0.9, 0.89, 0.86, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.35, 0.34, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-95.214599,34.928349)
FOOTPRINTS=[{'gersId': '5b09af08-afa2-405d-9d86-6ef07df94638', 'version': 4, 'outline': [[-95.2145468, 34.9281865], [-95.2145483, 34.9281172], [-95.2140683, 34.9281101], [-95.2140616, 34.9284169], [-95.2141769, 34.9284186], [-95.2141732, 34.9285867], [-95.2140659, 34.9285851], [-95.2140609, 34.9288149], [-95.2145906, 34.9288227], [-95.2145959, 34.9285831], [-95.2144136, 34.9285804], [-95.2144171, 34.9284209], [-95.2148848, 34.9284278], [-95.2148841, 34.9284586], [-95.2149002, 34.9284589], [-95.214897, 34.9286017], [-95.2150231, 34.9286036], [-95.2150283, 34.9283674], [-95.2148862, 34.9283653], [-95.2148891, 34.92823], [-95.2146505, 34.9282265], [-95.2146526, 34.9281297], [-95.2151299, 34.9281368], [-95.2151343, 34.9279358], [-95.21459, 34.9279277], [-95.2145848, 34.9281661], [-95.2146089, 34.9281665], [-95.2146076, 34.928228], [-95.2144535, 34.9282258], [-95.2144544, 34.9281852], [-95.2145468, 34.9281865]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001f000000885d8022bbcd57c05b0bb3d0ce76414065faca28bbcd57c0746d5e8bcc7641400fe7864bb3cd57c02c4bcf4fcc76414015d56c2fb3cd57c0e0466f5dd6764140c1430713b5cd57c0c2ffb16bd6764140806b8203b5cd57c01200d2eddb76414015ec7541b3cd57c0c50666e0db7641408d367d2cb3cd57c0cdc41968e3764140db4136dabbcd57c0262488a9e3764140c41671f0bbcd57c0240f9fcfdb76414054f4d1f3b8cd57c072daf8b8db764140010d8002b9cd57c02136fd7ed6764140141a2dacc0cd57c03fd9deb8d67641408c7b3da9c0cd57c050583dbbd7764140d9b9c4ecc0cd57c00f97c1bdd77641408bc058dfc0cd57c04841a66bdc7641409c983ff0c2cd57c05479967bdc764140ba0d0f06c3cd57c016d632bed476414026570cb2c0cd57c0e11e95acd4764140143136bec0cd57c042959a3dd07641407c6473d5bccd57c0e9633e20d0764140164042debccd57c020f939f4cc764140123933b0c4cd57c0671bc92fcd764140ddafa7c2c4cd57c0d0e4ac99c67641401d03b2d7bbcd57c0b846ba55c6764140ff8de2c1bbcd57c0c0609225ce7641408ebbf726bccd57c0145fed28ce76414046de8321bccd57c0a19dd32cd0764140d1402c9bb9cd57c0d7265f1ad0764140ee9ef29eb9cd57c0cc50cbc5ce764140885d8022bbcd57c05b0bb3d0ce764140",-95.214599,34.928349)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-17,17,-13,13
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(-16,6,-11.5,11.5,0,EAVE)  # classroom block
    s.walls(6,16,-11.5,11.5,0,5.2)  # gymnasium block
    s.box(-16,6,-11.5,11.5,EAVE,EAVE+0.45,mat='wall')  # parapet flat roof
    s.roof_gable(6,16,-11.5,11.5,5.2,TOTAL,axis='v',over=0.3)  # arched gym roof approx gable
    # Stage 2: openings/features
    for i in range(5):
        u=-13.5+i*4.4; s.win(((u-1.5,-11.5),(u+1.5,-11.5)),0.35,1.05,1.0,3.9); s.win(((u-1.5,-11.5),(u+1.5,-11.5)),0.68,1.05,1.0,3.9)  # windows by twos front
    for i in range(5):
        u=-13.5+i*4.4; s.win(((u+1.5,11.5),(u-1.5,11.5)),0.35,1.05,1.0,3.9); s.win(((u+1.5,11.5),(u-1.5,11.5)),0.68,1.05,1.0,3.9)
    s.win(((-16,-11.5),(6,-11.5)),0.52,1.7,0.2,3.3,'door')  # recessed entry
    for t in (0.3,0.7): s.win(((16,11.5),(16,-11.5)),t,1.3,1.4,4.4,'arch')  # gym windows
    # Stage 3: materials/refinement
    for i in range(6): s.box(-15.2+i*4.4,-14.5+i*4.4,-11.85,-11.5,0,EAVE,mat='trim')  # front pilasters
    s.box(-6.2,-3.4,-12.6,-11.5,3.5,3.85,mat='trim')  # entry canopy/bay cap
    s.band(-16,6,-11.5,11.5,3.85,4.2,mat='trim',off=0.1)
    # Stage 5 judge fix: sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre; cornice/parapet cap band and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front; entry steps at central door
    import math as _math
    _F = F; _Bk = B
    _fm = ((_F[0][0] + _F[1][0]) / 2, (_F[0][1] + _F[1][1]) / 2)
    _bm = ((_Bk[0][0] + _Bk[1][0]) / 2, (_Bk[0][1] + _Bk[1][1]) / 2)
    _c = ((_fm[0] + _bm[0]) / 2, (_fm[1] + _bm[1]) / 2)
    _ox, _oy = _fm[0] - _c[0], _fm[1] - _c[1]
    _ol = _math.hypot(_ox, _oy) or 1.0; _ox, _oy = _ox / _ol, _oy / _ol
    _fl = _math.hypot(_F[1][0] - _F[0][0], _F[1][1] - _F[0][1]) or 6.0
    def _pt(t, off=0.0):
        return (_F[0][0] + (_F[1][0] - _F[0][0]) * t + _ox * off,
                _F[0][1] + (_F[1][1] - _F[0][1]) * t + _oy * off)
    def _sub(t0, t1, off=0.0):
        return (_pt(t0, off), _pt(t1, off))
    s.seg(*_sub(0.1, 0.9), 0.82, 1.0, mat='trim', off=0.12)  # continuous sill band under arched openings
    s.win(_F, 0.5, 1.15, min(2.55, EAVE - 1.15), min(3.6, EAVE - 0.25), 'arch')  # central arched opening/keystone emphasis
    for _t in (0.06, 0.5, 0.94):  # documented pilasters/buttresses/quoins
        s.seg(*_sub(max(0.0, _t - 0.018), min(1.0, _t + 0.018)), 0, EAVE - 0.15, mat='trim', off=0.16)
    s.seg(*_F, EAVE - 0.42, EAVE - 0.06, mat='trim', off=0.15)  # cornice/parapet cap band
    s.seg(*_sub(0.04, 0.96), EAVE - 0.06, EAVE + 0.32, mat='wall', off=0.1)  # raised front parapet/false front
    for _t in (0.33, 0.67):  # vertical reveals separating merged/addition masses
        s.seg(*_sub(_t - 0.012, _t + 0.012), 0, EAVE - 0.12, mat='trim', off=0.13)
    s.seg(*_F, max(1.2, EAVE * 0.52), max(1.45, EAVE * 0.52 + 0.25), mat='trim', off=0.1)  # string course tying separated masses
    s.steps(_F, 0.5, w=2.4, top=0.55, n=3)  # entry steps
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
