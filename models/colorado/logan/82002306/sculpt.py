#!/usr/bin/env python3
"""St. Anthony's Roman Catholic Church (82002306), 329 S. 3rd St., Sterling.
Evidence (text+photos): Red brick church, gabled nave, flat-roof 2-story tower one side + 3-story pyramidal-roof tower other, compound round-arch main entrance, rose window light-brick arches, round-arch windows stone sills, corbelled gable. Photo1 viewed.
MATCH: candidate#0 score37.7 dist2.3m area236m2 name=None evidence=['dist 2.3m']; problem: footprint partial/fragment vs nave+towers. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 24m at 152.1deg, v depth 14m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82002306'; NAME="St. Anthony's Roman Catholic Church"; GERS='62ea0c30-2844-4244-bc55-44ee73206093'
ANG=152.1; EAVE=7.2; TOTAL=12.5; W=24; D=14
WALL=[0.52, 0.24, 0.18, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.21044282, 40.62055724)
FOOTPRINTS=[{"gersId":'62ea0c30-2844-4244-bc55-44ee73206093',"version":4,"outline":[[-103.2105362, 40.6205104], [-103.2104162, 40.6204628], [-103.2103027, 40.6206275], [-103.2104228, 40.6206751], [-103.2105362, 40.6205104]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000f267d36c79cd59c0f86981e26c4f44401c63827577cd59c03a3135536b4f4440acb0749975cd59c0c6bfcfb8704f44404c15319177cd59c084f81b48724f4440f267d36c79cd59c0f86981e26c4f4440',-103.21044282,40.62055724)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,4.99,'arch')
        s.win(Bk,t,1.05,0.9,4.99,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,4.99,'arch'); s.win(Rt,t,1.0,0.9,4.99,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.box(W2-3.4,W2-0.2,D2-3.4,D2+0.4,0,13.1,mat='wall')  # tower
    s.pyramid(W2-1.8,D2-1.5,1.9,1.9,13.1,14.7,mat='roof')
    s.win(F,0.92,0.8,11.3,12.7,'arch')
    s.win(F,0.5,1.7,5.0,6.7,'disc')  # rose window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 12.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
