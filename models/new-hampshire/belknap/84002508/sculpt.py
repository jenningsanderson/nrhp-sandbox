#!/usr/bin/env python3
"""Bay Meeting House and Vestry (84002508), Upper Bay and Steele Rds., Sanbornton.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
Wooden Bay Meetinghouse, rectangular gable church main gable east to Upper Bay Rd, 2-stage belfry astride east ridge; granite foundation clapboard corner/sillboards, pedimented box cornice east, close verges west; east 3 bays 2 stories identical entries north/south bays, central + upper 12/8 shuttered windows, blind semielliptical pediment arch; north/south 4 tall double 1/1 windows Gothic blind louvers above; west 2 tall double 19/19 colored-glass windows, 2 attic 12/8, exterior brick chimney; belfry base blank, open upper stage railing corner pyramids semielliptical arches, parapet pyramids. Vestry separate west building in Photo 1 not in matched footprint, not modelled. Photo 1 east viewed.
MATCH: CONFIDENT exact-name candidate 425da11a score50 name-sim1.00 area335m2 class church (dist51.3m NRHP point offset); vestry is second contributing building outside footprint, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 108deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84002508"; NAME="Bay Meeting House and Vestry"; GERS="425da11a-4024-43e2-bc54-06d2d3d8c8c5"
ANG=108; EAVE=6.0; TOTAL=15.5
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.82, 0.8, 0.76, 1]; TEXTURE="clapboard"
ANCHOR=(-71.536598575, 43.537761575000005)
FOOTPRINTS=[{'gersId': '425da11a-4024-43e2-bc54-06d2d3d8c8c5', 'version': 2, 'outline': [[-71.5364291, 43.5377354], [-71.536482, 43.5378546], [-71.5367681, 43.5377878], [-71.5367151, 43.5376685], [-71.5364291, 43.5377354]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000db47b8da54e251c064737a83d4c44540223999b855e251c06880666bd8c445404fc296685ae251c009980a3bd6c445403d714a8a59e251c071cb4752d2c44540db47b8da54e251c064737a83d4c44540",-71.536598575,43.537761575000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7,7,-12.1,12.1,0,6.0)
    s.roof_gable(-7,7,-12.1,12.1,6.0,9.6,axis='v',over=0.35)
    s.walls(-2.1,2.1,-12.3,-8.1,8.4,11.0)  # belfry base east (-v)
    # east front -v
    for t in (0.18,0.82):
        s.win(((-7,-12.1),(7,-12.1)),t,1.35,0.4,3.1,'door')
        s.win(((-7,-12.1),(7,-12.1)),t,1.15,3.9,5.7)
    s.win(((-7,-12.1),(7,-12.1)),0.5,1.15,1.3,3.4); s.win(((-7,-12.1),(7,-12.1)),0.5,1.15,3.9,5.7)
    for seg in [((-7,-12.1),(-7,12.1)),((7,-12.1),(7,12.1))]:
        for t in (0.16,0.39,0.62,0.85): s.win(seg,t,1.45,1.5,5.0,'arch')
    for t in (0.32,0.68):
        s.win(((-7,12.1),(7,12.1)),t,1.5,1.4,5.0,'arch')
        s.win(((-7,12.1),(7,12.1)),t,1.0,6.6,8.2)
    s.walls(-1.8,1.8,-12.0,-8.4,11.0,13.6)
    for seg in [((-1.8,-12),(1.8,-12)),((-1.8,-8.4),(1.8,-8.4)),((-1.8,-12),(-1.8,-8.4)),((1.8,-12),(1.8,-8.4))]:
        s.win(seg,0.5,1.5,11.5,13.3,'arch')
    s.band(-7,7,-12.1,12.1,5.65,6.05,mat='trim',off=0.1)
    s.band(-1.8,1.8,-12,-8.4,13.35,13.75,mat='trim',off=0.14)
    s.box(-1.95,1.95,-12.15,-8.25,13.75,14.35,mat='wall')  # parapet
    for u in (-1.8,1.8):
        for v in (-12.0,-8.4): s.cone(u,v,0.32,14.35,15.5,mat='trim',seg=4)
    for seg in [((-1.8,-12),(1.8,-12)),((-1.8,-8.4),(1.8,-8.4))]: s.rail(seg,11.0,11.75,n=7)
    s.chimney(0,12.45,0,8.6,w=0.95,mat='accent')
    s.steps(((-7,-12.1),(7,-12.1)),0.18,w=1.8,top=0.4,n=2)
    s.steps(((-7,-12.1),(7,-12.1)),0.82,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0/total 15.5m belfry parapet pyramids from Photo 1 proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
