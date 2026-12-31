#!/usr/bin/env python3
"""Lovington Fire Department Building (08000574), 209 S Love St, Lovington.
Evidence read/viewed: 1941-42 one-story International Style fire station/city hall, flat roof/parapet with molded stepping + sky-blue metal band, smooth stucco over concrete brick, original 75x51ft rectangle + rear garage addition, two vehicular bays west facade with FIRE DEP'T panel above, one bay south, 24-light steel casements with transoms west/south, smaller frosted windows north, metal hoods. Photo 1 front elevation viewed.
MATCH: Score 34.8 dist 5.2m; footprint 15.0x9.4m is only the west/front portion of the 75x51ft building, remainder merged into modern Lovington Fire Department footprint east (named alt rejected as modern complex). Modelled front portion with west facade. Anchor vertex-mean.
Frame: u axis 0.0 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='08000574'; NAME='Lovington Fire Department Building'; GERS='404152f9-0c10-4c75-aa4c-f270aa014303'
ANG=0; EAVE=4.6; TOTAL=5.1
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.5, 0.52, 0.54, 1]; ACCENT=[0.08, 0.32, 0.52, 1]; TEXTURE='stucco'
ANCHOR=(-103.3475726,32.94688535)
FOOTPRINTS=[{"gersId": '404152f9-0c10-4c75-aa4c-f270aa014303', "version": 4, "outline": [[-103.3476215, 32.9469533], [-103.347623, 32.9468182], [-103.3475237, 32.9468174], [-103.3475222, 32.9469525], [-103.3476215, 32.9469533]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000bc783f6e3fd659c06d2b07c43579404098158a743fd659c0f920ba56317940406f850bd43dd659c0522404503179404093e8c0cd3dd659c0c72e51bd35794040bc783f6e3fd659c06d2b07c435794040',-103.3475726,32.94688535)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-4.65,4.65,-7.45,7.45,0,4.6)
    flat(s,-4.65,4.65,-7.45,7.45,4.6)
    # Stage 2: openings/features
    for t in (.38,.62): s.win(S(-4.65,-7.45,-4.65,7.45),t,3.0,.05,3.3,mat='trim')
    for t in (.1,.9): s.win(S(-4.65,-7.45,-4.65,7.45),t,1.6,1.4,3.6); s.win(S(-4.65,-7.45,-4.65,7.45),t,1.1,.1,2.6,'door')
    for t in (.25,.55,.85): s.win(S(4.65,-7.45,-4.65,-7.45),t,1.6,1.4,3.6); s.win(S(-4.65,7.45,4.65,7.45),t,1.0,1.7,3.3)
    # Stage 3: materials/refinement
    s.band(-4.65,4.65,-7.45,7.45,4.55,4.95,mat='accent',off=.09)
    s.box(-5.0,-4.65,-3.4,3.4,3.55,4.35,mat='trim')
    for v in (-6.7,6.7): s.box(-5.35,-4.65,v-.8,v+.8,3.6,3.8,mat='accent')
    # Stage 5 fix: molded stepped parapet + FIRE panel; white panel bay doors; hoods
    s.box(-5.0,-4.35,-7.45,7.45,4.6,5.15,mat='wall'); s.box(-5.05,-4.35,-3.6,3.6,5.15,5.65,mat='wall')
    s.box(-5.12,-4.55,-3.55,3.55,3.5,4.4,mat='accent'); s.box(-5.2,-4.6,-3.3,3.3,3.62,4.28,mat='trim')
    for v in (-1.8,1.8):
        for h in (0.85,1.65,2.45): s.box(-4.85,-4.6,v-1.45,v+1.45,h,h+0.09,mat='accent')
    for v in (-6.7,6.7): s.box(-5.5,-4.6,v-.95,v+.95,3.65,3.85,mat='trim')
    for u in (-3.1,0.0,3.1): s.box(u-.95,u+.95,-8.3,-7.4,3.65,3.85,mat='trim')
    s.band(-4.65,4.65,-7.45,7.45,4.6,4.9,mat='wall',off=.1)
    # Stage 6 fix: rear garage addition modelled (split footprint held only the front portion)
    s.walls(4.65,10.6,-6.2,6.2,0,3.9); flat(s,4.65,10.6,-6.2,6.2,3.9)
    s.band(4.65,10.6,-6.2,6.2,3.9,4.22,mat='wall',off=.1)
    s.band(4.65,10.6,-6.2,6.2,4.22,4.38,mat='accent',off=.11)
    s.win(S(5.2,-6.2,10.0,-6.2),.5,3.4,0.05,3.1,mat='trim')
    for h in (0.8,1.6,2.4): s.box(5.9,9.3,-6.38,-6.16,h,h+0.09,mat='accent')
    for t in (.3,.7): s.win(S(10.6,6.2,10.6,-6.2),t,1.4,1.5,3.3); s.win(S(4.65,6.2,10.6,6.2),t,1.1,1.7,3.2)
    for i in range(9): s.box(-5.28,-5.14,-2.9+i*0.72,-2.52+i*0.72,3.82,4.12,mat='accent')
    for v in (-6.7,6.7):
        for dv in (-0.45,0.0,0.45): s.box(-4.82,-4.68,v+dv-0.05,v+dv+0.05,1.45,3.55,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m/total 5.1m from nomination form, photo proportion and Overture height 2.8417046070098877; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
