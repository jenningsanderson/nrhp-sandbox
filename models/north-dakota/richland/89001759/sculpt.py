#!/usr/bin/env python3
"""US Post Office--Wahpeton, 620 Dakota Ave., Wahpeton.
Evidence: US Post Office, 620 Dakota Ave, Wahpeton. Section 7 + Photos 1-3: Classical Revival tile brick, dark beige/light brown pressed brick, stone sills/spring blocks/keystones, wood cornice, granite front steps, symmetrical south facade, large arched windows with semi-circular lights, central entrance, one tall story over basement, flat composition roof with parapet, rear loading wing. Footprint point-in T-plan matches.
Match: certain: point-in-footprint score 90. GERS 5cc9597a-bc63-48a2-a6e3-3f2c34f5fcd6 v2, score 90.0, 0.0m from NRHP point, 300.4m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-96.6087012125, 46.264178650000005), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='89001759'; NAME='US Post Office--Wahpeton'; GERS='5cc9597a-bc63-48a2-a6e3-3f2c34f5fcd6'
ANG=0; EAVE=6.6; TOTAL=7.6
WALL=[0.72, 0.6, 0.48, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.2, 0.26, 0.34, 1]; TEXTURE='brick'
ANCHOR=(-96.6087012125,46.264178650000005)
FOOTPRINTS=[
 {"gersId": '5cc9597a-bc63-48a2-a6e3-3f2c34f5fcd6', "version": 2, "outline": [[-96.6087977, 46.2641794], [-96.6088586, 46.2641796], [-96.6088592, 46.2641101], [-96.6085412, 46.2641088], [-96.6085406, 46.2641784], [-96.6086079, 46.2641786], [-96.6086073, 46.2642468], [-96.6087972, 46.2642475], [-96.6087977, 46.2641794]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000052d8a08af62658c072a36da1d0214740dbb80f8af72658c09b221ba3d021474099f7938cf72658c08b05195cce2147403111ca56f22658c0fc4a3151ce21474072d24554f22658c0a1270a99d021474095a58c6ef32658c0cba6b79ad0214740d766086cf32658c04d09d2d6d22147405ef98788f62658c05f46b1dcd221474052d8a08af62658c072a36da1d0214740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-12.2,12.4,-7.7,0,0,6.6)
    s.box(-12.2,12.4,-7.7,0,6.6,6.85,mat="roof")
    s.walls(-7.4,7.2,0,7.6,0,5.6)
    s.box(-7.4,7.2,0,7.6,5.6,5.85,mat="roof")

def identity(s):
    row(s,((-12.2,-7.7),(12.4,-7.7)),[0.12,0.28,0.72,0.88],1.9,2.0,5.8,"arch")
    s.win(((-12.2,-7.7),(12.4,-7.7)),0.5,2.2,0.4,4.2,"door")
    s.win(((-12.2,-7.7),(12.4,-7.7)),0.5,1.8,4.6,6.1,"arch")
    for seg in [((12.4,-7.7),(12.4,0)),((-12.2,0),(-12.2,-7.7))]:
        row(s,seg,[0.35,0.7],1.7,2.0,5.6,"arch")
    row(s,((7.2,7.6),(-7.4,7.6)),[0.25,0.5,0.75],1.6,1.8,4.6)

def finish(s):
    s.band(-12.2,12.4,-7.7,0,6.15,6.65,mat="trim",off=0.14)
    s.band(-12.2,12.4,-7.7,0,1.55,1.85,mat="trim",off=0.08)
    s.steps(((-12.2,-7.7),(12.4,-7.7)),0.5,w=3.4,top=0.6,n=4)
    s.chimney(5,4,5.85,7.8,0.8,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m tall story + raised basement, parapet 7.6m; Overture height 4.17m mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
