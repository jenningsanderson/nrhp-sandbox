#!/usr/bin/env python3
"""Dr. Dawson House (200 SE Front St., Milford).
Evidence: NPS Text Section 7 + Photos viewed. Double 2-story frame Gothic Revival: two mid-19th-c. houses joined, 5-bay center-hall plan on brick foundation, openings/roof at two levels (right/east raised), steep gables + cross gables both sides with lancet windows, 1-story projecting bay west face 4/4 sash + side entrance, porch over middle 3 bays (rounded/chamfered posts, turned balusters, awning), chimney stacks both right-side interior gable ends, 2-story wing (read as east half). Photo p.1 viewed (porch front, west bay right in view, raised east half).
MATCH: REASSIGNED from top e284cbbe (37.7, 2.3m, 121.8m2) to 2nd 168e32e7 (36.4, 3.6m, 148.3m2): Dawson is SE corner of S.E. Front St/Montgomery Ave on 52x60ft lot, so house must front Front St; chosen footprint north edge is ~13m south of Carlisle (205, north side) across the street, top candidate sits a full house-depth (~16m) further south = rear neighbour. Margin only 1.3, setback/corner evidence decisive. Anchor unverified.
Frame u at -5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001355"; NAME="Dr. Dawson House"; GERS="168e32e7-53d2-437b-9b65-d05978cf0992"
ANG=-5; EAVE=6.5; TOTAL=11.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.33, 0.33, 0.36, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-75.42577502500001, 38.9121905)
FOOTPRINTS=[
 {'gersId': '168e32e7-53d2-437b-9b65-d05978cf0992', 'version': 2, 'outline': [[-75.4256885, 38.9122302], [-75.4258548, 38.9122427], [-75.4258629, 38.9121508], [-75.4256939, 38.9121383], [-75.4256885, 38.9122302]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000002272fa7a3edb52c037b68df5c37443400eb67d3441db52c0e341695ec47443401a05775641db52c097827f5bc1744340d4a6a0913edb52c0ebf6a3f2c07443402272fa7a3edb52c037b68df5c3744340",-75.42577502500001,38.9121905)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.5,7.6,-5.3,5.3,0,0.45,mat='roof')  # brick foundation
    s.walls(-7.4,0.0,-5.2,5.2,0,5.7)  # west of the two joined houses (lower)
    s.roof_gable(-7.4,0.0,-5.2,5.2,5.7,8.7,axis="u",over=0.4)
    s.walls(0.0,7.5,-5.2,5.2,0,6.5)  # east house, raised (text: right side higher)
    s.roof_gable(0.0,7.5,-5.2,5.2,6.5,9.7,axis="u",over=0.4)
    # stage-5: cross gables as front/rear projections into main slopes only (was full-depth roofs forming messy overlapping cluster); ridges below main ridges
    s.roof_gable(-5.1,-1.9,0.8,5.7,5.7,8.5,axis="v",over=0.25); s.roof_gable(-5.1,-1.9,-5.7,-0.8,5.7,8.5,axis="v",over=0.25)  # west cross gables
    s.roof_gable(2.2,5.4,0.8,5.7,6.5,9.3,axis="v",over=0.25); s.roof_gable(2.2,5.4,-5.7,-0.8,6.5,9.3,axis="v",over=0.25)  # east cross gables, raised
    s.walls(-8.7,-7.4,-1.3,2.3,0,3.4)  # 1-story projecting bay, west face
    s.roof_shed_u(-8.7,-7.4,-1.3,2.3,3.15,3.65,over=0.2)
def openings(s):
    # stage-5: true 5-bay centre-hall rhythm (was 6 windows + centre door); west level lower, east raised 0.8
    for u in (-5.9,-3.0):
        s.win(((-7.4,5.2),(7.5,5.2)),(u+7.4)/14.9,1.0,1.1,2.9); s.win(((-7.4,5.2),(7.5,5.2)),(u+7.4)/14.9,1.0,3.9,5.4)
    for u in (3.0,5.9):
        s.win(((-7.4,5.2),(7.5,5.2)),(u+7.4)/14.9,1.0,1.4,3.2); s.win(((-7.4,5.2),(7.5,5.2)),(u+7.4)/14.9,1.0,4.7,6.2)
    s.win(((-7.4,5.2),(7.5,5.2)),0.5,1.2,0.45,2.8,"door"); s.win(((-7.4,5.2),(7.5,5.2)),0.5,1.0,3.9,5.4)  # centre bay: door + window above
    s.win(((-5.1,5.72),(-1.9,5.72)),0.5,0.7,6.1,8.1,"gothic"); s.win(((2.2,5.72),(5.4,5.72)),0.5,0.7,6.9,8.9,"gothic")  # front cross-gable lancets
    s.win(((-1.9,-5.72),(-5.1,-5.72)),0.5,0.7,6.1,8.1,"gothic"); s.win(((5.4,-5.72),(2.2,-5.72)),0.5,0.7,6.9,8.9,"gothic")  # rear cross-gable lancets (documented both sides)
    s.win(((-8.7,-1.3),(-8.7,2.3)),0.5,1.6,1.0,2.9)  # bay 4/4 windows
    s.win(((-8.7,-1.3),(-7.4,-1.3)),0.5,1.0,0.45,2.6,"door")  # side entrance
    for v in (-2.8,2.8):  # east side, two regular bays both floors (was upper-only)
        s.win(((7.5,-5.2),(7.5,5.2)),(v+5.2)/10.4,0.95,1.4,3.2); s.win(((7.5,-5.2),(7.5,5.2)),(v+5.2)/10.4,0.95,4.7,6.2)
    for v in (-3.8,4.0):  # west side clear of projecting bay
        s.win(((-7.4,5.2),(-7.4,-5.2)),(5.2-v)/10.4,0.95,1.1,2.9); s.win(((-7.4,5.2),(-7.4,-5.2)),(5.2-v)/10.4,0.95,3.9,5.4)
    for u in (-5.9,-3.0,0.0):  # rear 5-bay rhythm, both floors (was near-blank: 3 upper only)
        s.win(((7.5,-5.2),(-7.4,-5.2)),(7.5-u)/14.9,0.95,1.1,2.9); s.win(((7.5,-5.2),(-7.4,-5.2)),(7.5-u)/14.9,0.95,3.9,5.4)
    for u in (3.0,5.9):
        s.win(((7.5,-5.2),(-7.4,-5.2)),(7.5-u)/14.9,0.95,1.4,3.2); s.win(((7.5,-5.2),(-7.4,-5.2)),(7.5-u)/14.9,0.95,4.7,6.2)
def refine(s):
    # porch over middle three bays, turned balusters, awning overhang
    s.box(-4.6,4.6,5.2,7.3,0,0.45,mat='trim')
    s.roof_shed_v(-4.6,4.6,5.2,7.45,3.75,3.15,over=0.12)
    for u in (-4.35,-2.2,0.0,2.2,4.35): s.column(u,7.15,0.45,3.2,0.11)
    s.rail(((-4.35,7.15),(-0.8,7.15)),0.45,1.35,n=10); s.rail(((0.8,7.15),(4.35,7.15)),0.45,1.35,n=10)
    s.steps(((-1.0,7.3),(1.0,7.3)),0.5,w=1.8,top=0.45,n=2)
    s.chimney(0.25,0.0,7.0,10.6,w=0.85); s.chimney(7.25,0.0,7.5,11.0,w=0.85)  # right-side interior gable-end stacks
    s.band(-7.4,0.0,-5.2,5.2,5.45,5.7,mat='trim',off=0.09)
    s.band(0.0,7.5,-5.2,5.2,6.25,6.5,mat='trim',off=0.09)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"West eave 5.7/ridge 8.7, east raised eave 6.5/ridge 9.7, chimneys 11.0 from photo/text two levels; Overture height 3.29 not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
