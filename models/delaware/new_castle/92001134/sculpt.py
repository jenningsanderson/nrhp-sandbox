#!/usr/bin/env python3
"""Mount Pleasant (Sunnyside Rd. (Rt. 90), Duck Creek Hundred).
Evidence: Built circa 1810, 'two-story, five-bay, gable-roofed brick building with an interior brick chimney stack at either gable end. A one-story, gable-roofed brick kitchen wing abuts the east wall. The house faces north'; 43' x 25' central-passage, whitewashed Flemish-bond front, four-course belt course and watertable, modern one-story gable-roofed open porch at front entry (Sec.7 + cont. p.2). Photo p.1 looking south: 5-bay whitewashed front, belt course, gabled entry porch, lower wing to the east (left) with two front windows. Barn/smokehouse contributing but separate, not modelled.
MATCH: Top candidate exact name 'Mount Pleasant', score 47.5, dist 17.5 m, 175.5 m2. Footprint decomposes in frame u=-38.5deg (SE) as main u-9.11..3.42 x v-2.59..5.43 (12.5x8.0 m, vs text 13.1x7.6 m) plus east wing u3.42..10.24 extending rearward to v-5.55; wing modelled in two lower gabled volumes (front/rear) to fill footprint without exceeding photo wing ridge. Identity confident.
Frame u at -38.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001134"; NAME="Mount Pleasant"; GERS="606e3d80-0b50-410c-aa5a-bc8b70ad90f4"
ANG=-38.5; EAVE=6.2; TOTAL=9.6
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.60747492857142, 39.27723782857142)
FOOTPRINTS=[
 {'gersId': '606e3d80-0b50-410c-aa5a-bc8b70ad90f4', 'version': 2, 'outline': [[-75.6075181, 39.2773272], [-75.6075764, 39.2772708], [-75.6074625, 39.2772003], [-75.6074841, 39.2771794], [-75.6074226, 39.2771413], [-75.6073427, 39.2772186], [-75.6075181, 39.2773272]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000098ce9893e1e652c048252b757fa3434092f41f88e2e652c060110d9c7da34340f8c264aae0e652c07f78a74c7ba34340c295fd04e1e652c0fd0f559d7aa343407c760a03e0e652c07aefb95d79a34340b87deab3dee652c0e46b2ae67ba3434098ce9893e1e652c048252b757fa34340",-75.60747492857142,39.27723782857142)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-9.26,3.57,-2.74,5.58,0,0.3,mat='trim'); s.box(3.42,10.39,-5.7,5.58,0,0.3,mat='trim')
    s.walls(-9.11,3.42,-2.59,5.43,0,6.2)  # main block
    s.roof_gable(-9.11,3.42,-2.59,5.43,6.2,8.7,axis="u",over=0.35)
    s.walls(3.42,10.24,-0.6,5.43,0,3.3)  # one-story east kitchen wing, front part
    s.roof_gable(3.42,10.24,-0.6,5.43,3.3,5.5,axis="u",over=0.3)
    s.walls(3.42,10.24,-5.55,-0.6,0,3.0)  # footprint-only rear wing extension, lower
    s.roof_gable(3.42,10.24,-5.55,-0.6,3.0,4.7,axis="u",over=0.3)
    s.chimney(-8.55,1.42,6.2,9.6,w=0.95); s.chimney(2.9,1.42,6.2,9.6,w=0.95)  # interior stacks at gable ends

def openings(s):
    F=((-9.11,5.43),(3.42,5.43)); R=((3.42,-2.59),(-9.11,-2.59))
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,0.95,1.0,2.9); s.win(R,t,0.95,1.0,2.9)
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(F,t,0.95,3.95,5.7); s.win(R,t,0.95,3.95,5.7)
    s.win(F,0.5,1.1,0.15,2.75,"door"); s.win(R,0.5,1.05,0.15,2.7,"door")  # central passage doors
    Wg=((-9.11,5.43),(-9.11,-2.59))
    for t in (0.3,0.7): s.win(Wg,t,0.85,1.0,2.8); s.win(Wg,t,0.85,3.95,5.65)
    s.win(((10.24,5.43),(10.24,-5.55)),0.22,0.9,0.95,2.55); s.win(((10.24,5.43),(10.24,-5.55)),0.72,1.0,0.15,2.4,"door")
    for t in (0.3,0.7): s.win(((3.42,5.43),(10.24,5.43)),t,0.95,0.95,2.55)  # wing front, Photo p.1
    s.win(((10.24,-5.55),(3.42,-5.55)),0.5,0.9,0.95,2.5)

def refine(s):
    s.band(-9.11,3.42,-2.59,5.43,3.35,3.58,mat='trim',off=0.09)  # four-course belt course
    s.band(-9.11,3.42,-2.59,5.43,0.55,0.78,mat='trim',off=0.09)  # watertable
    s.band(-9.11,3.42,-2.59,5.43,5.92,6.2,mat='trim',off=0.1)  # eave cornice
    # modern gable-roofed open entry porch, Photo p.1
    s.roof_gable(-4.05,-1.65,5.35,7.15,3.05,3.95,axis="v",over=0.15)
    s.column(-3.85,6.95,0.3,3.05,0.09); s.column(-1.85,6.95,0.3,3.05,0.09)
    s.box(-4.0,-1.7,5.43,7.1,0,0.3,mat='trim'); s.steps(((-9.11,5.43),(3.42,5.43)),0.5,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 6.2 m, ridge 8.7 m, chimney tops 9.6 m from two-story proportions in Photo p.1; Overture height 4.79 m is below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
