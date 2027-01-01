#!/usr/bin/env python3
"""Federal Building and US Courthouse (00000242), Jct. of 3rd and Carl Albert Parkway, McAlester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok6-0), except where noted. 1913-14 three-story brick+limestone Classical Revival federal building/courthouse, flat roof, rusticated first floor, limestone belt courses/cornice/parapet, symmetrical fenestration, arched first-floor windows, tall upper windows; photos show 7-bay front, central 6-column portico over arched entries, side 5 bays, rear 1-story section + brick chimney/cupola-like stack.
MATCH: score 38.2 dist 1.8m area 566.9, margin 19.0 over International Temple neighbour (rejected, that is 13000393); Overture name McAlester Police Department = later reuse of same building at 3rd/Carl Albert. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -18.7deg from east; model rect u[-12.86,12.85] v[-11.07,11.07] m about anchor; front = +v unless feature code places entrance on an end face.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000242"; NAME='Federal Building and US Courthouse'; GERS="3de93b32-f231-4d6b-bb7a-6040cf85ad78"
ANG=-18.73; EAVE=12.5; TOTAL=13.6
U0,U1,V0,V1=-12.86,12.85,-11.07,11.07
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-95.76533405,34.93253467)
FOOTPRINTS=[
 {'gersId': '3de93b32-f231-4d6b-bb7a-6040cf85ad78', 'version': 2, 'outline': [[-95.7655064, 34.9324772], [-95.7652406, 34.9324028], [-95.7651617, 34.9325922], [-95.7654275, 34.9326665], [-95.7655064, 34.9324772]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003d388e0efef057c00122b3695b77414092a4b5b3f9f057c0735996f958774140b669c768f8f057c09ac0632e5f77414061fd9fc3fcf057c093c9a99d617741403d388e0efef057c00122b3695b774140",-95.76533405,34.93253467)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+0.5,mat='roof'); s.walls(U0+3,U1-3,V0-4,V0,0,4.2)
    [s.win(F,t,1.4,0.8,3.6,'arch') for t in (0.08,0.2,0.35,0.5,0.65,0.8,0.92)]; [s.win(F,t,1.2,h,h+2.4) for t in (0.08,0.2,0.35,0.5,0.65,0.8,0.92) for h in (5.2,9.0)]; [s.win(Rt,t,1.3,0.8,3.6,'arch') for t in (0.15,0.35,0.55,0.75,0.92)]; [s.win(Rt,t,1.2,h,h+2.4) for t in (0.15,0.35,0.55,0.75,0.92) for h in (5.2,9.0)]; [s.win(Lf,t,1.2,h,h+2.4) for t in (0.2,0.5,0.8) for h in (5.2,9.0)]
    [s.column(U0+(U1-U0)*t,V1+0.7,4.0,11.8,0.32,mat='trim') for t in (0.28,0.37,0.46,0.55,0.64,0.73)]; s.box(U0+6,U1-6,V1,V1+1.1,11.8,12.5,mat='trim'); s.band(U0,U1,V0,V1,4.1,4.45,mat='trim',off=0.09); s.band(U0,U1,V0,V1,11.9,12.5,mat='trim',off=0.12); s.chimney(U1-2,V0+2,12.5,15.0,1.4); s.steps(F,0.5,w=7,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.5m/total 13.6m from nomination storeys/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
