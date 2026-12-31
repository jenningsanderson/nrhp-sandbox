#!/usr/bin/env python3
"""Clifton Casa Grande Building (79003445), 8 Park Ave., Clifton.
Evidence: 1874 Sonoran rock-and-adobe building about 45x55 ft, white stucco, basically flat roof with centre crown sloping north/south to open eaves, east/west parapets finished in fired brick, two early chimneys in east wall, central west entrance with double four-panel doors + 2-light transom, symmetric west windows, two rear openings each north/south, rear adobe/brick additions under shed roof east. Photo viewed: long white south wall, sign, gabled addition.
MATCH: Chosen 2nd candidate score 1.9, dist 38.1 m, area 273.6 m2 (22.1x12.5 m): width matches documented 45 ft and length covers 55 ft main block + rear additions. Nearest candidate (score 12.0, dist 28.0 m, 113.3 m2, 12.3x9.2 m) explicitly rejected: half the documented 230 m2 plan. Identity_held: low score, size convergence only.
Frame: u width 16.8 m at 29.2 deg, v depth 12.5 m, centre offset (-2.6,0) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003445"; NAME="Clifton Casa Grande Building"; GERS="141c89e4-4da0-4fcb-8da6-4d07a22edd51"
ANG=29.2; EAVE=4.3; TOTAL=5.2; W=16.8; D=12.5; OU=-2.6; OV=0
WALL=[0.9, 0.88, 0.83, 1]; ROOF=[0.55, 0.5, 0.45, 1]; ACCENT=[0.45, 0.28, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-109.29874512,33.05733933)
FOOTPRINTS=[
 {'gersId': '141c89e4-4da0-4fcb-8da6-4d07a22edd51', 'version': 2, 'outline': [[-109.2988808, 33.0573397], [-109.2988149, 33.0572418], [-109.2986094, 33.0573389], [-109.2986754, 33.0574369], [-109.2988808, 33.0573397]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c059efdc20535bc0982144e856874040aec387c81f535bc06a7b05b353874040ced1996a1c535bc0f1248ee156874040a9c76c7f1d535bc0b48aa3175a874040c059efdc20535bc0982144e856874040",-109.29874512,33.05733933)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(OU-W2,OU+W2,OV-D2,OV+D2,0,EAVE)
    # stage-5: basically flat roof, centre crown sloping N/S to open eaves (was pitched gable)
    s.roof_shed_v(OU-W2,OU+W2,OV-D2,OV,4.35,5.0,over=0.25)
    s.roof_shed_v(OU-W2,OU+W2,OV,OV+D2,5.0,4.35,over=0.25)
    s.walls(OU+W2,OU+W2+5.2,OV-4.6,OV+4.6,0,3.5)
    s.roof_shed_u(OU+W2,OU+W2+5.2,OV-4.6,OV+4.6,3.9,3.3,over=0.2)
    # Stage 2: openings/features
    s.win(Lf,0.5,1.7,0.15,2.9,'door')
    s.win(Lf,0.18,0.95,1.2,2.9); s.win(Lf,0.82,0.95,1.2,2.9)
    for t in (0.72,0.9):
        s.win(F,t,0.9,1.2,2.85); s.win(Bk,t,0.9,1.2,2.85)
    # stage-5: unsupported extra N/S windows removed; two rear openings each side remain
    # Stage 3: materials/refinement
    s.box(OU-W2-0.18,OU-W2+0.18,OV-D2,OV+D2,EAVE,5.2,mat='accent')
    s.box(OU+W2-0.18,OU+W2+0.18,OV-D2,OV+D2,EAVE,5.2,mat='accent')
    s.chimney(OU+W2-0.4,OV-3.4,4.3,5.9,0.65); s.chimney(OU+W2-0.4,OV+3.4,4.3,5.9,0.65)
    s.band(OU-W2,OU+W2,OV-D2,OV+D2,3.95,4.3,mat='trim',off=0.05)
    s.steps(Lf,0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3 m/total 5.1 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
