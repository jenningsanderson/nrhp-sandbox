#!/usr/bin/env python3
"""Gingras House and Trading Post, NE of Walhalla off ND 32, Walhalla.
Evidence: Gingras House and Trading Post, NE of Walhalla off ND 32. Section 7 + Photos 1-3: both 1.5 stories, square-hewn oak logs dovetailed, high-pitched roof originally cedar shingles, house double-hung windows, slant sash at verges, boxed cornices, rear addition. Two similar footprints (house + trading post); nearest modelled as house principal, trading post excluded. Front south-east (-v), u NE along ridge.
Match: assumptive nearest 14.6m (score 25.4); two log buildings, house principal chosen. GERS 3b754a40-2e29-470f-a09b-c7548ef962d1 v4, score 25.4, 14.6m from NRHP point, 112.7m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-97.89130975, 48.93678), never the NRHP point. Frame u at 28deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='75001305'; NAME='Gingras House and Trading Post'; GERS='3b754a40-2e29-470f-a09b-c7548ef962d1'
ANG=28; EAVE=3.6; TOTAL=7.6
WALL=[0.58, 0.48, 0.38, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.2, 0.18, 0.16, 1]; TEXTURE='clapboard'
ANCHOR=(-97.89130975,48.93678)
FOOTPRINTS=[
 {"gersId": '3b754a40-2e29-470f-a09b-c7548ef962d1', "version": 4, "outline": [[-97.891242, 48.936842], [-97.891426, 48.936776], [-97.891377, 48.936718], [-97.891194, 48.936784], [-97.891242, 48.936842]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000096b4e21b0a7958c076c24b70ea7748407633a31f0d7958c0bfd6a546e877484006da1d520c7958c08ac91b60e67748400d198f52097958c042b5c189e877484096b4e21b0a7958c076c24b70ea774840',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-7.6,7.6,-3.6,3.6,0,3.6)
    s.roof_gable(-7.6,7.6,-3.6,3.6,3.6,7.4,axis="u",over=0.4)
    s.walls(3.5,7.6,3.6,5.2,0,2.8)
    s.roof_shed_v(3.5,7.6,3.6,5.2,3.6,2.9)

def identity(s):
    row(s,((-7.6,-3.6),(7.6,-3.6)),[0.15,0.38,0.62,0.85],1.0,1.2,2.9)
    s.win(((-7.6,-3.6),(7.6,-3.6)),0.5,1.1,0.2,2.5,"door")
    row(s,((7.6,3.6),(-7.6,3.6)),[0.25,0.55,0.85],1.0,1.2,2.9)
    s.win(((-7.6,3.6),(-7.6,-3.6)),0.5,0.9,4.2,5.8)
    s.win(((7.6,-3.6),(7.6,3.6)),0.5,0.9,1.2,2.9)

def finish(s):
    s.chimney(-6.2,0,6.2,8.2,0.7,mat="wall")
    s.band(-7.6,7.6,-3.6,3.6,3.35,3.65,mat="trim",off=0.08)
    for u in (-7.6,7.6):
        for v in (-3.6,3.6): s.box(u-0.28,u+0.28,v-0.28,v+0.28,0,3.6,mat="wall")

def refine(s):
    # Square-hewn log construction: log courses, dovetail corners, slant sash, boxed cornice
    for i in range(8):
        h=0.28+i*0.42
        s.band(-7.6,7.6,-3.6,3.6,h,h+0.13,mat="trim" if i%2 else "accent",off=0.07)
    for u in (-7.6,7.6):
        for v in (-3.6,3.6):
            for i in range(6):
                s.box(u-0.42,u+0.42,v-0.3,v+0.3,0.25+i*0.56,0.68+i*0.56,mat="wall")
    s.band(-7.75,7.75,-3.75,3.75,3.55,3.95,mat="trim",off=0.14)
    s.win(((-7.6,3.6),(-7.6,-3.6)),0.28,0.8,3.95,5.15)
    s.win(((-7.6,3.6),(-7.6,-3.6)),0.72,0.8,3.95,5.15)
    s.win(((7.6,-3.6),(7.6,3.6)),0.5,0.9,4.2,5.8)
    for i in range(4):
        s.box(-7.9,7.9,-3.95+i*0.82,-3.72+i*0.82,3.85+i*0.9,4.02+i*0.9,mat="trim")
        s.box(-7.9,7.9,3.72-i*0.82,3.95-i*0.82,3.85+i*0.9,4.02+i*0.9,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m 1.5-story log house, ridge 7.6m from Photos 1-3.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
