#!/usr/bin/env python3
"""Drayton United Methodist Church, ND 44, Drayton.
Evidence: Drayton United Methodist Church, ND 44, Drayton. Section 7 + Photos 1-3: yellow Drayton brick, sloped gabled roofs, limestone-coped parapet facade gable (west) with six tall round-arched window bays stepped, 1-story vestibule along west facade with seven rectangular windows, gable chancel east, hip pentagonal meeting room north, square brick corner steeple at south end of facade with pyramidal roof + hexagonal spire, limestone sills/pilaster caps, round-arched stained windows south. Footprint named exact, plan with north projection matches.
Match: certain: score 62.9, Overture name Drayton United Methodist Church. GERS 6389042d-4c00-4065-b2f4-7d55f5c6a1f8 v2, score 62.9, 2.1m from NRHP point, 402.1m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.17737591818182, 48.56324736363637), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='79001773'; NAME='Drayton United Methodist Church'; GERS='6389042d-4c00-4065-b2f4-7d55f5c6a1f8'
ANG=0; EAVE=7.6; TOTAL=16.5
WALL=[0.8, 0.68, 0.48, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.24, 0.3, 0.38, 1]; TEXTURE='brick'
ANCHOR=(-97.17737591818182,48.56324736363637)
FOOTPRINTS=[
 {"gersId": '6389042d-4c00-4065-b2f4-7d55f5c6a1f8', "version": 2, "outline": [[-97.1774505, 48.563299], [-97.1775491, 48.563299], [-97.1775491, 48.5632404], [-97.1774505, 48.5632404], [-97.1774505, 48.5631171], [-97.1772178, 48.5631171], [-97.1772178, 48.5632178], [-97.1772661, 48.5632178], [-97.1772661, 48.563299], [-97.1773231, 48.5633367], [-97.1773945, 48.5633367], [-97.1774505, 48.563299]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c0000002b8a57595b4b58c04c6f7f2e1a484840ca7be6f65c4b58c04c6f7f2e1a484840ca7be6f65c4b58c09ae4ec42184848402b8a57595b4b58c09ae4ec42184848402b8a57595b4b58c0c0289c381448484038d15389574b58c0c0289c381448484038d15389574b58c035c3578517484840208ce953584b58c035c3578517484840208ce953584b58c04c6f7f2e1a484840d2d4fc42594b58c07b91bf6a1b48484061ff756e5a4b58c07b91bf6a1b4848402b8a57595b4b58c04c6f7f2e1a484840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-5.5,11.5,-9,3.5,0,7.6)
    s.roof_gable(-5.5,11.5,-9,3.5,7.6,11.0,axis="u",over=0.35)
    s.walls(-12.8,-5.5,-9,3.5,0,4.2)
    s.box(-12.8,-5.5,-9,3.5,4.2,4.45,mat="roof")
    s.walls(-5.5,3,3.5,9.5,0,5.2)
    s.roof_hip(-5.5,3,3.5,9.5,5.2,7.8,3)
    s.walls(-12.8,-8,-14.4,-9,0,11.5)
    s.pyramid(-10.4,-11.7,3.2,3.2,11.5,14.2)
    s.cone(-10.4,-11.7,1.5,14.2,16.5,mat="roof",seg=6)

def identity(s):
    row(s,((-5.5,-9),(11.5,-9)),[0.2,0.42,0.64,0.86],1.6,2.2,6.8,"arch")
    row(s,((11.5,3.5),(-5.5,3.5)),[0.25,0.55,0.85],1.6,2.2,6.8,"arch")
    row(s,((-12.8,-9),(-12.8,3.5)),[0.15,0.32,0.5,0.68,0.85],1.1,1.4,3.6)
    s.win(((-12.8,-14.4),(-12.8,-9)),0.5,1.7,0.3,3.4,"door")
    s.win(((-12.8,-14.4),(-12.8,-9)),0.5,1.2,8.2,11.0,"arch")
    s.win(((-12.8,-14.4),(-8,-14.4)),0.5,1.2,8.2,11.0,"arch")
    for t,h in [(0.2,8.6),(0.35,9.4),(0.5,10.2),(0.65,9.4),(0.8,8.6)]:
        s.win(((-5.5,-9),(-5.5,3.5)),t,0.9,7.6,h,"arch")

def finish(s):
    s.band(-5.5,11.5,-9,3.5,7.25,7.65,mat="trim",off=0.1)
    s.band(-12.8,-8,-14.4,-9,11.1,11.55,mat="trim",off=0.12)
    s.box(-6.0,-5.0,-3.2,-2.2,11.0,12.2,mat="trim")
    s.steps(((-12.8,-14.4),(-12.8,-9)),0.5,w=2.2,top=0.5,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Nave eave 7.6m, ridge 11m, steeple 16.5m from Photos; Overture height 6.05m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
