#!/usr/bin/env python3
"""Mangum Armory (94000278), 115 E. Lincoln St., Mangum.
Evidence: 1935-37 WPA one-story native sandstone armory about 140x125 ft, T-plan: flat-roof south administrative section, barrel-roof north drill hall about 20 ft wider, pedimented corner towers/pilasters, tall stepped parapet over arched south entry flanked by pedimented piers, tall vertical metal-frame windows, west overhead vehicle doors, stone incisions. Photo viewed (south front, central stepped entry, corner towers). Barrel roof approximated with gable vault profile.
MATCH: Chosen candidate 0 score 90 point-in-footprint area 1496.2m2 T-shaped outline matching documented plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="94000278"; NAME='Mangum Armory'; GERS="9a215043-97f1-41ba-a3d3-040b87abdcaf"
ANG=0; EAVE=6.2; TOTAL=9.4
WALL=[0.76, 0.68, 0.55, 1]; ROOF=[0.5, 0.47, 0.43, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="stone"
ANCHOR=(-99.50328312,34.87258788)
FOOTPRINTS=[{'gersId': '9a215043-97f1-41ba-a3d3-040b87abdcaf', 'version': 1, 'outline': [[-99.503489, 34.872809], [-99.503493, 34.872564], [-99.503441, 34.872563], [-99.503443, 34.872418], [-99.50313, 34.872414], [-99.503127, 34.872566], [-99.503073, 34.872565], [-99.503069, 34.872804], [-99.503489, 34.872809]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005439ed2939e058c0c5538f34b86f4140f530b43a39e058c05ed5592db06f4140cb9d996038e058c08e59f624b06f41409c19fd6838e058c08b389d64ab6f4140bce82b4833e058c049490f43ab6f414004af963b33e058c0ffcc203eb06f41400aa0185932e058c02f51bd35b06f414069a8514832e058c0b4e89d0ab86f41405439ed2939e058c0c5538f34b86f4140",-99.50328312,34.87258788)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14.7,14.3,-19,-2.5,0,EAVE); s.box(-14.9,14.5,-19.2,-2.3,EAVE,6.6,mat='roof')
    s.walls(-19.5,19.6,-2.5,24,0,6.8)
    # stage-5: low barrel profile in four shallow segments, not steep gable vault
    s.roof_shed_u(-19.5,-11,-2.5,24,6.8,8.7,over=0.25); s.roof_shed_u(-11,0,-2.5,24,8.7,9.4,over=0.1)
    s.roof_shed_u(0,11,-2.5,24,9.4,8.7,over=0.1); s.roof_shed_u(11,19.6,-2.5,24,8.7,6.8,over=0.25)
#STAGE2
    Sf=((14.3,-19),(-14.7,-19)); Wf=((-19.5,24),(-19.5,-2.5)); Ef=((19.6,-2.5),(19.6,24)); Nf=((-19.5,24),(19.6,24))
    s.win(Sf,0.5,2.0,0.2,3.8,'arch')
    for t in (0.12,0.26,0.74,0.88): s.win(Sf,t,1.3,1.4,4.6)
    for t in (0.18,0.42,0.66,0.88): s.win(Wf,t,1.4,1.6,5.2); s.win(Ef,t,1.4,1.6,5.2)
    for t in (0.35,0.65): s.win(Nf,t,1.6,1.8,5.4)
    s.win(((-14.7,-2.5),(-14.7,-19)),0.35,3.2,0.1,3.6,'door')  # west vehicle door
    s.win(((-14.7,-2.5),(-14.7,-19)),0.7,3.2,0.1,3.6,'door')
#STAGE3
    for u,v in [(-14.7,-19),(14.3,-19),(-19.5,24),(19.6,24)]:  # pedimented towers at documented corners only
        s.box(u-1.1,u+1.1,v-1.1,v+1.1,0,7.6,mat='wall')
        s.pyramid(u,v,1.25,1.25,7.6,8.3,mat='trim')
    s.box(-3.4,3.4,-19.5,-18.7,6.2,9.2,mat='wall')  # stepped central parapet
    s.box(-1.2,1.2,-19.6,-18.6,9.2,10.0,mat='wall')
    s.band(-14.7,14.3,-19,-2.5,5.5,5.85,mat='trim',off=0.08)
    s.steps(Sf,0.5,w=3.0,top=0.5,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.4m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
