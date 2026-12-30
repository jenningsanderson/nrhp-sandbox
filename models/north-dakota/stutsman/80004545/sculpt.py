#!/usr/bin/env python3
"""Dickey, Alfred E., Free Library, 105 3rd St., SE, Jamestown.
Evidence: Alfred E. Dickey Free Library (1919), First Ave & Third St, Jamestown. Section 7 + Text Photos 1-5 (Photos PDF not digitized): single-story brick Prairie School, horizontal emphasis, central projecting front bay full height crowned by decorated parapet, brick pilasters, stained-glass ribbon windows in terra-cotta surrounds, terra-cotta stringcourse/cornice, three brick stringcourses, side ribbon windows taller than front, basement double-sash, 1972 brick rear addition. South (front) facade photo. Point-in footprint chosen; Overture-named 'Alfred Dickey Library' footprint 51m east rejected (address/point convergence west).
Match: certain: point-in-footprint at First/Third; named footprint east rejected as misplaced POI. GERS 4f05c1ea-c298-4afc-ac1b-af0e11b81cee v2, score 90.0, 0.0m from NRHP point, 453.7m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.707977225, 46.90656393333333), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='80004545'; NAME='Dickey, Alfred E., Free Library'; GERS='4f05c1ea-c298-4afc-ac1b-af0e11b81cee'
ANG=0; EAVE=6.4; TOTAL=7.4
WALL=[0.55, 0.36, 0.28, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.2, 0.32, 0.34, 1]; TEXTURE='brick'
ANCHOR=(-98.707977225,46.90656393333333)
FOOTPRINTS=[
 {"gersId": '4f05c1ea-c298-4afc-ac1b-af0e11b81cee', "version": 2, "outline": [[-98.7081533, 46.9066002], [-98.7081798, 46.9065998], [-98.7081768, 46.9065126], [-98.7080236, 46.906515], [-98.7080229, 46.9064944], [-98.7079195, 46.9064961], [-98.7079202, 46.9065167], [-98.7077735, 46.9065191], [-98.7077765, 46.9066063], [-98.707812, 46.9066057], [-98.7078136, 46.9066534], [-98.708155, 46.9066479], [-98.7081533, 46.9066002]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000007d03386252ad58c006c6b0790b744740052c5ed152ad58c0b3c755760b7447404df2c8c452ad58c0ba34d99a08744740f5b2374250ad58c0ae2afbae087447406c14483f50ad58c0ea002d0208744740d82c978d4ead58c0ccb96f100874474061cb86904ead58c090e33dbd087447406ede38294cad58c084d95fd1087447402618ce354cad58c07d6cdcac0b744740d9edb3ca4cad58c000efd3a70b7447407fea69d14cad58c053e7f6370d744740ee5f596952ad58c059bed3090d7447407d03386252ad58c006c6b0790b744740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-15,15,-7.5,4.5,0,6.4)
    s.box(-15,15,-7.5,4.5,6.4,6.65,mat="roof")
    s.walls(-13,12,4.5,9.5,0,5.2)
    s.box(-13,12,4.5,9.5,5.2,5.45,mat="roof")
    s.walls(-4,4,-8.2,-7.5,0,7.0)

def identity(s):
    row(s,((-15,-7.5),(15,-7.5)),[0.1,0.22,0.78,0.9],2.6,2.6,5.4)
    s.win(((-4,-8.2),(4,-8.2)),0.5,2.0,0.4,3.4,"door")
    row(s,((-4,-8.2),(4,-8.2)),[0.18,0.82],1.4,2.6,5.4)
    row(s,((15,4.5),(15,-7.5)),[0.3,0.55,0.8],2.2,2.4,5.6)
    row(s,((-15,-7.5),(-15,4.5)),[0.25,0.5,0.75],2.2,2.4,5.6)
    row(s,((-15,-7.5),(15,-7.5)),[0.1,0.22,0.78,0.9],1.4,0.5,1.6)
    row(s,((12,9.5),(-13,9.5)),[0.2,0.4,0.6,0.8],1.6,1.8,4.2)

def finish(s):
    s.band(-15,15,-7.5,4.5,6.0,6.45,mat="trim",off=0.14)
    s.band(-15,15,-7.5,4.5,2.15,2.4,mat="trim",off=0.08)
    s.band(-4,4,-8.2,-7.5,6.6,7.05,mat="trim",off=0.1)
    s.box(-1.6,1.6,-8.45,-8.1,7.0,7.4,mat="trim")
    s.steps(((-4,-8.2),(4,-8.2)),0.5,w=3.0,top=0.5,n=3)
    for u in (-14,-8,8,14): s.box(u-0.35,u+0.35,-7.75,-7.4,0,6.4,mat="wall")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m single tall story + raised basement, parapet 7.4m from photo; Overture height 6.28m corroborates.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
