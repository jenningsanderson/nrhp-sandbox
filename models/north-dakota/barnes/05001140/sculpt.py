#!/usr/bin/env python3
"""Ladbury Church, 6 mi. E of Dazey on ND 26, N 3 mi. then 0.25 mi. W, Dazey.
Evidence: Ladbury Church, rural Dazey. Section 7 + Photos 1-3: wood-frame shiplap church 42.5ft E-W x 24.3ft N-S, projecting chancel centred south facade, steeple tower near NW corner on west facade with entrance, pointed Gothic windows, hipped skirting, bell stage arched openings, crenellated parapet, octagonal steeple/weathervane, asphalt roof. Footprint polygon-overlap score 45.6, shape with tower/chancel projections matches.
Match: certain: score 45.6 polygon overlap, plan shape converges. GERS 1e53262c-f7bb-46b5-b448-8503bc5fbcce v4, score 45.6, 24.4m from NRHP point, 123.7m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.07516466666668, 47.22605033333334), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='05001140'; NAME='Ladbury Church'; GERS='1e53262c-f7bb-46b5-b448-8503bc5fbcce'
ANG=0; EAVE=5.0; TOTAL=13.5
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.26, 0.34, 0.42, 1]; TEXTURE='clapboard'
ANCHOR=(-98.07516466666668,47.22605033333334)
FOOTPRINTS=[
 {"gersId": '1e53262c-f7bb-46b5-b448-8503bc5fbcce', "version": 4, "outline": [[-98.075182, 47.226068], [-98.075182, 47.225975], [-98.075085, 47.225975], [-98.075085, 47.226108], [-98.075227, 47.226108], [-98.075227, 47.226068], [-98.075182, 47.226068]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000ddcf29c8cf8458c00856d5cbef9c4740ddcf29c8cf8458c0575bb1bfec9c4740e4da5031ce8458c0575bb1bfec9c4740e4da5031ce8458c097ae601bf19c4740ad31e884d08458c097ae601bf19c4740ad31e884d08458c00856d5cbef9c4740ddcf29c8cf8458c00856d5cbef9c4740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-4.7,6,-6,6.4,0,5.0)
    s.roof_gable(-4.7,6,-6,6.4,5.0,8.8,axis="v",over=0.35)
    s.walls(-1.3,3.5,-8.3,-6,0,4.2)
    s.roof_gable(-1.3,3.5,-8.3,-6,4.2,6.8,axis="v",over=0.3)
    s.walls(-4.7,-1.8,3.2,6.4,0,9.5)
    s.pyramid(-3.25,4.8,1.9,1.9,9.5,10.6)
    s.cone(-3.25,4.8,1.35,10.6,13.5,mat="roof",seg=8)

def identity(s):
    s.win(((-4.7,6.4),(-4.7,3.2)),0.5,1.7,0.3,3.3,"door")
    s.win(((-4.7,3.2),(-4.7,-6)),0.35,1.4,2.0,4.6,"gothic")
    row(s,((6,-6),(6,6.4)),[0.25,0.5,0.75],1.3,2.0,4.6,"gothic")
    s.win(((-4.7,6.4),(6,6.4)),0.55,1.8,2.2,5.6,"gothic")
    s.win(((-1.3,-8.3),(3.5,-8.3)),0.5,1.2,1.8,4.0,"gothic")
    s.win(((-4.7,6.4),(-4.7,3.2)),0.5,1.1,6.8,9.2,"gothic")

def finish(s):
    s.band(-4.7,-1.8,3.2,6.4,9.15,9.55,mat="trim",off=0.12)
    s.cone(-3.25,4.8,0.14,13.5,14.1,mat="trim",seg=6)
    s.chimney(4.5,-3,7.8,9.8,0.6,mat="wall")
    s.steps(((-4.7,6.4),(-4.7,3.2)),0.5,w=2.0,top=0.55,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m, ridge 8.8m, steeple 13.5m from Photos.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
