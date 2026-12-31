#!/usr/bin/env python3
"""Vernacular Frame House (Delaware St., St. Georges).
Evidence: two-story, two-bay frame structure gabled roof, enclosed one-bay front porch; main entrance off-center northern side facade flanked south by one 6/6 window; second floor two windows above entrance/first window, plain lintel louvered shutters; attic window north end 6/6 pointed arch; interior end chimney south side (Text p.29). Owner Ethel S. Roy = Overture name Ethel S. Roy House, point-in-footprint. Photos p.1 facade white clapboard/metal roof/enclosed porch/dark shutters, p.3 north gable pointed attic window + rear wing left with chimney. Rear wing is footprint west block, not described in text, labelled inferred.
MATCH: top candidate score 90.0 dist 0.0m area 85.0m2 name 'Ethel S. Roy House' evidence ['point-in-footprint', 'dist 0.0m']; anchor unverified.
Frame u at -44 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="82002359"; NAME='Vernacular Frame House'; GERS="fa3b0031-2810-4239-9e6c-575dcdcda868"
ANG=-44; EAVE=5.6; TOTAL=8.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.58, 0.6, 0.62, 1]; ACCENT=[0.15, 0.16, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-75.64815067142857, 39.556714671428566)
FOOTPRINTS=[
 {'gersId': 'fa3b0031-2810-4239-9e6c-575dcdcda868', 'version': 1, 'outline': [[-75.6481664, 39.5567729], [-75.6482317, 39.5567217], [-75.6481881, 39.5566887], [-75.6481627, 39.5567086], [-75.6480896, 39.5566533], [-75.6480498, 39.5566846], [-75.6481664, 39.5567729]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000006d97ec8e7be952c048669a5544c74340c0eecfa07ce952c09c3c1ba842c7434002caf0e97be952c0c146489341c743402cbf677f7be952c07333373a42c743402d38cd4c7ae952c0f15a536a40c743407a4bdea579e952c0ea97e37041c743406d97ec8e7be952c048669a5544c74340",-75.64815067142857,39.556714671428566)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-0.3,8.5,-1.2,3.6,0,0.3,mat='trim'); s.box(-5.5,-0.3,-4.3,3.7,0,0.3,mat='trim')
    s.walls(-0.3,8.5,-1.2,3.6,0,5.6)  # two-bay main block, facade NE v=3.6, ridge u
    s.roof_gable(-0.3,8.5,-1.2,3.6,5.6,8.2,axis="u",over=0.35)
    s.walls(-5.5,-0.3,-4.3,3.7,0,4.6)  # rear wing (footprint west block, Photo p.3)
    s.roof_gable(-5.5,-0.3,-4.3,3.7,4.6,6.9,axis="v",over=0.3)
    s.walls(1.4,3.9,3.6,5.0,0,2.7,mat='trim')  # enclosed one-bay front porch, entrance bay only
    s.roof_shed_v(1.4,3.9,3.6,5.0,3.25,2.75)

def openings(s):
    s.win(((2.0,3.6),(3.1,3.6)),0.5,1.05,0.35,2.6,"door")  # off-center north entrance (behind porch)
    s.win(((5.7,3.6),(6.7,3.6)),0.5,0.95,1.0,2.9)
    for u in (2.55,6.2): s.win(((u-0.5,3.6),(u+0.5,3.6)),0.5,0.95,3.8,5.3)
    s.win(((-0.3,0.75),(-0.3,1.65)),0.5,0.85,6.2,7.7,"gothic")  # pointed-arch attic, north gable
    for u in (1.95,3.35): s.win(((u-0.45,5.0),(u+0.45,5.0)),0.5,0.85,0.8,2.45)  # enclosed porch glazing
    s.win(((3.9,3.9),(3.9,4.8)),0.5,0.85,0.35,2.4,"door")
    for v in (-2.8,0.2): s.win(((-5.5,v+0.45),(-5.5,v-0.45)),0.5,0.85,1.0,2.7); s.win(((-5.5,v+0.45),(-5.5,v-0.45)),0.5,0.85,3.3,4.45)
    s.win(((-3.4,-4.3),(-2.5,-4.3)),0.5,0.85,1.0,2.7)

def refine(s):
    s.chimney(7.9,1.2,7.2,8.6,0.7,mat='accent'); s.chimney(-2.9,-3.4,5.8,7.3,0.7,mat='accent')
    for u in (2.55,6.2):
        s.box(u-0.88,u-0.56,3.58,3.72,3.8,5.3,mat='accent'); s.box(u+0.56,u+0.88,3.58,3.72,3.8,5.3,mat='accent')  # louvered shutters
    s.band(-0.3,8.5,-1.2,3.6,5.35,5.6,mat='trim',off=0.06)
    s.steps(((3.9,3.9),(3.9,4.8)),0.5,w=1.2,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 5.6/ridge 8.2, rear wing eave 4.6/ridge 6.9 from Photos pp.1,3; no Overture height. Total 8.6 = chimney.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
