#!/usr/bin/env python3
"""Seiler Building, 110 First St. E, Jamestown.
Evidence: Seiler Building (1904), 110 First St E, Jamestown. Section 7 + Photos 1-3: rectangular one-story brick, flat roof, rusticated granite foundation/full basement, north front facade with arched doorway (brick pilasters, limestone capitals/keystone) beside large display window with entablature, brick entablature with dentils/frieze/wood cornice on front+west, brick pediment with limestone SEILER tablet and curved limestone coping, wide limestone stair, rear four arched openings, west five rounded-arch windows. Footprint square merged with Memorial Building attached east (1960s); Seiler modelled as west portion, front north.
Match: assumptive nearest 6.2m (score 33.8<34); footprint merged east with Memorial Building. GERS 5510cad3-5b3f-46dc-8dc3-cb962c3ec55c v1, score 33.8, 6.2m from NRHP point, 594.1m2, Overture 2026-12-16.0.
Anchor = footprint ring vertex-mean (-98.70727285000001, 46.9084804), never the NRHP point. Frame u at 0deg from east, v 90deg CCW.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4; separate judge follows). Sculptor pass only, no self-judging."""
import math, sys
from pathlib import Path
REF='86000080'; NAME='Seiler Building'; GERS='5510cad3-5b3f-46dc-8dc3-cb962c3ec55c'
ANG=0; EAVE=5.6; TOTAL=7.2
WALL=[0.5, 0.32, 0.26, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-98.70727285000001,46.9084804)
FOOTPRINTS=[
 {"gersId": '5510cad3-5b3f-46dc-8dc3-cb962c3ec55c', "version": 1, "outline": [[-98.707436, 46.9085879], [-98.7074283, 46.9083677], [-98.7071097, 46.9083729], [-98.7071174, 46.9085931], [-98.707436, 46.9085879]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d600a5a146ad58c04a05ba9b4c744740f430598146ad58c0121f8e6445744740cd0b0b4941ad58c04e092d9045744740afdb566941ad58c085ef58c74c744740d600a5a146ad58c04a05ba9b4c744740',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def make():
    return UVSculptor(PTS,T,_th)
def row(s,seg,ts,w,h0,h1,kind="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,kind)
def massing(s):
    s.walls(-12,1,-12,12,0,5.6)
    s.box(-12,1,-12,12,5.6,5.85,mat="roof")
    s.walls(-10,-1,12,12.6,5.6,6.7)

def identity(s):
    s.win(((-12,12),(1,12)),0.72,1.9,1.2,4.6,"arch")
    s.win(((-12,12),(1,12)),0.32,3.6,1.5,4.4)
    row(s,((-12,-12),(-12,12)),[0.18,0.36,0.54,0.72,0.9],1.4,1.8,4.6,"arch")
    row(s,((1,-12),(-12,-12)),[0.2,0.42,0.64,0.86],1.4,1.8,4.6,"arch")
    s.win(((-12,12),(1,12)),0.32,1.6,0.25,1.1)

def finish(s):
    s.band(-12,1,-12,12,5.05,5.65,mat="trim",off=0.14)
    s.band(-10,-1,12,12.6,6.35,6.75,mat="trim",off=0.1)
    s.box(-7.2,-3.8,12.35,12.75,6.0,6.65,mat="trim")
    s.steps(((-12,12),(1,12)),0.72,w=2.6,top=1.1,n=4)
    s.brackets(((-12,12.15),(1,12.15)),5.05,n=10)

def refine(s):
    # Seiler pediment + limestone tablet, dentilled entablature, entry/display surround
    s.box(-10.6,-0.4,12.15,12.85,5.55,6.15,mat="wall")
    s.box(-9.4,-1.6,12.2,12.9,6.15,6.75,mat="wall")
    s.pyramid(-5.5,12.55,3.9,0.42,6.75,7.45,mat="wall")
    s.box(-7.7,-3.3,12.55,12.98,5.9,6.7,mat="trim")
    s.box(-7.25,-3.75,12.9,13.04,6.08,6.52,mat="accent")
    s.band(-12,1,-12,12.35,4.95,5.6,mat="trim",off=0.2)
    s.brackets(((-11.8,12.42),(0.8,12.42)),4.95,n=17)
    s.brackets(((-12.22,-11.8),(-12.22,11.8)),4.95,n=25)
    for u in (-3.65,-1.15):
        s.box(u-0.34,u+0.34,12.0,12.42,1.0,4.85,mat="wall")
        s.box(u-0.46,u+0.46,12.0,12.5,4.45,4.9,mat="trim")
    s.box(-2.72,-2.08,12.05,12.48,4.55,5.05,mat="trim")
    s.box(-8.35,-3.45,12.02,12.4,4.45,4.95,mat="trim")
    s.band(-12,1,-12,12,0.1,1.1,mat="accent",off=0.12)
    row(s,((1,12),(1,-12)),[0.25,0.5,0.75],1.35,1.8,4.6,"arch")

def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6m raised first floor over basement, pediment 7.2m from Photos.',photo_credit='NRHP nomination Text/Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
