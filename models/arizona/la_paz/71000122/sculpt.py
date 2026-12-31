#!/usr/bin/env python3
"""Old Presbyterian Church (71000122), SW of Parker on 2nd Ave., Parker.
Evidence: 1917 plastered adobe-brick church, 43x24 ft, saddle (gable) roof, wooden belfry at east front end, brick chimney south of belfry, five double-hung windows each side, louvered vent at west rear, one-room rectangle without wings. Photos viewed (front/side with open belfry).
MATCH: score 51.4, dist 18.6 m, area 146.5 m2, polygon-overlap; margin 1.5 over 44.7 m2 neighbour rejected as far below documented 43x24 ft (95 m2) plan; chosen footprint 14.6x10.1 m is oversize in width, model built to documented 13.1x7.3 m centred on anchor. Identity moderate.
Frame: u width 13.1 m at 0 deg, v depth 7.3 m, centre offset (0,0) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="71000122"; NAME="Old Presbyterian Church"; GERS="5bb37038-e717-46a5-a300-e296001c61c7"
ANG=0; EAVE=3.6; TOTAL=5.4; W=13.1; D=7.3; OU=0; OV=0
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.35, 0.3, 0.26, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-114.312005,34.1147305)
FOOTPRINTS=[
 {'gersId': '5bb37038-e717-46a5-a300-e296001c61c7', 'version': 4, 'outline': [[-114.311926, 34.114776], [-114.312084, 34.114776], [-114.312084, 34.114685], [-114.311926, 34.114685], [-114.311926, 34.114776]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006a317898f6935cc0cf2edffab00e4140b6662b2ff9935cc0cf2edffab00e4140b6662b2ff9935cc0bf2b82ffad0e41406a317898f6935cc0bf2b82ffad0e41406a317898f6935cc0cf2edffab00e4140",-114.312005,34.1147305)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.12,0.31,0.5,0.69,0.88):
        s.win(F,t,0.85,1.15,2.85); s.win(Bk,t,0.85,1.15,2.85)
    s.win(Rt,0.5,1.15,0.15,2.75,'door')
    s.win(Lf,0.5,0.7,3.9,4.7)
    # Stage 3: materials/refinement
    for du,dv in ((-0.85,-0.85),(0.85,-0.85),(0.85,0.85),(-0.85,0.85)):
        s.column(5.1+du,dv,5.0,6.9,0.09)
    s.box(4.15,6.05,-0.95,0.95,5.0,5.18,mat='trim')
    s.rail(((4.25,-0.85),(5.95,-0.85)),5.18,6.05,n=7)
    s.rail(((4.25,0.85),(5.95,0.85)),5.18,6.05,n=7)
    s.pyramid(5.1,0,1.25,1.25,6.9,7.7)
    s.chimney(3.6,-1.6,4.2,6.6,0.6)
    s.steps(Rt,0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m/total 5.4 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
