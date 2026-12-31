#!/usr/bin/env python3
"""Stinson-Flake House (82001621), Freeman Ave and Stinson St., Snowflake.
Evidence: Single-story adobe house 58x33ft, weatherboard siding c.1900, two rectangular wings each gable roof + central intersecting pitched roof, boxed eaves/brackets, single central chimney south wing, shed porch, 2/2 windows (orig 6/6), gable-end windows. Photo W/S viewed: long low gabled form.
MATCH: score30.4 dist9.6m area223.5, nearest <=25m at Freeman/Stinson, assumptive, margin 17.1; footprint 16.2x19.6m irregular/merged vs 17.7x10m nomination, main form modelled as subset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16.2m at 0deg, v depth 19.6m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82001621"; NAME="Stinson-Flake House"; GERS="f59e5f36-f446-4fc4-9b35-9de953501191"
ANG=0; EAVE=4.2; TOTAL=7.2; W=16.2; D=19.6
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="wood"
ANCHOR=(-110.07783785,34.51092535)
FOOTPRINTS=[{'gersId': 'f59e5f36-f446-4fc4-9b35-9de953501191', 'version': 2, 'outline': [[-110.0777671, 34.5110214], [-110.0779146, 34.5110033], [-110.0778979, 34.5109108], [-110.0778614, 34.5109153], [-110.0778485, 34.5108439], [-110.0777376, 34.5108574], [-110.0777671, 34.5110214]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001bcddb22fa845bc02f4734266941414061b8848dfc845bc0f4d25e8e68414140553b7947fc845bc02b966c8665414140bba761aefb845bc055432cac65414140bb624678fb845bc038ee395563414140da6a20a7f9845bc0b5f578c6634141401bcddb22fa845bc02f47342669414140",-110.07783785,34.51092535)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: openings on the modelled subset walls (was irregular
    # footprint bbox frame); wing/central roofs given a clear hierarchy.
    s.walls(-8,8,-5.2,5.2,0,EAVE)
    s.roof_gable(-8,-1.8,-5.2,5.2,EAVE,TOTAL-0.5,axis='u',over=0.35)  # west wing
    s.roof_gable(1.8,8,-5.2,5.2,EAVE,TOTAL-0.5,axis='u',over=0.35)    # east wing
    s.roof_gable(-1.8,1.8,-5.2,5.2,EAVE+0.15,TOTAL,axis='v',over=0.3) # central
    north=((-8,5.2),(8,5.2)); south=((8,-5.2),(-8,-5.2))
    west=((-8,-5.2),(-8,5.2)); east=((8,5.2),(8,-5.2))
    s.win(south,0.5,1.15,0.2,2.6,'door')
    for t in (0.14,0.3,0.7,0.86):
        s.win(south,t,0.9,1.0,2.6); s.win(north,t,0.9,1.0,2.6)
    for seg in (west,east):
        s.win(seg,0.5,0.9,1.2,2.7); s.win(seg,0.5,0.8,4.5,5.9)  # gable-end window
    # shed porch: sloped roof on posts, deck
    s.box(-6,6,-6.9,-5.2,0,0.28,mat='trim')
    s.roof_shed_v(-6,6,-6.9,-5.2,2.7,3.3)
    for u in (-5.7,-2,2,5.7): s.column(u,-6.7,0.28,2.7,0.12)
    s.chimney(4.5,-1.5,5.9,8.0,0.75)
    s.band(-8,8,-5.2,5.2,3.95,4.2,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.2m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
