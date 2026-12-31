#!/usr/bin/env python3
"""Burwell Carnegie Library (06000557), 110 S. 7th Ave., Burwell.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1914 one-story rectangular brick Carnegie library, roughly 50x27ft, raised basement, yellow-buff pressed brick with dark cherry-red brick corner pilasters and corbelled/dentil cornice, molded concrete beltcourse, primary facade west with centred entry under later gabled projection lettered Garfield County Library, six concrete steps, pair of 1/1 windows each side of entry with smaller basement windows below, two large windows north and south, two centred large windows + brick chimney rear east, original flat tar/gravel roof with 1983 steel roof added. Photo 1 viewed.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 152.0m2, margin 70.3 over next; 16.4x9.2m vs nomination 15.2x8.2m (entry/overhang). Confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000557"; NAME="Burwell Carnegie Library"; GERS="8aeada65-bfb6-4790-9165-882608a8acc2"
ANG=90; EAVE=5.7; TOTAL=6.7
WALL=[0.76, 0.63, 0.42, 1]; ROOF=[0.45, 0.47, 0.5, 1]; ACCENT=[0.38, 0.16, 0.13, 1]; TEXTURE="brick"
ANCHOR=(-99.13303364999999, 41.781808)
FOOTPRINTS=[
 {'gersId': '8aeada65-bfb6-4790-9165-882608a8acc2', 'version': 4, 'outline': [[-99.1330893, 41.781882], [-99.1330893, 41.781734], [-99.132978, 41.781734], [-99.132978, 41.781882], [-99.1330893, 41.781882]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a4bcfb8884c858c061aa99b514e44440a4bcfb8884c858c0ec1516dc0fe44440994528b682c858c0ec1516dc0fe44440994528b682c858c061aa99b514e44440a4bcfb8884c858c061aa99b514e44440",-99.13303364999999,41.781808)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-8.2,8.2,-4.62,4.62,0,EAVE)
    s.roof_hip(-8.2,8.2,-4.62,4.62,EAVE,TOTAL,3.4,over=0.25)

    F=((-8.2,4.62),(8.2,4.62)); Bk=((8.2,-4.62),(-8.2,-4.62))
    Lf=((-8.2,-4.62),(-8.2,4.62)); Rt=((8.2,4.62),(8.2,-4.62))
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,1.05,2.5,4.9); s.win(F,t,0.85,0.55,1.65)
    s.win(F,0.5,1.25,1.55,4.1,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.7):
            s.win(seg,t,1.0,2.5,4.9); s.win(seg,t,0.8,0.55,1.65)
    for t in (0.42,0.58):
        s.win(Bk,t,1.0,2.5,4.9)
    for t in (0.18,0.4,0.62,0.84):
        s.win(Bk,t,0.8,0.55,1.65)
    s.walls(-1.35,1.35,4.62,6.15,1.35,4.35)
    s.roof_gable(-1.35,1.35,4.62,6.15,4.35,5.45,axis='v',over=0.18)
    s.win(((-1.35,6.15),(1.35,6.15)),0.5,1.15,1.55,3.95,'door')

    s.band(-8.2,8.2,-4.62,4.62,1.9,2.18,mat='trim',off=0.1)
    s.band(-8.2,8.2,-4.62,4.62,5.15,5.7,mat='accent',off=0.13)
    for u,v in ((-8.05,4.45),(8.05,4.45),(-8.05,-4.45),(8.05,-4.45)):
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,2.18,EAVE,mat='accent')
    s.chimney(2.2,-4.0,5.4,7.3,0.8)
    s.steps(((-1.35,6.15),(1.35,6.15)),0.5,w=2.2,top=1.35,n=6)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"eave 5.7/total 6.7m from raised basement + one story in photo; Overture height 4.71m lower.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
