#!/usr/bin/env python3
"""Elizabeth Apartments, 402 Second Ave. NW, Jamestown.
Evidence: Elizabeth Apartments, 402 Second Ave NW, Jamestown. Section 7 + Photo 1 (view NE): 2.5-story rectangular, 60x140ft, Hebron tile stucco light tan upper/darker raised basement, red pressed brick trim, corner quoining, brick courses, flat roof cast-stone parapet cap, recessed entries centre of symmetrical facades, regular double-hung windows. Footprint 42.8x18.9m = 140x62ft exact.
Match: certain: score 38, footprint dims = nomination 60x140ft. GERS fc05f464-1971-469b-b46e-a28600ac0fa7 v2, score 38.0, 2.0m from NRHP point, 765.3m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.709708, 46.9118426), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='86000871'; NAME='Elizabeth Apartments'; GERS='fc05f464-1971-469b-b46e-a28600ac0fa7'
ANG=0; EAVE=10.2; TOTAL=10.8
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE='ashlar'
ANCHOR=(-98.709708,46.9118426)
FOOTPRINTS=[
 {"gersId": 'fc05f464-1971-469b-b46e-a28600ac0fa7', "version": 2, "outline": [[-98.709432, 46.9119282], [-98.7099896, 46.9119191], [-98.709984, 46.911757], [-98.7094264, 46.9117661], [-98.709432, 46.9119282]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000019af795567ad58c06ba63110ba7447400220387870ad58c0838cdbc3b9744740bb2bbb6070ad58c015731074b4744740d1bafc3d67ad58c0fd8c66c0b474474019af795567ad58c06ba63110ba744740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-21,21,-9,9,0,10.2)
    s.box(-21,21,-9,9,10.2,10.45,mat="roof")

def identity(s):
    for seg in [((-21,-9),(21,-9)),((21,9),(-21,9))]:
        row(s,seg,[0.08,0.17,0.26,0.35,0.65,0.74,0.83,0.92],1.2,1.0,2.8)
        row(s,seg,[0.08,0.17,0.26,0.35,0.65,0.74,0.83,0.92],1.2,4.0,6.2)
        row(s,seg,[0.08,0.17,0.26,0.35,0.65,0.74,0.83,0.92],1.2,7.2,9.4)
        s.win(seg,0.5,2.0,0.4,3.6,"door")
        row(s,seg,[0.44,0.56],1.0,4.0,6.2)
        row(s,seg,[0.44,0.56],1.0,7.2,9.4)
    for seg in [((21,-9),(21,9)),((-21,9),(-21,-9))]:
        row(s,seg,[0.25,0.5,0.75],1.2,4.0,6.2)
        row(s,seg,[0.25,0.5,0.75],1.2,7.2,9.4)

def finish(s):
    s.band(-21,21,-9,9,9.9,10.35,mat="trim",off=0.12)
    s.band(-21,21,-9,9,3.25,3.5,mat="wall",off=0.08)
    for u in (-21,21):
        for v in (-9,9): s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,10.2,mat="wall")
    s.steps(((-21,-9),(21,-9)),0.5,w=2.6,top=0.5,n=3)
    s.steps(((21,9),(-21,9)),0.5,w=2.6,top=0.5,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.2m raised basement + 2.5 stories, parapet 10.8m; Overture height 6.92m is a mean.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
