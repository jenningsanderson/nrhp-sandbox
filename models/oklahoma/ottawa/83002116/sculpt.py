#!/usr/bin/env python3
"""Peoria Indian School (83002116), E of Miami, Miami, Oklahoma.
Evidence: Section 7 + Photos 1-2 viewed: 1872 Peoria Indian School, 26x60ft clapboard 1.5-story, native sandstone foundation, gable roof with two center gables projecting either side, circular ventilators in center gables, south 3 casement windows, north 7 casement 2/2 windows, pagoda-like cupola at eastern end of ridge, west gabled extension lower ridge + north-south storage addition.
MATCH: score 34.0 dist 6.0m area 170.3m2 margin 34.0; footprint 18.3x9.3m vs documented 18.3x7.9m plus additions - good fit. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg, modelled rect u[-9.2,9.2] v[-4.6,4.6] (footprint u[-9.2,9.2] v[-4.6,4.6]), eave 3.9m total 6.4m.
Held: awaiting independent judge. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="83002116"; NAME='Peoria Indian School'; GERS="6832f547-7f51-43ae-bf2c-95ec7387c29c"
ANG=0.0; EAVE=3.9; TOTAL=6.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.35, 0.33, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-94.760992,36.900490)
FOOTPRINTS=[{'gersId': '6832f547-7f51-43ae-bf2c-95ec7387c29c', 'version': 4, 'outline': [[-94.761095, 36.900532], [-94.761095, 36.900448], [-94.760889, 36.900448], [-94.760889, 36.900532], [-94.761095, 36.900532]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008b89cdc7b5b057c03080f0a1447342408b89cdc7b5b057c0d2df4be141734240b7b8c667b2b057c0d2df4be141734240b7b8c667b2b057c03080f0a1447342408b89cdc7b5b057c03080f0a144734240",-94.760992,36.900490)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-9.2,9.2,-4.6,4.6
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    s.walls(U0+2.5,U1,V0,V1,0,EAVE); s.roof_gable(U0+2.5,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)  # main school
    s.walls(U0,U0+2.5,V0+1,V1-1,0,3.4); s.roof_gable(U0,U0+2.5,V0+1,V1-1,3.4,5.5,axis='u',over=0.35)  # west extension
    # Stage 2: openings/features
    for t in (0.2,0.5,0.8): s.win(B,t,1.0,1.1,2.9)  # south casements (B=-v)
    for i in range(7): s.win(F,0.1+i*0.13,0.95,1.1,2.9)  # north casements
    s.win(B,0.36,1.15,0.2,2.8,'door'); s.win(L,0.5,1.0,0.2,2.6,'door')
    s.win(R,0.5,1.0,1.1,2.9)
    # Stage 3: materials/refinement
    s.roof_gable(-1.8,1.8,V0-0.7,V1+0.7,4.6,6.7,axis='v',over=0.2)  # center cross gables
    s.win(B,0.5,0.75,5.0,5.75,'disc'); s.win(F,0.5,0.75,5.0,5.75,'disc')  # circular ventilators (approx on faces)
    s.box(U1-2.2,U1-0.7,-0.75,0.75,TOTAL-0.4,TOTAL+0.9,mat='wall'); s.pyramid(U1-1.45,0,1.05,1.05,TOTAL+0.9,TOTAL+1.9,mat='roof')  # pagoda cupola east ridge
    s.band(U0+2.5,U1,V0,V1,0,0.6,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination form, story count and photo proportion; see docstring.",photo_credit="NRHP nomination Photos PDF / labelled substitute (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
