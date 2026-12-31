#!/usr/bin/env python3
"""House at 665 Morley Avenue (85001858), 665 Morley Ave., Nogales.
Evidence read/viewed: NPS Text inventory form + Photos PDF photo viewed. 1917-30 house at 665 Morley, 70x40ft Neo-Colonial/Period Revival tufa-stone random-coursed ashlar, hip roof asphalt shingles, boxed cornice, dormer gables with bargeboards, cast-stone window hoods/surrounds, 1/1 double-hung leaded-glass top sash, central entry, veranda infilled with aluminum storefront glazing (reversible), stone garage rear; photo shows arched side windows, dormers, storefront front.
MATCH: Score90.0 point-in-footprint area385.5m2 margin 68.8; larger than 70x40ft=260m2 core incl. veranda/garage zone, modelled as full block with front veranda/storefront, openings on its walls only.
Frame: u at 128.2deg, modelled block u[-10.65,10.65] v[-6.1,6.1] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001858"; NAME='House at 665 Morley Avenue'; GERS="62a2a086-43f9-4e07-b0ac-3e486eec6661"
ANG=128.2; EAVE=4.6; TOTAL=7.2
WALL=[0.68, 0.6, 0.52, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="ashlar"
ANCHOR=(-110.93447620,31.34024560)
FOOTPRINTS=[{'gersId': '62a2a086-43f9-4e07-b0ac-3e486eec6661', 'version': 1, 'outline': [[-110.9343305, 31.3401968], [-110.9344963, 31.3403782], [-110.9346219, 31.3402944], [-110.9344561, 31.340113], [-110.9343305, 31.3401968]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f1492712ccbb5bc03034322317573f40eaae91c9cebb5bc07745950623573f4006a85fd8d0bb5bc00f03a7881d573f400e43f520cebb5bc0c7f143a511573f40f1492712ccbb5bc03034322317573f40",-110.93447620,31.34024560)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-10.65,10.65,-6.1,6.1  # 21.3x12.2m = documented 70x40ft core
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.5,over=0.5)
    # Stage 2
    for t in (0.24,0.76): s.win(Bk,t,4.4,0.35,3.3)  # infill storefront glazing flanking entry (no overlap)
    s.win(Bk,0.5,1.5,0.15,3.35,'door')
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.0,1.25,3.45,'arch')
    for t in (0.3,0.7): s.win(F,t,1.0,1.25,3.4)
    # Stage 3
    s.dormer(-5,-4.2,'S',5.0,w=1.5,h=1.55,depth=2.0)
    s.dormer(4.5,-4.2,'S',5.0,w=1.5,h=1.55,depth=2.0)
    s.roof_shed_v(-9,9,V0-1.7,V0,3.35,3.62,over=0.15)  # veranda roof over storefront front
    for u in (-8.5,-3,3,8.5): s.column(u,V0-1.5,0,3.45,0.14)
    s.band(U0,U1,V0,V1,4.3,4.6,mat='trim',off=0.1)
    s.chimney(-8,3,5.6,7.6,0.65)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m, hip total 7.2m photo proportion (stories blank on form).',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
