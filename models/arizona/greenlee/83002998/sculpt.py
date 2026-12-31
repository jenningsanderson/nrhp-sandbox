#!/usr/bin/env python3
"""Billingsley, Benjamin F., House (83002998), 202 Main St., Duncan.
Evidence: One-story slightly asymmetrical Queen Anne house, about 30x35 ft, steeply pitched truncated hip roof with wrought-iron cresting, stuccoed walls, two-bay recessed porch on southeast facade with turned posts/spindle screen, main entrance with screen door + coloured Queen Anne lights, canted three-sided frontispiece opposite porch, corbelled brick chimney, small hip-roofed ell at southwest, enclosed shed porch north (c.1940). Photo viewed.
MATCH: score 90.0 point-in-footprint, dist 0.0 m, area 340.4 m2, margin 70.1; footprint far larger than documented ~98 m2 plan (merged porch/ell/vegetation?), model built to documented size offset toward footprint centre-east. Identity high, footprint too-big.
Frame: u width 10.7 m at 35.5 deg, v depth 9.1 m, centre offset (2.0,2.0) from footprint anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002998"; NAME="Billingsley, Benjamin F., House"; GERS="990b5cf7-865b-433b-8f35-9e3592e7971f"
ANG=35.5; EAVE=3.5; TOTAL=6.9; W=10.7; D=9.1; OU=2.0; OV=2.0
WALL=[0.88, 0.85, 0.79, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.28, 0.24, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-109.10580093,32.72123639)
FOOTPRINTS=[
 {'gersId': '990b5cf7-865b-433b-8f35-9e3592e7971f', 'version': 2, 'outline': [[-109.1056933, 32.7213124], [-109.1057682, 32.7213999], [-109.1059302, 32.7213019], [-109.1058509, 32.7212091], [-109.1058726, 32.7211959], [-109.1058308, 32.721147], [-109.1058083, 32.7211606], [-109.1057999, 32.7211508], [-109.1057002, 32.7212112], [-109.1057549, 32.7212751], [-109.1056933, 32.7213124]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000001bad4adc3465bc08219f8f6535c40403cfdfbe7c4465bc039ebf8d4565c4040292a768fc7465bc07685e39e535c40402370da42c6465bc0ef096d94505c4040b8a2de9dc6465bc03041b225505c4040363a8ceec5465bc0e44d7e8b4e5c40404e092d90c5465bc0f51494fd4e5c4040e29af16cc5465bc0fbbd5eab4e5c4040908bc5cac3465bc024c10aa6505c4040123933b0c4465bc0a6f512be525c404001bad4adc3465bc08219f8f6535c4040",-109.10580093,32.72123639)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((OU-W2,OV+D2),(OU+W2,OV+D2)); Bk=((OU+W2,OV-D2),(OU-W2,OV-D2))
Lf=((OU-W2,OV-D2),(OU-W2,OV+D2)); Rt=((OU+W2,OV+D2),(OU+W2,OV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(OU-W2,OU+W2,OV-D2,OV+D2,0,EAVE)
    s.roof_hip(OU-W2,OU+W2,OV-D2,OV+D2,EAVE,TOTAL,inset=3.4,over=0.5)
    s.walls(OU-W2-2.6,OU-W2,OV-1.5,OV+2.2,0,2.9)
    s.roof_hip(OU-W2-2.6,OU-W2,OV-1.5,OV+2.2,2.9,4.1,inset=1.2,over=0.3)
    # Stage 2: openings/features
    s.win(Bk,0.72,1.7,1.0,2.9); s.win(Bk,0.14,1.0,1.0,2.9)  # door moved into recessed porch (stage-5)
    for t in (0.25,0.55,0.82): s.win(F,t,1.0,1.0,2.9)
    for t in (0.3,0.7):
        s.win(Lf,t,1.0,1.0,2.9); s.win(Rt,t,1.0,1.0,2.9)
    # Stage 3: materials/refinement
    # stage-5: two-bay RECESSED porch (was projecting slab): dark recess panel in
    # the facade plane, turned posts + spindle screen flush with facade, porch
    # ceiling band under main roof eave -- nothing projects beyond the wall line.
    s.win(((OU-0.6,OV-D2),(OU+4.9,OV-D2)),0.5,5.3,0.1,3.1,mat='accent')
    s.win(Bk,0.42,1.2,0.15,2.8,'door')  # main entrance within recess
    for du in (-0.3,2.1,4.6): s.column(OU+du,OV-D2-0.12,0,3.15,0.08)
    s.rail(((OU-0.6,OV-D2-0.12),(OU+4.9,OV-D2-0.12)),2.55,3.15,n=15)  # spindle screen
    s.box(OU-0.6,OU+4.9,OV-D2-0.25,OV-D2+0.1,3.15,3.32,mat='trim')
    # stage-5: canted three-sided frontispiece opposite porch (was plain box)
    s.prism([(OU-4.9,OV-D2),(OU-4.5,OV-D2-1.15),(OU-3.3,OV-D2-1.15),(OU-2.9,OV-D2)],0,3.3,mat='wall',cap='roof')
    s.win(((OU-4.5,OV-D2-1.15),(OU-3.3,OV-D2-1.15)),0.5,0.95,1.0,2.9)
    s.win(((OU-4.9,OV-D2),(OU-4.5,OV-D2-1.15)),0.5,0.55,1.0,2.9)
    s.win(((OU-3.3,OV-D2-1.15),(OU-2.9,OV-D2)),0.5,0.55,1.0,2.9)
    s.chimney(OU+2.8,OV+1.6,5.2,7.5,0.65)
    s.box(OU-1.7,OU+1.7,OV-0.35,OV+0.35,TOTAL-0.05,TOTAL+0.32,mat='accent')
    s.rail(((OU-1.7,OV),(OU+1.7,OV)),TOTAL+0.32,TOTAL+0.75,n=11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5 m/total 6.9 m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
