#!/usr/bin/env python3
"""Brick Hotel (The Circle, Georgetown). Evidence: NPS Text Sec.7 + Photos 1-3 exterior viewed. 1836 seven-bay double-pile 2-story-and-attic red brick Flemish bond, slate gable roof, 4 dormers front (pedimented arched) + 4 rear plain, double end chimneys with curtain walls, modern flat verandah/portico roof on tall columns, centre Greek Revival door, rear 1-story kitchen wing + larger 1930s wing. MATCH: REASSIGNED from top point-in candidate Family Court to named candidate The Brick Hotel (score 24.5 dist 36.7 area 721.7); rectangle merges main+rear wing. Anchor unverified.
Frame u at 45 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000644"; NAME="Brick Hotel"; GERS="823f582e-d576-4ea9-9ef6-bf4dc237c5e3"
ANG=45; EAVE=7.2; TOTAL=10.8
WALL=[0.55, 0.27, 0.2, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.13, 0.16, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.386224125, 38.6895267)
FOOTPRINTS=[
 {'gersId': '823f582e-d576-4ea9-9ef6-bf4dc237c5e3', 'version': 2, 'outline': [[-75.3859897, 38.6895941], [-75.3861423, 38.689711], [-75.3864586, 38.6894593], [-75.3863059, 38.6893424], [-75.3859897, 38.6895941]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f185240eb4d852c0dd81959e445843408b86318eb6d852c082583673485843408210dabcbbd852c027b6cc33405843401eb0613cb9d852c082df2b5f3c584340f185240eb4d852c0dd81959e44584340",-75.386224125,38.6895267)
T,_th=uv_transform(ANG)
def _sculptor(): return UVSculptor(PTS,T,_th)

def massing(s):
    s.box(2.8,19.4,-9.6,7.4,0,0.4,mat='trim')
    s.walls(3,19,-6,7,0,7.2)  # seven-bay double-pile main block, front SE (v-), NE end of footprint
    s.roof_gable(3,19,-6,7,7.2,10.8,axis="u",over=0.4)  # slate gable
    s.box(3,19,-9.4,-6,0,0.6,mat='trim')  # portico deck
    s.box(2.8,19.2,-9.6,-5.8,6.95,7.3,mat='roof')  # modern flat verandah roof
    s.walls(-19,3,-1,8,0,3.9)  # rear 1-story kitchen + 1930s wing, SW portion of rectangle
    s.box(-19.2,3.2,-1.2,8.2,3.9,4.15,mat='roof')  # flat wing roof/parapet
    s.box(11,19,7,9.4,3.1,3.35,mat='roof')  # drive-in banking canopy, NW side Photo 2
def openings(s):
    for u in (5,7,9,11,13,15,17):  # seven bays, both floors
        s.win(((u-0.85,-6.05),(u+0.85,-6.05)),0.5,0.95,1.0,2.9)
        s.win(((u-0.85,-6.05),(u+0.85,-6.05)),0.5,0.95,4.2,6.2)
    s.win(((10.1,-6.05),(11.9,-6.05)),0.5,1.5,0.6,3.1,"door")  # centre Greek Revival door
    for u in (3,19):  # gable ends
        for v in (-3.5,0.5,4.5):
            s.win(((u,v-0.8),(u,v+0.8)),0.5,0.9,1.0,2.9); s.win(((u,v-0.8),(u,v+0.8)),0.5,0.9,4.2,6.2)
        s.win(((u,-0.3),(u,1.3)),0.5,0.8,7.8,9.4)
    for u in (-16,-11,-6,-1):  # rear wing front, shuttered windows Photo 1/3
        s.win(((u-0.9,-1.05),(u+0.9,-1.05)),0.5,1.05,1.0,2.8)
    s.win(((-3.9,-1.05),(-2.1,-1.05)),0.5,1.2,0.3,2.7,"door")
    for u in (-14,-8,-2): s.win(((u-0.9,8.05),(u+0.9,8.05)),0.5,1.0,1.0,2.8)
def refine(s):
    for u in (3.6,6.7,9.8,12.9,16.0,18.6): s.column(u,-9.15,0.6,6.95,0.24)  # tall portico columns
    for u in (5.5,9.0,13.0,16.5):
        s.dormer(u,-4.6,'S',7.7,w=1.15,h=1.55,depth=1.5)  # ornate pedimented front dormers
        s.dormer(u,5.6,'N',7.7,w=1.05,h=1.4,depth=1.4)  # plain rear dormers
    for u in (3.45,18.55):  # double end chimneys joined by curtain wall at ridge
        s.chimney(u,-3.2,8.0,11.7,w=0.95,mat='wall'); s.chimney(u,4.2,8.0,11.7,w=0.95,mat='wall')
        s.box(u-0.35,u+0.35,-3.2,4.2,10.35,11.35,mat='wall')
    s.band(3,19,-6,7,6.85,7.2,mat='trim',off=0.09)
    s.band(-19,3,-1,8,3.55,3.9,mat='trim',off=0.08)
    s.column(11.4,9.1,0,3.1,0.13); s.column(18.6,9.1,0,3.1,0.13)  # drive-in canopy posts
    s.steps(((10,-9.4),(12,-9.4)),0.5,w=2.4,top=0.6,n=3)

def build():
    s=_sculptor(); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 7.2 m (2 story + attic), ridge 10.8 m, portico flat roof 7.3 m, 1-story rear wing 4.0 m, from Photos 1-3 vs 16 m seven-bay front. Overture height 6.12 m below ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
