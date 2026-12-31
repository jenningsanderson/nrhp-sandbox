#!/usr/bin/env python3
"""Franklin School, 308 Second St. SW, Jamestown.
Evidence: Franklin School (1909-10), 308 Second St SW, Jamestown. Section 7 + Photos 1-3: two-story Classical Revival, cream Roman brick, raised basement, 115x62ft with central rear bay +11ft, combination gabled/hipped/flat asphalt roof, metal cornice, limestone stringcourse, pink sandstone water table, central south bay with metal pediment, stone steps, limestone entrance surround, grouped sliding-sash windows, east/west central gabled bays with pilasters and paired arched window. Footprint 37.0x24.0m matches 115ft length + rear bay.
Match: assumptive nearest 6.3m (score 33.7<34); plan/dims converge with nomination 115x62ft + rear bay. GERS eba372f4-d7a7-41de-b733-171992c684f2 v2, score 33.7, 6.3m from NRHP point, 795.4m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.71213196666666, 46.90797321111111), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='02000474'; NAME='Franklin School'; GERS='eba372f4-d7a7-41de-b733-171992c684f2'
ANG=0; EAVE=9.0; TOTAL=11.5
WALL=[0.85, 0.78, 0.62, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-98.71213196666666,46.90797321111111)
FOOTPRINTS=[
 {"gersId": 'eba372f4-d7a7-41de-b733-171992c684f2', "version": 2, "outline": [[-98.7122239, 46.9080278], [-98.7123741, 46.9080254], [-98.7123676, 46.9078398], [-98.7121376, 46.9078436], [-98.7118873, 46.9078476], [-98.7118938, 46.9080332], [-98.7120388, 46.9080309], [-98.7120398, 46.9080568], [-98.7122248, 46.9080538], [-98.7122239, 46.9080278]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a0000007e7b8d1395ad58c0ee6d44413a7447401e81898997ad58c0fa77222d3a744740b82e466e97ad58c0eb80351834744740209095a993ad58c003f115383474474004fcbf8f8fad58c044e0a35934744740694e03ab8fad58c053d7906e3a744740ebde2f0b92ad58c0f4a0455b3a744740d39c610f92ad58c0887489343b7447409cd9531795ad58c017015f1b3b7447407e7b8d1395ad58c0ee6d44413a744740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-18,18,-14.3,6,0,9)
    s.walls(-7,7,6,9,0,8.2)
    s.roof_hip(-18,18,-14.3,6,9,11.2,7)
    s.box(-7,7,6,9,8.2,8.45,mat="roof")
    s.walls(-4.5,4.5,-14.9,-14.3,0,9.6)
    s.roof_gable(-4.5,4.5,-14.9,-12.5,9.6,11.5,axis="v",over=0.2)

def identity(s):
    row(s,((-18,-14.3),(18,-14.3)),[0.09,0.16,0.23,0.77,0.84,0.91],1.5,2.0,4.6)
    row(s,((-18,-14.3),(18,-14.3)),[0.09,0.16,0.23,0.77,0.84,0.91],1.5,5.6,8.2)
    row(s,((-18,-14.3),(18,-14.3)),[0.09,0.16,0.23,0.77,0.84,0.91],1.3,0.35,1.35)
    s.win(((-4.5,-14.9),(4.5,-14.9)),0.5,2.2,0.4,3.6,"door")
    row(s,((-4.5,-14.9),(4.5,-14.9)),[0.22,0.5,0.78],1.2,5.6,8.2)
    for seg in [((18,6),(18,-14.3)),((-18,-14.3),(-18,6))]:
        row(s,seg,[0.3,0.42,0.58,0.7],1.3,2.0,4.6)
        row(s,seg,[0.3,0.42,0.58,0.7],1.3,5.6,8.2)
        s.win(seg,0.5,1.8,5.8,8.6,"arch")
    row(s,((18,6),(-18,6)),[0.15,0.3,0.7,0.85],1.4,2.0,4.6)
    row(s,((18,6),(-18,6)),[0.15,0.3,0.7,0.85],1.4,5.6,8.2)

def finish(s):
    s.band(-18,18,-14.3,6,8.65,9.05,mat="trim",off=0.12)
    s.band(-18,18,-14.3,6,1.55,1.8,mat="trim",off=0.08)
    s.band(-4.5,4.5,-14.9,-14.3,9.25,9.6,mat="trim",off=0.1)
    s.steps(((-4.5,-14.9),(4.5,-14.9)),0.5,w=3.2,top=0.45,n=3)
    for u in (-10,0,10): s.cyl(u,-4,0.55,10.6,11.5,mat="trim",seg=10)
    s.chimney(5.5,7.5,8.2,10.0,0.8,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m (raised basement + 2 stories), pediment/ridge 11.5m from Photos 1-3; Overture height 6.13m is a mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
