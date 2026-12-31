#!/usr/bin/env python3
"""Brick Schoolhouse (02000957), 432 NH 123, Sharon.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
1832 one-story Greek Revival brick schoolhouse, 26x30 ft, lengthwise to Route 123, front-gable facade facing south, granite foundation, wood-shingle gable roof, interior brick end chimney at rear north below ridge on west slope, centered south entry with fixed 10-pane window each side, two 12/12 sash on each of east/west/north elevations, flagpole above entry. Photo 1 viewed (east side + south gable).
MATCH: assumptive identity_held: top candidate 36.5m north, score 3.5, but footprint is exactly 7.9x9.1m = nomination 26x30 ft, oriented lengthwise NNW with gable end south toward road, and next candidate is 190m away; size/orientation/isolation convergence justifies sculpting despite >25m locator offset.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 18.1deg from east.
Heights eave 3.6m/total 6.2m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="02000957"; NAME="Brick Schoolhouse"; GERS="2a53ea9d-dc70-4dba-88dc-cd8c7224bc43"
ANG=18.1; EAVE=3.6; TOTAL=6.2
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-71.9162544,42.815054225)
FOOTPRINTS=[
 {'gersId': '2a53ea9d-dc70-4dba-88dc-cd8c7224bc43', 'version': 2, 'outline': [[-71.9163178, 42.815082], [-71.9162827, 42.8150042], [-71.916191, 42.8150264], [-71.9162261, 42.8151043], [-71.9163178, 42.815082]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000088ef69f3a4fa51c075c7629b54684540ff983160a4fa51c0238dc00e52684540ee7893dfa2fa51c035b0fac85268454077cfcb72a3fa51c01caa73565568454088ef69f3a4fa51c075c7629b54684540",-71.9162544,42.815054225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.0,4.0,-4.5,4.5,0,3.6)
    s.roof_gable(-4.0,4.0,-4.5,4.5,3.6,6.2,axis='v',over=0.35)
    s.chimney(-1.3,3.7,4.2,6.9,w=0.8,mat='wall')
    F=((-4.0,-4.5),(4.0,-4.5)); E=((4.0,-4.5),(4.0,4.5)); W=((-4.0,4.5),(-4.0,-4.5)); Bk=((4.0,4.5),(-4.0,4.5))
    s.win(F,0.5,1.1,0.1,2.5,'door'); s.win(F,0.18,0.95,1.15,2.85); s.win(F,0.82,0.95,1.15,2.85)
    for seg in (E,W,Bk):
        s.win(seg,0.3,0.95,1.15,2.85); s.win(seg,0.7,0.95,1.15,2.85)
    s.band(-4.0,4.0,-4.5,4.5,0,0.45,mat='accent',off=0.07)
    s.band(-4.0,4.0,-4.5,4.5,3.3,3.6,mat='trim',off=0.09)
    s.steps(F,0.5,w=1.6,top=0.3,n=2)
    s.column(0,-4.85,3.4,7.6,0.045)
    s.box(0.9,2.1,-4.62,-4.5,1.9,2.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
