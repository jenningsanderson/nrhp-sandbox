#!/usr/bin/env python3
"""Warner Robins Depot (07001336), 1st St., Warner Robins.
Evidence: 1943-44 one-story rectangular brick passenger/freight depot, hip asphalt-shingle roof, 6/6 wood windows, freight/passenger doors with transoms, projecting office bay on rail (east) side, integral covered passenger concourse at south end on six paired brick columns, three large batten sliding freight doors at north end, paired 6/6 windows flanking waiting-room entrances, four-light fixed round windows, concrete loading platform. Photos 1-2 viewed (concourse/trackside, long low hip roof).
MATCH: score 39.7 (>=34), dist 0.3 m, margin 39.7; 46.1x10.2 m rectangle matches depot+concourse. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -74deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07001336"; NAME='Warner Robins Depot'; GERS="a2f32a01-aef3-4c33-930f-4d54d882a898"
ANG=-74; EAVE=3.9; TOTAL=6.1
WALL=[0.44, 0.22, 0.16, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-83.60013763,32.6201059)
FOOTPRINTS=[
 {'gersId': 'a2f32a01-aef3-4c33-930f-4d54d882a898', 'version': 2, 'outline': [[-83.600259, 32.6202931], [-83.6001204, 32.6198931], [-83.6000163, 32.6199187], [-83.6001548, 32.6203187], [-83.600259, 32.6202931]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c88b9a46ae654c09c37a9c3654f404065ea645f68e654c00ec237a8584f40404864c4aa66e654c0e456f77e594f404065a2adef68e654c072cc689a664f40404c88b9a46ae654c09c37a9c3654f4040",-83.60013763,32.6201059)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-23.1,13.5,-5.1,5.1,0,3.9)
    s.roof_hip(-23.1,23.1,-5.1,5.1,3.9,6.1,5.4,over=0.75)
    # Openings/features
    W=((-23.1,-5.1),(13.5,-5.1)); E=((13.5,5.1),(-23.1,5.1))
    s.win(W,0.12,3.6,0.1,3.35,'door')  # large sliding freight door
    for t in (0.34,0.72):
        s.win(W,t,1.1,0.2,3.15,'door')
        s.win(W,t-0.06,1.2,0.95,3.2); s.win(W,t+0.06,1.2,0.95,3.2)
    s.win(W,0.53,1.4,0.95,3.2)
    for t in (0.24,0.44,0.62,0.82): s.win(W,t,1.05,1.6,2.65,'disc')
    s.win(E,0.12,3.6,0.1,3.35,'door')
    for t in (0.34,0.72):
        s.win(E,t,1.1,0.2,3.15,'door')
        s.win(E,t-0.06,1.2,0.95,3.2); s.win(E,t+0.06,1.2,0.95,3.2)
    N=((-5.1,-23.1),(5.1,-23.1)); Nf=((-23.1,-5.1),(-23.1,5.1))
    s.win(Nf,0.5,3.6,0.1,3.35,'door')
    # Materials/refinement
    s.box(-3.2,1.2,5.1,6.15,0,3.5,mat='wall')  # projecting office bay, east
    s.roof_hip(-3.2,1.2,5.1,6.15,3.5,4.35,1.6,over=0.25)
    s.win(((-3.2,6.15),(1.2,6.15)),0.5,2.4,1.15,2.95)
    for u in (14.5,17.5,20.5,22.6):
        s.box(u-0.3,u+0.3,-5.0,-4.4,0,3.9,mat='wall'); s.box(u-0.3,u+0.3,4.4,5.0,0,3.9,mat='wall')
    s.box(13.5,23.1,-5.1,5.1,0,0.4,mat='trim')  # concourse platform
    s.box(-23.1,-8,5.1,6.4,0,0.55,mat='trim')  # loading platform
    s.band(-23.1,13.5,-5.1,5.1,3.55,3.9,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.1m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
