#!/usr/bin/env python3
"""Harquahala Peak Observatory (75000370), E of Wenden off U.S. 60, Wenden.
Evidence: 1920 Smithsonian solar observatory: two-story double-walled adobe building on rock-and-mortar foundation, sided and roofed with corrugated tin, basement/first-floor entrance at southern end with metal barred door, second-floor entrances east and west with wooden porches (west porch intact), lightning rods on roof, cement water catchment at north end, small corrugated storage shed to south (not modelled). Photo viewed: steep tin gable, sparse openings.
MATCH: exact-name candidate 'Harquahala Peak Observatory', score 25.0 (name-sim 1.00), dist 248.4 m from NRHP point (point evidently offset on peak), area 70.4 m2, sole candidate. Identity high by name/site isolation; identity_held for point offset.
Frame: u width 11.6 m at 88.8 deg, v depth 6.1 m, centre offset (0,0) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000370"; NAME="Harquahala Peak Observatory"; GERS="762440a9-5db1-4b02-a3d0-7d807e5a9ac2"
ANG=88.8; EAVE=6.2; TOTAL=7.9; W=11.6; D=6.1; OU=0; OV=0
WALL=[0.78, 0.79, 0.78, 1]; ROOF=[0.7, 0.71, 0.7, 1]; ACCENT=[0.25, 0.24, 0.23, 1]; TEXTURE="stucco"  # stage-5: silvery corrugated tin, plain (no clapboard lines)
ANCHOR=(-113.34663855,33.81118858)
FOOTPRINTS=[
 {'gersId': '762440a9-5db1-4b02-a3d0-7d807e5a9ac2', 'version': 1, 'outline': [[-113.3466044, 33.8112404], [-113.3466701, 33.8112415], [-113.3466727, 33.8111368], [-113.346607, 33.8111356], [-113.3466044, 33.8112404]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000095a938c42e565cc0d498b5b9d6e740401180c9d72f565cc039d4efc2d6e74040a03ab1e22f565cc0824aa654d3e74040246420cf2e565cc0884f954ad3e7404095a938c42e565cc0d498b5b9d6e74040",-113.34663855,33.81118858)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,0,0.8,mat='roof')  # stage-5: thinner, paler rock foundation
    s.walls(-W2,W2,-D2,D2,0.9,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.3)
    # Stage 2: openings/features
    s.win(Lf,0.5,1.1,1.1,3.3,'door')
    s.win(F,0.5,1.05,3.6,5.8,'door'); s.win(Bk,0.5,1.05,3.6,5.8,'door')
    # stage-5: sparse irregular openings per photos (was symmetric invented rhythm)
    s.win(F,0.2,0.85,4.1,5.6); s.win(Bk,0.82,0.85,4.1,5.6)
    s.win(F,0.82,0.75,1.6,2.9)
    # Stage 3: materials/refinement
    s.box(-1.4,1.4,D2,D2+1.5,3.45,3.62,mat='trim')
    for du in (-1.3,0,1.3): s.column(du,D2+1.35,0.4,3.45,0.08)
    s.rail(((-1.4,D2+1.45),(1.4,D2+1.45)),3.62,4.45,n=7)
    # stage-5: east second-floor porch (documented east+west porches; west intact)
    s.box(-1.4,1.4,-D2-1.5,-D2,3.45,3.62,mat='trim')
    for du in (-1.3,0,1.3): s.column(du,-D2-1.35,0.4,3.45,0.08)
    s.rail(((-1.4,-D2-1.45),(1.4,-D2-1.45)),3.62,4.45,n=7)
    for du in (-4.6,0,4.6): s.column(du,0,TOTAL-0.1,TOTAL+1.15,0.025,mat='accent')
    s.box(W2,W2+1.6,-1.8,1.8,0,0.7,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2 m/total 7.9 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
