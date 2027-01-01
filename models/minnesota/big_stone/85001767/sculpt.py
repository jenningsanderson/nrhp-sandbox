#!/usr/bin/env python3
"""Ortonville Free Library (85001767), 412 2nd St., NW, Ortonville.
Evidence: 1915 Mission Revival library, one story seven bays, red pressed brick + gray stucco upper walls, red ceramic tile hipped roof, enclosed brick entrance porch with gabled tile roof/triangular parapet/granite Free Library panel, six large round-arched windows flanking porch over stucco-brick panels and 8/8 basement windows, four-bay sides with round-arched windows. Photos viewed.
MATCH: GERS abeb128e-f4fe-4bd6-872d-9f5777c8835c v4 score 56.7 dist 1.2m area 280.3m2 sources ['OpenStreetMap', 'Microsoft ML Buildings'] evidence ['dist 1.2m', "name-sim 0.72 'Ortonville City Public Library'"]. awaiting judge; footprint wider than 22ft nomination depth (porch/ML inflation)
Anchor = footprint ring vertex-mean (-96.44816584,45.30849416), never NRHP point [-96.44807262399996, 45.308524420000026].
Frame: u at -53.3deg, modelled bounds u -10..10 v -5.5..5.5 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001767"; NAME="Ortonville Free Library"; GERS="abeb128e-f4fe-4bd6-872d-9f5777c8835c"
ANG=-53.3; EAVE=4.2; TOTAL=6.8
U0,U1,V0,V1=-10,10,-5.5,5.5
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.62, 0.28, 0.18, 1]; ACCENT=[0.72, 0.7, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-96.44816584,45.30849416)
FOOTPRINTS=[{'gersId': 'abeb128e-f4fe-4bd6-872d-9f5777c8835c', 'version': 4, 'outline': [[-96.4483436, 45.3085201], [-96.448182, 45.3083664], [-96.4480715, 45.3084239], [-96.4481177, 45.3084679], [-96.448063, 45.3084964], [-96.4481333, 45.3085633], [-96.4481853, 45.3085363], [-96.4482303, 45.308579], [-96.4483436, 45.3085201]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bdd75aa9b11c58c04fd42d967da74640fa298e03af1c58c0b697d98c78a7464042b11534ad1c58c003e7316f7aa746408f90dcf5ad1c58c0d22e4be07ba746400de36e10ad1c58c085775ecf7ca74640e8ef4a37ae1c58c0781f91007fa7464012836511af1c58c07e10131e7ea74640e2e423ceaf1c58c0bf9d44847fa74640bdd75aa9b11c58c04fd42d967da74640",-96.44816584,45.30849416)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,6.8,4.5,over=0.45)
    s.walls(-2.1,2.1,V1,V1+2.0,0,3.9); s.roof_gable(-2.1,2.1,V1-0.5,V1+2.0,3.9,5.6,axis='v',over=0.3)
    # Stage 2: openings/features
    F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
    for t in (0.07,0.18,0.29,0.71,0.82,0.93):
        s.win(F,t,1.35,1.15,3.75,'arch'); s.win(F,t,1.0,0.15,0.95)
    s.win(((-2.1,V1+2.0),(2.1,V1+2.0)),0.5,1.5,0.25,3.1,'arch')
    for seg in (Lf,Rt):
        for t in (0.16,0.38,0.62,0.84):
            s.win(seg,t,1.15,1.3,3.6,'arch')
    for t in (0.2,0.4,0.6,0.8):
        s.win(Bk,t,1.15,1.3,3.6,'arch')
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,3.55,4.2,mat='trim',off=0.06)
    s.band(U0,U1,V0,V1,0.95,1.15,mat='accent',off=0.07)
    s.box(-1.5,1.5,V1+2.0,V1+2.14,3.25,3.75,mat='trim')
    s.box(-2.3,2.3,V1+1.85,V1+2.05,5.15,5.9,mat='wall')
    s.steps(((-2.1,V1+2.0),(2.1,V1+2.0)),0.5,w=3.6,top=0.65,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.8m from one-story form + photo; Overture height 6.4m corroborates.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
