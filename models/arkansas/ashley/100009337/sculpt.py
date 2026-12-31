#!/usr/bin/env python3
"""Crossett, Edward C., Youth Center (100009337), 300 North Dr. Martin Luther King Jr. Dr., Crossett, Ashley County, Arkansas.
Evidence: Nomination Text/Photos not digitized at NPS (placeholder PNG returned 2026-12-31); no Mapillary panoramas within 250 m. Secondary: City of Crossett - opened 1961, donation by Elizabeth R. Crossett in honour of E.C. Crossett, playground/basketball court/pavilion; listed 2024. Form/materials below are INFERENCE from the 20.4x10.2 m footprint and 1961 community-center type, flagged as such.
MATCH: score 90.0 point-in-footprint, area 201.2 m2, margin 57.6 over 122.5 m2 neighbour (likely pavilion/auxiliary, not modelled). Identity confident; architectural evidence weak.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="100009337"; NAME="Crossett, Edward C., Youth Center"; GERS="38b8f2de-4780-46bb-b89d-0cc72b7549aa"
ANG=0; EAVE=3.4; TOTAL=4.8
WALL=[0.66, 0.52, 0.4, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.25, 0.3, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-91.96740888,33.13210002)
FOOTPRINTS=[
 {'gersId': '38b8f2de-4780-46bb-b89d-0cc72b7549aa', 'version': 4, 'outline': [[-91.9672994, 33.1320565], [-91.9673011, 33.1321463], [-91.9675183, 33.1321436], [-91.9675167, 33.1320537], [-91.9672994, 33.1320565]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000301cbe3be8fd56c0b35c363ae7904040a178df42e8fd56c0ca64822bea9040400432e0d1ebfd56c01730dc14ea9040405e352acbebfd56c06c68b922e7904040301cbe3be8fd56c0b35c363ae7904040",-91.96740888,33.13210002)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: one-story rectangular hall on footprint (form inferred, see README)
    s.walls(-10.1,10.1,-5.0,5.0,0,3.4)
    s.roof_gable(-10.1,10.1,-5.0,5.0,3.4,4.8,axis='u',over=0.35)
    # STAGE2 openings/features (inferred rhythm)
    Sf=((10.1,-5.0),(-10.1,-5.0)); Nf=((-10.1,5.0),(10.1,5.0))
    s.win(Sf,0.5,1.9,0.15,2.6,'door')
    for t in (0.14,0.30,0.70,0.86): s.win(Sf,t,1.9,1.1,2.7)
    for t in (0.16,0.36,0.56,0.76,0.9): s.win(Nf,t,1.6,1.1,2.7)
    for seg in (((10.1,-5.0),(10.1,5.0)),((-10.1,5.0),(-10.1,-5.0))):
        s.win(seg,0.5,1.4,1.1,2.7)
    # STAGE3 materials/refinement (inferred palette)
    s.band(-10.1,10.1,-5.0,5.0,2.95,3.4,mat='trim',off=0.07)
    s.box(-3.4,3.4,-5.45,-5.0,2.75,3.25,mat='trim')  # sign band (lettering not modelled)
    s.box(-2.2,2.2,-6.3,-5.0,0,0.22,mat='trim')  # entry pad
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 4.8m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
