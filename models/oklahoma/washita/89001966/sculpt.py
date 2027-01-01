#!/usr/bin/env python3
"""Cordell Carnegie Public Library (89001966), 105 E. First St., Cordell.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1911 red-brick one-story Mission/Spanish Colonial Revival Carnegie library (now Washita County Museum), decorative brickwork, cast-concrete ornament, stained-glass arched windows, curvilinear mission parapets on east/west walls rising almost to ridge with external-wall chimneys and scrolled iron tie-rod ends, low hipped roof wide overhang exposed rafters (red tile replaced by composition shingles 1950s), first floor raised half-story over basement, symmetrical facade, pilaster-accented entrance, compound arches, white bands. Photos 1-2 viewed (front facing north camera, west elevation).
MATCH: score 90.0 point-in-footprint, margin 67.2; Overture name 'Washita County Museum' confirms identity (library's current use); 18.0x12.1m rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 1.1deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89001966"; NAME='Cordell Carnegie Public Library'; GERS="237c8ba9-9778-402c-98b6-05a2d6bf85a6"
ANG=1.1; EAVE=5.4; TOTAL=8.6
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-98.98971970,35.29259130)
FOOTPRINTS=[
 {'gersId': '237c8ba9-9778-402c-98b6-05a2d6bf85a6', 'version': 2, 'outline': [[-98.9896222, 35.2926477], [-98.9898199, 35.2926445], [-98.9898172, 35.2925349], [-98.9896195, 35.2925381], [-98.9896222, 35.2926477]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000051195af855bf58c0f45fd67a75a5414085db903559bf58c0596dfe5f75a541402cc13d2a59bf58c025389ac871a54140f8fe06ed55bf58c0c02a72e371a5414051195af855bf58c0f45fd67a75a54140",-98.98971970,35.29259130)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # massing
    s.walls(-9.1,9.1,-6.2,6.2,0,5.4)
    s.roof_hip(-9.1,9.1,-6.2,6.2,5.4,7.45,3.6,over=0.42)  # stage5: overhang no longer heavy slab
    for sgn in (-1,1):  # curvilinear Mission parapets as stepped scroll tiers, rising to ridge
        for hw,top in ((3.4,6.1),(2.7,6.9),(1.9,7.6),(1.05,8.15)):
            s.box(sgn*9.1-0.28,sgn*9.1+0.28,-hw,hw,5.0,top,mat='wall')
        s.win(((sgn*9.38,-2.6),(sgn*9.38,2.6)),0.5,1.15,6.9,8.05,'disc')  # scroll medallion
    # openings/features
    s.win(((9.1,-6.2),(-9.1,-6.2)),0.5,1.75,1.3,4.15,'arch')  # stage5: compound-arch entry
    for t in (0.2,0.8): s.win(((9.1,-6.2),(-9.1,-6.2)),t,2.25,1.85,4.75,'arch')
    for t in (0.055,0.945): s.win(((9.1,-6.2),(-9.1,-6.2)),t,1.05,1.95,4.45,'arch')  # symmetrical outer stained-glass arches
    for t in (0.25,0.5,0.75): s.win(((-9.1,6.2),(9.1,6.2)),t,1.5,1.9,4.6,'arch')
    for t in (0.25,0.5,0.75):  # regular side arches, none oversized
        s.win(((-9.1,6.2),(-9.1,-6.2)),t,1.05,1.95,4.45,'arch'); s.win(((9.1,-6.2),(9.1,6.2)),t,1.05,1.95,4.45,'arch')
    for t in (0.15,0.35,0.65,0.85): s.win(((9.1,-6.2),(-9.1,-6.2)),t,0.95,0.35,1.15)
    # materials/refinement
    s.band(-9.1,9.1,-6.2,6.2,1.25,1.55,mat='trim',off=0.1); s.band(-9.1,9.1,-6.2,6.2,4.95,5.35,mat='trim',off=0.1)
    s.chimney(-9.1,0,7.9,8.6,0.62); s.chimney(9.1,0,7.9,8.6,0.62)  # external-wall chimneys integrated in parapet
    for u in (-1.5,1.5): s.box(u-0.36,u+0.36,-6.52,-6.15,1.2,5.0,mat='wall')
    s.box(-1.9,1.9,-6.5,-6.15,4.75,5.15,mat='trim')
    s.steps(((9.1,-6.2),(-9.1,-6.2)),0.5,w=2.2,top=1.3,n=5)
    s.brackets(((9.1,-6.2),(-9.1,-6.2)),5.35,n=12); s.brackets(((-9.1,6.2),(9.1,6.2)),5.35,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.6m from nomination storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
