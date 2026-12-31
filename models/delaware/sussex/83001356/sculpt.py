#!/usr/bin/env python3
"""Milford Railroad Station (DE 36, Milford).
Evidence: NPS Text Section 7 + Photos viewed. Brick 1-story 5-bay modified Italianate station, hip roof extended overhangs, metal flue pipes, 6/6 sash + fanlights under relieving arches, entrance same form, baggage door track side, brick pilasters between openings/corners, small one-opening wing south corner, marble plaque west end. Photo p.1 viewed (long facade + end, deep overhang).
MATCH: top candidate chosen, exact-ish Overture name 'Historic Milford Railroad Station', name-sim 0.84. Long axis NW-SE along tracks (u=-45deg); east-end narrower block read as small wing (side inferred). Anchor unverified.
Frame u at -45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001356"; NAME="Milford Railroad Station"; GERS="c17a631c-e77f-43fb-b460-d8aacc7791da"
ANG=-45; EAVE=4.3; TOTAL=7.6
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.3, 0.3, 0.33, 1]; ACCENT=[0.16, 0.2, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-75.43214128333334, 38.91076213333333)
FOOTPRINTS=[
 {'gersId': 'c17a631c-e77f-43fb-b460-d8aacc7791da', 'version': 2, 'outline': [[-75.4320441, 38.9107419], [-75.4322057, 38.910868], [-75.4322724, 38.9108162], [-75.4321336, 38.9107079], [-75.4321073, 38.9107283], [-75.4320846, 38.9107105], [-75.4320441, 38.9107419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000081fb4b9ca6db52c067ccc9309374434044a91842a9db52c0897c975297744340a93ddb59aadb52c060d50fa0957443402de0af13a8db52c0bb5a931392744340397760a5a7db52c05605b4be92744340bc862a46a7db52c0d9cf62299274434081fb4b9ca6db52c067ccc93093744340",-75.43214128333334,38.91076213333333)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-12.4,7.6,-3.9,4.5,0,0.4,mat='trim')
    s.walls(-12.3,4.7,-3.8,4.4,0,4.3)  # brick 1-story 5-bay station, long axis u (NW-SE)
    s.roof_hip(-12.3,4.7,-3.8,4.4,4.3,7.0,inset=4.2,over=0.75)  # hip, extended overhangs
    s.walls(4.7,7.5,-0.6,4.4,0,3.8)  # small one-opening wing (east end of footprint)
    s.roof_hip(4.7,7.5,-0.6,4.4,3.8,5.6,inset=1.4,over=0.5)
def openings(s):
    for u in (-10.2,-6.8,-3.4,0.0,3.2):
        s.win(((-12.3,4.4),(4.7,4.4)),(u+12.3)/17.0,1.15,1.1,3.6,"arch")  # 6/6 + fanlight, relieving arch
        s.win(((4.7,-3.8),(-12.3,-3.8)),(4.7-u)/17.0,1.15,1.1,3.6,"arch")
    s.win(((-12.3,4.4),(4.7,4.4)),0.5,1.4,0.4,3.7,"arch")  # entrance, same form
    s.win(((4.7,-3.8),(-12.3,-3.8)),0.62,1.9,0.4,3.4,"door")  # baggage door, track side
    s.win(((-12.3,-3.8),(-12.3,4.4)),0.5,1.1,1.1,3.6,"arch")
    s.win(((7.5,-0.6),(7.5,4.4)),0.5,1.0,1.0,3.2,"arch")
    s.win(((4.7,4.4),(7.5,4.4)),0.5,1.0,1.0,3.2,"arch")
def refine(s):
    for u in (-11.9,-8.5,-5.1,-1.7,1.7,4.4):  # brick pilasters between openings + corners
        s.box(u-0.28,u+0.28,4.4,4.62,0.4,4.3,mat='wall'); s.box(u-0.28,u+0.28,-4.02,-3.8,0.4,4.3,mat='wall')
    s.band(-12.3,4.7,-3.8,4.4,3.95,4.3,mat='trim',off=0.1)
    s.box(-12.52,-12.3,-0.9,0.9,1.6,3.1,mat='trim')  # marble commemorative plaque, west end
    for u,v in ((-8.0,0.3),(-2.0,0.3),(2.5,0.3)): s.cyl(u,v,0.14,6.2,7.6,mat='accent',seg=8)  # metal flue pipes
    s.steps(((-5.0,4.4),(-2.8,4.4)),0.5,w=1.8,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3/hip ridge 7.0, flues 7.6 from photo; Overture height 3.41 below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
