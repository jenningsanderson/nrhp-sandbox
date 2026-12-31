#!/usr/bin/env python3
"""Santa Fe, Prescott and Phoenix Railroad Depot (82004978), Cortez St., Prescott.
Evidence: 1907 Mission Revival depot, plastered concrete 100x35ft, medium pressed-metal gable simulating mission tile, stepped curvilinear gable parapets, 12ft veranda all around with corner arched portals, cross-gable center projecting N5ft/S12ft, 1-story east wing 20x34ft, central double doors, 5 upper windows in recessed panel, semicircular niche, Doric columns, iron railing, PRESCOTT sign north, plain chimneys in E/W gables. North facade photo viewed.
MATCH: score130.9 point-in + name-sim0.63; 816m2 incl veranda/wing. identity confident: point-in + name; second Santa Fe Depot footprint nearby rejected as duplicate/merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 10.4deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="82004978"; NAME="Santa Fe, Prescott and Phoenix Railroad Depot"; GERS="eb6f31ca-7bc7-4b0b-8019-96809d765650"
ANG=10.4; EAVE=7.0; TOTAL=9.8
WALL=[0.9, 0.85, 0.74, 1]; ROOF=[0.6, 0.32, 0.22, 1]; ACCENT=[0.22, 0.34, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-112.46854972,34.54542613)
FOOTPRINTS=[{'gersId': 'eb6f31ca-7bc7-4b0b-8019-96809d765650', 'version': 2, 'outline': [[-112.4684992, 34.5455052], [-112.4689108, 34.5454423], [-112.4688718, 34.5452692], [-112.4684633, 34.5453317], [-112.4684802, 34.5454069], [-112.4683598, 34.5454253], [-112.4683729, 34.5454837], [-112.4684903, 34.5454657], [-112.4684992, 34.5455052]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f08c11e4fb1d5cc023e6481dd345414070af71a2021e5cc0712da40dd145414011c1ddfe011e5cc00fc29261cb45414014387e4dfb1d5cc06d7cdc6dcd454140b5746094fb1d5cc0a241afe4cf454140b6f0619bf91d5cc09bf4087fd04541404bf553d2f91d5cc02300ee68d2454140913fbdbefb1d5cc07d4befd1d1454140f08c11e4fb1d5cc023e6481dd3454140",-112.46854972,34.54542613)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 1: footprint lock + massing
    s.walls(-29.0,3.0,-8.0,4.5,0,EAVE); s.roof_gable(-29.0,3.0,-8.0,4.5,EAVE,9.6,axis='u',over=0.4)
    s.walls(-16.0,-5.0,-11.7,7.8,0,EAVE); s.roof_gable(-16.0,-5.0,-11.7,7.8,EAVE,9.8,axis='v',over=0.35)
    s.walls(6.0,17.1,-3.2,3.3,0,3.8); s.roof_gable(6.0,17.1,-3.2,3.3,3.8,5.4,axis='u',over=0.3)
    for v0,v1 in ((-11.7,-8.0),(4.5,7.8)): s.box(-32.2,6.0,v0,v1,3.7,3.95,mat='roof')
    for u0,u1 in ((-32.2,-29.0),(3.0,6.0)): s.box(u0,u1,-11.7,7.8,3.7,3.95,mat='roof')
    for u in (-31.5,-25,-19,-2,5.3):
     s.column(u,-11.2,0,3.7,0.16); s.column(u,7.3,0,3.7,0.16)
    for v in (-8,-2,3):
     s.column(-31.7,v,0,3.7,0.16); s.column(5.5,v,0,3.7,0.16)
    # Stage 2: openings/features
    S=((-5.0,-11.7),(-16.0,-11.7)); N=((-16.0,7.8),(-5.0,7.8))
    W_(S,0.5,1.9,0.15,3.2,'door'); W_(N,0.5,1.9,0.15,3.2,'door')
    for t in (0.22,0.36,0.5,0.64,0.78): W_(S,t,0.9,4.6,6.4); W_(N,t,0.9,4.6,6.4)
    W_(S,0.5,0.8,7.8,8.7,'disc'); W_(N,0.5,0.8,7.8,8.7,'disc')
    for seg in (((-29.0,-8.0),(-16.0,-8.0)),((-5.0,-8.0),(3.0,-8.0)),((-16.0,4.5),(-29.0,4.5)),((3.0,4.5),(-5.0,4.5))):
     for t in (0.25,0.55,0.85): W_(seg,t,0.95,1.1,3.1); W_(seg,t,0.95,4.6,6.4)
    for seg in (((-32.2,-11.7),(-32.2,-8.0)),((6.0,-11.7),(6.0,-8.0)),((-32.2,7.8),(-32.2,4.5)),((6.0,7.8),(6.0,4.5))):
     W_(seg,0.5,1.8,0.15,3.5,'arch')
    EW=((17.1,-3.2),(17.1,3.3)); ES=((17.1,-3.2),(6.0,-3.2))
    for t in (0.3,0.7): W_(EW,t,0.95,1.0,2.8); W_(ES,t,0.95,1.0,2.8)
    # Stage 3: materials/refinement
    for u in (-29.2,3.2):
     s.box(u-0.25,u+0.25,-8.2,4.7,7.0,7.7,mat='wall'); s.box(u-0.25,u+0.25,-5.5,2.0,7.7,8.5,mat='wall'); s.box(u-0.25,u+0.25,-3.2,-0.3,8.5,9.4,mat='wall')
    for v in (-11.9,8.0):
     s.box(-16.2,-4.8,v-0.25,v+0.25,7.0,7.7,mat='wall'); s.box(-14.5,-6.5,v-0.25,v+0.25,7.7,8.5,mat='wall'); s.box(-12.2,-8.8,v-0.25,v+0.25,8.5,9.5,mat='wall')
    s.chimney(-28.6,-1.7,8.4,10.0,0.7); s.chimney(2.6,-1.7,8.4,10.0,0.7)
    s.box(-13.5,-7.5,7.85,8.05,6.55,7.05,mat='accent')
    s.rail(((-32.0,-11.5),(5.8,-11.5)),3.95,4.75,n=24); s.rail(((-32.0,7.6),(5.8,7.6)),3.95,4.75,n=24)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.8m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
