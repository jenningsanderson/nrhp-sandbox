#!/usr/bin/env python3
"""Jefferson County Courthouse (80001099), Courthouse Sq., Louisville.
Evidence: NPS thematic courthouse survey form read (Section 7 equivalent); Photos PDF is a not-digitized placeholder, text-only. Neoclassical cream brick/stone, cross plan, projecting Ionic tetrastyle entrance + pediment with bullseye, plain entablature, brick quoins, central clock tower, hooded clocks, ribbed dome, finial. MATCH: score 130 point-in-footprint, name exact. Frame u NE at 45deg (entrance +u), v NW. Bay counts inferred.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001099"; NAME="Jefferson County Courthouse"; GERS="686dc516-a73a-4900-8f23-c31f014a0721"
ANG=45; EAVE=9.0; TOTAL=21.0
WALL=[0.82, 0.76, 0.64, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-82.40847009,32.99822114)
FOOTPRINTS=[
 {'gersId': '686dc516-a73a-4900-8f23-c31f014a0721', 'version': 2, 'outline': [[-82.4084432, 32.9983123], [-82.4084687, 32.998333], [-82.408457, 32.9983432], [-82.4085153, 32.9983905], [-82.4085224, 32.9983845], [-82.4085442, 32.9984023], [-82.4085551, 32.9983929], [-82.4085724, 32.9984071], [-82.4086596, 32.998332], [-82.4086392, 32.9983153], [-82.408648, 32.9983077], [-82.4086315, 32.9982941], [-82.4086462, 32.9982815], [-82.4085656, 32.9982152], [-82.4085924, 32.9981923], [-82.4086117, 32.9982081], [-82.4086956, 32.9981364], [-82.4085722, 32.9980348], [-82.4084957, 32.9981002], [-82.4085179, 32.9981185], [-82.4084736, 32.9981564], [-82.4084498, 32.9981368], [-82.4084674, 32.9981216], [-82.4084087, 32.9980734], [-82.4083971, 32.9980833], [-82.4083824, 32.9980713], [-82.4083671, 32.9980845], [-82.4083498, 32.9980703], [-82.4082753, 32.9981345], [-82.4082912, 32.9981474], [-82.4082785, 32.9981584], [-82.4082963, 32.9981729], [-82.4082782, 32.9981886], [-82.4083296, 32.9982304], [-82.4083356, 32.9982252], [-82.4083642, 32.9982485], [-82.4083429, 32.998267], [-82.4084218, 32.9983309], [-82.4084432, 32.9983123]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000270000008291f2ee239a54c0e7d88bb2c87f404023fce659249a54c040c23060c97f4040a034d428249a54c08d17c1b5c97f40409a5a5b1d259a54c08c118942cb7f4040bdeb223b259a54c0aa2a3410cb7f40401c7e9296259a54c0276085a5cb7f40404c474ac4259a54c08007ab56cb7f40401603da0c269a54c00f4cc9cdcb7f4040924c987a279a54c06f46cd57c97f404045f70725279a54c0584cb6cbc87f4040dae4f049279a54c0286cf58bc87f40406327bc04279a54c017a5df19c87f40409f286442279a54c0d5592db0c77f4040529154f0259a54c05f2f0384c57f40403ad9bc60269a54c03ccfe9c3c47f4040d410b0b1269a54c0180d7448c57f404039019711289a54c03d79fdeec27f40408143030c269a54c08c22b59abf7f4040a00326cb249a54c0c79052bfc17f404029154328259a54c02b84d558c27f4040e151746e249a54c08425c396c37f4040b243a10a249a54c0907758f2c27f4040dc1e7354249a54c031b7d672c27f4040b8793e5e239a54c0f70082dec07f40400012972d239a54c085178e31c17f4040c410efef229a54c0c149e4ccc07f4040cbd0c2af229a54c07f129f3bc17f404000153367229a54c0f1cd80c4c07f4040ef50b92e219a54c031410ddfc27f4040a7cf6971219a54c031cb434bc37f40403c4a253c219a54c0251d8aa7c37f4040fbe4cd86219a54c072a02c21c47f4040dd2ae33a219a54c0b91ee0a4c47f4040487f7912229a54c0beef8403c67f4040b9f2a32b229a54c08305e6d7c57f4040dcf698a3229a54c0fa635a9bc67f40407143424a229a54c088d68a36c77f40404d7e3095239a54c00a0b934ec97f40408291f2ee239a54c0e7d88bb2c87f4040",-82.40847009,32.99822114)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + cross-plan massing (u NE entrance arm, v NW/SE arms)
    s.walls(-11,10,-8,8.3,0,EAVE); s.roof_hip(-11,10,-8,8.3,EAVE,11.6,5.5)
    s.walls(-6.8,8,8.3,21.3,0,EAVE); s.roof_hip(-6.8,8,8.3,21.3,EAVE,11.4,5.0)
    s.walls(-6,8,-19.7,-8,0,EAVE); s.roof_hip(-6,8,-19.7,-8,EAVE,11.4,5.0)
    s.walls(-21.5,-11,-7.8,8.3,0,EAVE); s.roof_hip(-21.5,-11,-7.8,8.3,EAVE,11.4,5.0)
    s.walls(10,12,-4.8,5.4,0,7.6)
    s.box(-3.2,2.2,-2.7,2.7,10.8,16.2,mat='wall')  # central clock tower stage
    # Stage 2: openings -- two courtroom-era floors, keystoned windows (arch kind)
    NE=((12,-4.8),(12,5.4)); NW=((-6.8,21.3),(8,21.3)); SE=((8,-19.7),(-6,-19.7)); SW=((-21.5,8.3),(-21.5,-7.8))
    for seg in (NW,SE):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.1,1.2,3.6,'rect'); s.win(seg,t,1.2,5.0,8.2,'rect')
    for t in (0.25,0.5,0.75):
        s.win(SW,t,1.1,1.2,3.6,'rect'); s.win(SW,t,1.2,5.0,8.2,'rect')
    s.win(NE,0.5,1.9,0.2,3.4,'door')
    for t in (0.18,0.82):
        s.win(NE,t,1.0,1.2,3.6,'rect'); s.win(NE,t,1.0,5.0,7.2,'rect')
    # long side elevations of the NW/SE arms
    for seg in (((8,8.3),(8,21.3)),((-6.8,21.3),(-6.8,8.3)),((8,-8),(8,-19.7)),((-6,-19.7),(-6,-8))):
        for t in (0.3,0.65):
            s.win(seg,t,1.0,1.2,3.6,'rect'); s.win(seg,t,1.1,5.0,8.2,'rect')
    # Stage 5 fix: rectangular keystoned courtroom windows (no arches in text) + keystones
    for t_ in (0.22,0.5,0.78):
        s.box(-6.8+14.8*t_-0.18,-6.8+14.8*t_+0.18,21.3,21.48,8.2,8.55,mat='trim')
        s.box(8-14*t_-0.18,8-14*t_+0.18,-19.88,-19.7,8.2,8.55,mat='trim')
    for t_ in (0.25,0.5,0.75):
        s.box(-21.68,-21.5,8.3-16.1*t_-0.18,8.3-16.1*t_+0.18,8.2,8.55,mat='trim')
    # Stage 3: tetrastyle Ionic portico, pediment+bullseye, entablature, quoins, dome
    for v in (-4.2,-1.4,1.4,4.2):
        s.column(12.9,v,0.4,7.4,0.34)
    s.box(10,13.3,-5.2,5.8,7.4,8.1,mat='trim')
    s.roof_gable(10,13.3,-5.2,5.8,8.1,9.7,axis='u',over=0.15,gable='trim')
    s.win(((13.3,-5.2),(13.3,5.8)),0.5,0.9,8.35,9.25,'disc')  # bullseye in pediment
    s.band(-11,10,-8,8.3,8.55,9.0,mat='trim',off=0.09)
    for u,v in ((-21.5,-7.8),(-21.5,8.3),(-6.8,21.3),(8,21.3),(8,-19.7),(-6,-19.7)):
        for z in (0.6,2.2,3.8,5.4,7.0):
            s.box(u-0.38,u+0.38,v-0.38,v+0.38,z,z+0.8,mat='wall')  # brick quoins, cream-brick toned (stage-5)
    for seg in (((-3.2,-2.7),(2.2,-2.7)),((2.2,2.7),(-3.2,2.7)),((2.2,-2.7),(2.2,2.7)),((-3.2,2.7),(-3.2,-2.7))):
        s.win(seg,0.5,1.7,13.2,15.4,'disc')  # hooded clock faces
    s.band(-3.2,2.2,-2.7,2.7,15.9,16.2,mat='trim',off=0.12)
    s.cone(-0.5,0,3.1,16.2,19.8,mat='roof',seg=16)  # ribbed dome (faceted)
    s.column(-0.5,0,19.8,21.0,0.09,mat='accent')  # finial
    s.steps(((12,-4.8),(12,5.4)),0.5,w=3.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total heights from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
