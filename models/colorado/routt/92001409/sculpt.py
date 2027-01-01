#!/usr/bin/env python3
"""Hayden Depot (92001409), 300 W. Pearl St., Hayden, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1918 depot 83x26ft rectangular, concrete foundation/basement, brick superstructure/chimney, terra cotta tile hip roof wide eaves, main two stories baggage/freight one-story east wing, rectangular bays both sides, sliding baggage doors, south loading dock, large wood sash windows.
MATCH: score53.1 dist0.1m name-sim Hayden Heritage Center margin52.7; 281m2/26.6x10.5m vs documented 200m2 25.3x7.9m — bays/dock oversize flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 7.9deg, W=26.6m D=10.5m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92001409"; NAME='Hayden Depot'; GERS="bac1fe32-5420-4cad-91c9-5a627d820c22"
ANG=7.9; EAVE=6.7; TOTAL=9.4; W=26.6; D=10.5; CU=-0.0; CV=0.0
WALL=[0.6, 0.38, 0.3, 1]; ROOF=[0.55, 0.32, 0.24, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-107.26075395,40.49640875)
FOOTPRINTS=[
 {'gersId': 'bac1fe32-5420-4cad-91c9-5a627d820c22', 'version': 1, 'outline': [[-107.2606072, 40.4964724], [-107.2609181, 40.4964392], [-107.2609007, 40.4963451], [-107.2605898, 40.4963783], [-107.2606072, 40.4964724]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008946D2C9ADD05AC0EEAE58688C3F4440CE9BD4E1B2D05AC0E839D8518B3F44403980D998B2D05AC0D2037A3C883F4440F52AD780ADD05AC0D878FA52893F44408946D2C9ADD05AC0EEAE58688C3F4440",-107.26075395,40.49640875)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,4.5,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.8), (4.35, 6.15)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.chimney(CU+3.0,CV,8.4,10.2,0.75)
    s.box(CU-W2+1.0,CU+W2-6.0,CV+D2,CV+D2+1.6,2.9,3.15,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story depot + tile hip/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
