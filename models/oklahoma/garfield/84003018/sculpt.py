#!/usr/bin/env python3
"""Garfield County Courthouse (84003018), , Enid.
Evidence: 1934 Art Deco courthouse: three-story faced-stone block, raised basement, stepped south facade with central false-front rising ~12ft above roof, raised entry with stairs, carved stone panels, vertical window piers. Photo viewed (south).
MATCH: named Garfield County Courthouse, score 115 point-in, 1132m2; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (46.5m at 179.9deg), v depth 26.4m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003018"; NAME='Garfield County Courthouse'; GERS="425c8793-29ad-4f87-86bf-e324719c2e21"
ANG=179.92; EAVE=13.0; TOTAL=16.8; W=46.5; D=26.4
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.35, 0.38, 0.42, 1]; TEXTURE="stone"
ANCHOR=(-97.879136925, 36.397024925)
FOOTPRINTS=[{'gersId': "425c8793-29ad-4f87-86bf-e324719c2e21", 'version': 2, 'outline': [[-97.8792691, 36.3971246], [-97.8793966, 36.3971248], [-97.8793967, 36.3970264], [-97.8793969, 36.3969241], [-97.8792691, 36.3969239], [-97.8792691, 36.3969062], [-97.8791419, 36.3969061], [-97.879001, 36.3969059], [-97.879001, 36.3969236], [-97.8788785, 36.3969235], [-97.8788783, 36.3970257], [-97.8788781, 36.3971243], [-97.8790044, 36.3971244], [-97.8790043, 36.397145], [-97.8791367, 36.3971451], [-97.8792691, 36.3971452], [-97.8792691, 36.3971246]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000008938e7f1457858c0f2b798fad4324240ac4dad08487858c01c3746fcd432424076ad1809487858c006d3d5c2d13242400b6def09487858c0433fae68ce3242408938e7f1457858c019c00067ce3242408938e7f1457858c0314a86d2cd324240c54263dc437858c09d8aafd1cd324240af09698d417858c0730b02d0cd324240af09698d417858c05b817c64ce32424015aa9b8b3f7858c0c6c1a563ce32424080eac48a3f7858c0f495f6bcd1324240eb2aee893f7858c0347914f8d432424091c2ab9b417858c0c938ebf8d4324240c762409b417858c08d62b9a5d5324240a8cd93c6437858c0222290a6d53242408938e7f1457858c0b6e166a7d53242408938e7f1457858c0f2b798fad4324240",-97.879136925,36.397024925)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.4,mat='roof')
    s.box(-8,8,D2-2.5,D2+0.4,0,16.4,mat='wall')  # central false front
    # Stage 2: openings/features
    s.win(F,0.1,1.7,2.2,4.5,'rect')
    s.win(F,0.1,1.7,6.0,8.3,'rect')
    s.win(F,0.1,1.7,9.8,12.100000000000001,'rect')
    s.win(F,0.2,1.7,2.2,4.5,'rect')
    s.win(F,0.2,1.7,6.0,8.3,'rect')
    s.win(F,0.2,1.7,9.8,12.100000000000001,'rect')
    s.win(F,0.3,1.7,2.2,4.5,'rect')
    s.win(F,0.3,1.7,6.0,8.3,'rect')
    s.win(F,0.3,1.7,9.8,12.100000000000001,'rect')
    s.win(F,0.7,1.7,2.2,4.5,'rect')
    s.win(F,0.7,1.7,6.0,8.3,'rect')
    s.win(F,0.7,1.7,9.8,12.100000000000001,'rect')
    s.win(F,0.8,1.7,2.2,4.5,'rect')
    s.win(F,0.8,1.7,6.0,8.3,'rect')
    s.win(F,0.8,1.7,9.8,12.100000000000001,'rect')
    s.win(F,0.9,1.7,2.2,4.5,'rect')
    s.win(F,0.9,1.7,6.0,8.3,'rect')
    s.win(F,0.9,1.7,9.8,12.100000000000001,'rect')
    s.win(F,0.42,2.0,5.6,8.399999999999999,'rect')
    s.win(F,0.42,2.0,9.6,12.399999999999999,'rect')
    s.win(F,0.5,2.0,5.6,8.399999999999999,'rect')
    s.win(F,0.5,2.0,9.6,12.399999999999999,'rect')
    s.win(F,0.58,2.0,5.6,8.399999999999999,'rect')
    s.win(F,0.58,2.0,9.6,12.399999999999999,'rect')
    s.win(F,0.5,2.6,1.4,4.6,'door')
    s.win(Lf,0.25,1.7,2.2,4.5,'rect')
    s.win(Lf,0.5,1.7,2.2,4.5,'rect')
    s.win(Lf,0.75,1.7,2.2,4.5,'rect')
    s.win(Lf,0.25,1.7,6.0,8.3,'rect')
    s.win(Lf,0.5,1.7,6.0,8.3,'rect')
    s.win(Lf,0.75,1.7,6.0,8.3,'rect')
    s.win(Lf,0.25,1.7,9.8,12.100000000000001,'rect')
    s.win(Lf,0.5,1.7,9.8,12.100000000000001,'rect')
    s.win(Lf,0.75,1.7,9.8,12.100000000000001,'rect')
    s.win(Rt,0.25,1.7,2.2,4.5,'rect')
    s.win(Rt,0.5,1.7,2.2,4.5,'rect')
    s.win(Rt,0.75,1.7,2.2,4.5,'rect')
    s.win(Rt,0.25,1.7,6.0,8.3,'rect')
    s.win(Rt,0.5,1.7,6.0,8.3,'rect')
    s.win(Rt,0.75,1.7,6.0,8.3,'rect')
    s.win(Rt,0.25,1.7,9.8,12.100000000000001,'rect')
    s.win(Rt,0.5,1.7,9.8,12.100000000000001,'rect')
    s.win(Rt,0.75,1.7,9.8,12.100000000000001,'rect')
    # Stage 3: materials/refinement
    s.steps(F,0.5,w=5.0,top=1.4,n=7)
    s.band(u0,u1,v0,v1,12.5,13.0,mat='trim',off=0.09)
    s.box(-8,8,D2+0.2,D2+0.55,15.6,16.4,mat='trim')
    for u in (-7,-3.5,3.5,7): s.box(u-0.35,u+0.35,D2+0.25,D2+0.6,4.8,15.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.0m/total 16.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
