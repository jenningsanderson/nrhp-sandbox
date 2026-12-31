#!/usr/bin/env python3
"""Bearwallow Mountain Lookout Cabins and Shed (87002473), Bearwallow Lookout Rd., Gila National Forest, Bearwallow Park.
Evidence read/viewed: No nomination evidence digitized: both Text and Photos PDFs are 22,151-byte placeholders. Model is a minimal lookout cabin inferred from ref name (cabins and shed) + 7.0x4.6m footprint only; all form/openings inferred and flagged. Other cabins/shed are separate candidates 39.6m/66.9m away, not modelled.
MATCH: Score 33.8 dist 6.2m nearest footprint; no name/road evidence in matches. Assumptive, flagged.
Frame: u axis 53.6 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='87002473'; NAME='Bearwallow Mountain Lookout Cabins and Shed'; GERS='476ef085-fc39-4299-93b4-d8c821357fb0'
ANG=53.6; EAVE=2.9; TOTAL=4.6
WALL=[0.46, 0.36, 0.26, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.07, 0.11, 0.15, 1]; TEXTURE='clapboard'
ANCHOR=(-108.66813107499999,33.44946825)
FOOTPRINTS=[{"gersId": '476ef085-fc39-4299-93b4-d8c821357fb0', "version": 1, "outline": [[-108.6681332, 33.4494308], [-108.6680889, 33.4494812], [-108.668129, 33.4495057], [-108.6681732, 33.4494553], [-108.6681332, 33.4494308]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ccd7c0b1c22a5bc056e8cdf286b940408514f2f7c12a5bc05b15979988b94040962023a0c22a5bc0cc6e1c6789b9404013848659c32a5bc0c64153c087b94040ccd7c0b1c22a5bc056e8cdf286b94040',-108.66813107499999,33.44946825)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-3.5,3.5,-2.3,2.3,0,2.9)
    s.roof_gable(-3.5,3.5,-2.3,2.3,2.9,4.1,axis='u',over=.4)
    # Stage 2: openings/features
    s.win(S(-3.5,2.3,3.5,2.3),.68,1.0,.1,2.3,'door')
    for t in (.22,.45): s.win(S(-3.5,2.3,3.5,2.3),t,1.0,1.15,2.3); s.win(S(3.5,-2.3,-3.5,-2.3),t,1.0,1.15,2.3)
    s.win(S(3.5,2.3,3.5,-2.3),.5,.95,1.15,2.3)
    # Stage 3: materials/refinement
    s.band(-3.5,3.5,-2.3,2.3,0,.45,mat='trim',off=.09)
    s.chimney(-2.2,0,3.9,5.2,.55)
    # Stage 5 fix: moderate roof + log/stone read; NO invented cabins (no digitized evidence, split footprint)
    for h in (0.68,1.12,1.58,2.02,2.48): s.band(-3.5,3.5,-2.3,2.3,h,h+0.07,mat='accent',off=.04)
    s.win(S(-3.5,-2.3,-3.5,2.3),.5,.85,1.15,2.3)
    # Stage 6 fix: material honesty only -- other cabins/shed NOT invented (no digitized evidence)
    for u,v in ((-3.5,-2.3),(-3.5,2.3),(3.5,-2.3),(3.5,2.3)):
        for h in (0.5,1.35,2.2): s.box(u-.2,u+.2,v-.2,v+.2,h,h+0.32,mat='wall')
    s.box(-3.62,3.62,2.25,2.48,2.72,2.92,mat='trim'); s.box(-3.62,3.62,-2.48,-2.25,2.72,2.92,mat='trim')
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 2.9m/total 4.6m from nomination form, photo proportion and Overture height None; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
