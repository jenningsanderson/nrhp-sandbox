#!/usr/bin/env python3
"""Roosevelt County Courthouse (08001136), 100 W. 2nd St., Portales.
Evidence read/viewed: 1938-39 Art Deco four-story reinforced-concrete/buff-brick courthouse, pyramid-like stepped upper floors (3rd jail, 4th medical ward set back), entries centered each facade, principal SE entry with curvilinear stairs, fluted pilaster frontispiece, thunderbird transom grille, Zia-motif spandrels, horsemen bas-relief + medallion cornice, grouped/paired windows in pilaster bays, molded concrete cornices. Photo 1 viewed.
MATCH: Score 109.4 point-in-footprint, name-sim 0.78; 37.5x23.0m footprint. Anchor vertex-mean.
Frame: u axis 40.5 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='08001136'; NAME='Roosevelt County Courthouse'; GERS='c2f7cb12-c146-492c-a4d6-1e3f6c6884e3'
ANG=40.5; EAVE=8.2; TOTAL=15.8
WALL=[0.82, 0.72, 0.56, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='brick'
ANCHOR=(-103.33731961851852,34.18595654074074)
FOOTPRINTS=[{"gersId": 'c2f7cb12-c146-492c-a4d6-1e3f6c6884e3', "version": 3, "outline": [[-103.3374296, 34.1859811], [-103.3374778, 34.1859487], [-103.337484, 34.1859548], [-103.3375385, 34.1859163], [-103.3374905, 34.1858698], [-103.3374802, 34.185877], [-103.3374308, 34.1858291], [-103.3374436, 34.1858201], [-103.3373932, 34.1857712], [-103.3373362, 34.1858114], [-103.3373431, 34.1858181], [-103.3372759, 34.1858656], [-103.3372015, 34.185918], [-103.3372049, 34.1859212], [-103.3371475, 34.1859617], [-103.3371427, 34.185957], [-103.3370892, 34.1859948], [-103.3371348, 34.186039], [-103.3371411, 34.1860346], [-103.3371942, 34.1860861], [-103.3371862, 34.1860917], [-103.3372337, 34.1861377], [-103.3372888, 34.1860988], [-103.3372771, 34.1860878], [-103.3373953, 34.1860063], [-103.3374175, 34.186027], [-103.3374518, 34.1860017], [-103.3374296, 34.1859811]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001c000000f32c527298d559c049168b3ace17414011887c3c99d559c0ea9dc02acd17414017bb7d5699d559c06144ec5dcd17414004a9143b9ad559c08c25f61acc1741407c0dc17199d559c03328e494ca1741400b838d4699d559c00f0a4ad1ca17414071aa5a7798d559c09392793fc9174140a68f0aad98d559c04038faf3c817414023f9a5d997d559c0f344c659c717414071b092ea96d559c0ab1cffaac81741400082830797d559c09f4033e3c8174140a70ea8ed95d559c0c8b9a871ca17414061aa99b594d559c06ede3829cc1741404363dcc394d559c009d11044cc174140679b1bd393d559c07fe7cd97cd17414073a5f9be93d559c02cbb6070cd1741406d7594de92d559c0f09c77adce174140fc15d79d93d559c0e9633e20d0174140cca843b893d559c0547655fbcf174140a859fb9694d559c0bede58abd1174140676a6d7594d559c04dc752dad1174140fb26a83c95d559c0be06335cd3174140a753c32396d559c095e9e115d2174140248cb0f295d559c0a1979bb9d1174140bed474e297d559c0ccacef0dcf17414047e6913f98d559c0259694bbcf1741407c3e6fcf98d559c00d4059e7ce174140f32c527298d559c049168b3ace174140',-103.33731961851852,34.18595654074074)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-18.4,18.9,-11.1,10.0,0,8.2)
    flat(s,-18.4,18.9,-11.1,10.0,8.2)
    s.walls(-13,14,-7.5,7,8.2,12.0)
    flat(s,-13,14,-7.5,7,12.0)
    s.walls(-8,9,-4.5,4.5,12.0,15.4)
    flat(s,-8,9,-4.5,4.5,15.4)
    # Stage 2: openings/features
    s.win(S(18.9,-11.1,-18.4,-11.1),.5,2.6,.2,4.0,'door')
    for t in (.08,.18,.28,.72,.82,.92): s.win(S(18.9,-11.1,-18.4,-11.1),t,2.0,1.2,3.8); s.win(S(18.9,-11.1,-18.4,-11.1),t,2.0,5.0,7.6); s.win(S(-18.4,10.0,18.9,10.0),t,2.0,1.2,3.8); s.win(S(-18.4,10.0,18.9,10.0),t,2.0,5.0,7.6)
    for t in (.42,.5,.58): s.win(S(18.9,-11.1,-18.4,-11.1),t,1.5,5.0,7.8)
    for t in (.15,.35,.55,.75,.9): s.win(S(-13,-7.5,14,-7.5),t,1.8,9.0,11.4); s.win(S(-8,-4.5,9,-4.5),t,1.7,12.8,15.0)
    for t in (.3,.7): s.win(S(18.9,10.0,18.9,-11.1),t,1.6,1.2,7.6); s.win(S(-18.4,-11.1,-18.4,10.0),t,1.6,1.2,7.6)
    # Stage 3: materials/refinement
    s.band(-18.4,18.9,-11.1,10.0,7.8,8.25,mat='trim',off=.12)
    s.band(-13,14,-7.5,7,11.65,12.05,mat='trim',off=.1)
    s.box(-4.2,4.7,-12.0,-11.1,0,8.2,mat='wall'); s.box(-2.2,2.7,-12.2,-11.1,8.2,9.4,mat='trim')
    s.win(S(4.7,-12.0,-4.2,-12.0),.5,1.8,8.45,9.2,'disc')
    s.steps(S(18.9,-11.1,-18.4,-11.1),.5,w=5.5,top=.7,n=4)
    # Stage 5 fix: grouped pilaster-bay windows + SE frontispiece at full scale (facades were blank)
    for u in (-16.5,-12.5,-8.5,9.5,13.5,17.0): s.box(u-.28,u+.28,-11.45,-11.05,0,8.2,mat='trim')
    for u in (-16.5,-12.5,-8.5,9.5,13.5,17.0): s.box(u-.28,u+.28,9.95,10.35,0,8.2,mat='trim')
    s.box(-4.6,5.1,-12.7,-11.1,0,9.0,mat='wall')
    s.column(-3.9,-12.55,0.7,8.2,.3); s.column(4.4,-12.55,0.7,8.2,.3)
    s.box(-4.6,5.1,-12.85,-11.1,8.2,8.75,mat='trim'); s.box(-2.6,3.1,-12.8,-11.1,8.75,9.5,mat='wall')
    s.win(S(5.1,-12.72,-4.6,-12.72),.5,2.3,6.2,7.9,'disc')
    s.win(S(5.1,-12.72,-4.6,-12.72),.5,2.8,0.7,4.6,'door')
    for u in (-3.2,3.7): s.box(u-.75,u+.75,-12.8,-12.55,4.9,6.1,mat='trim')
    s.steps(S(18.9,-11.1,-18.4,-11.1),.5,w=7.0,top=.7,n=5)
    s.box(-4.8,-3.9,-13.6,-11.4,0,0.7,mat='trim'); s.box(4.4,5.3,-13.6,-11.4,0,0.7,mat='trim')
    s.band(-18.4,18.9,-11.1,10.0,4.55,4.85,mat='trim',off=.09)
    s.band(-8,9,-4.5,4.5,15.4,15.85,mat='wall',off=.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2m/total 15.8m from nomination form, photo proportion and Overture height 9.383671760559082; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
