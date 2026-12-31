#!/usr/bin/env python3
"""Wakefield House (83001133), NH 153, Wakefield.
Evidence read/viewed: NPS nomination Section 7 (OCR text) + Photos PDF page 1 rendered/viewed. Rectangular frame dwelling 2.5 stories, split granite foundation, clapboard, five-bay facade, gable roof, chimneys at each end piercing ridge, 1.5-story rear wing to gable two-car garage with loft, single-flue wing chimney; two-leaf mid-19th-c door, one-story piazza across front square columns simple architrave, 6/6 sash backband casings, fully developed cornice, end elevations two windows each story, cornice across gable ends forming pediments with two narrow attic windows, asphalt shingles. Barn/carriage shed south not modelled (matched building only). Photo 1 viewed: white, piazza hip/shed roof, paired upper windows, end chimneys.
MATCH: assumptive identity_held: nearest unnamed 85c611ec 193m2 at 22.6m (<=25m); rejected e1fee1a6 Wakefield Public Library (that is 83001132) and 4410ee6d 245m2 at 26.8m (likely barn/secondary). Chosen 85c611ec-f263-4c29-a0a9-9f969f331e0c v4 score 17.4 dist 22.6m area 193m2 sources ['Microsoft ML Buildings']. Anchor = footprint ring vertex-mean, never NRHP point [-71.02845005899997, 43.56828078600006].
Frame: u at -19.5deg, front toward +v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001133"; NAME="Wakefield House"; GERS="85c611ec-f263-4c29-a0a9-9f969f331e0c"
ANG=-19.5; EAVE=6.2; TOTAL=9.0
WALL=[0.93, 0.92, 0.87, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.3, 0.32, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.02885026666667,43.56816846666667)
FOOTPRINTS=[
 {'gersId': '85c611ec-f263-4c29-a0a9-9f969f331e0c', 'version': 4, 'outline': [[-71.028884, 43.5682672], [-71.0289467, 43.5681396], [-71.028892, 43.5681255], [-71.0288843, 43.568141], [-71.0287748, 43.5681127], [-71.0287198, 43.5682248], [-71.028884, 43.5682672]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002cd8463cd9c151c0dbb1c7fabcc84540f0744243dac151c001c864ccb8c845406dc7d45dd9c151c007431d56b8c845408bf7883dd9c151c0244223d8b8c84540bb3c4272d7c151c09c78bdeab7c84540da6f928bd6c151c059631a97bbc845402cd8463cd9c151c0dbb1c7fabcc84540",-71.02885026666667,43.56816846666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: main u -6.3..7.8 v -3.8..7.0 (front +v); piazza v 7.0..9.4;
    # rear wing protrusion u -6.3..-1.6 v -5.6..-3.8 in footprint.
    s.walls(-6.3,7.8,-3.8,7.0,0,6.2); s.roof_gable(-6.3,7.8,-3.8,7.0,6.2,9.0,axis="u",over=0.4)
    s.walls(-6.3,-1.6,-5.6,-3.8,0,4.4); s.roof_gable(-6.3,-1.6,-5.6,-3.8,4.4,6.0,axis="u",over=0.3)
    s.box(-6.3,7.8,7.0,9.4,0,0.45,mat='trim')  # piazza deck
    s.roof_shed_v(-6.3,7.8,7.0,9.4,3.9,3.35,over=0.25)
    # STAGE2 openings/features
    F=((-6.3,7.0),(7.8,7.0))
    s.win(F,0.5,1.5,0.45,2.95,'door')
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.05,1.0,2.95)
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(F,t,1.05,3.9,5.85)
    for seg in (((-6.3,7.0),(-6.3,-3.8)),((7.8,-3.8),(7.8,7.0))):
        for t in (0.3,0.7): s.win(seg,t,1.0,1.0,2.9); s.win(seg,t,1.0,3.9,5.8)
        s.win(seg,0.42,0.55,6.7,7.9); s.win(seg,0.58,0.55,6.7,7.9)  # pediment attic pair
    for t in (0.2,0.4,0.6,0.8): s.win(((7.8,-3.8),(-6.3,-3.8)),t,1.0,1.0,2.9); s.win(((7.8,-3.8),(-6.3,-3.8)),t,1.0,3.9,5.8)
    for u in (-6.0,-3.2,-0.4,2.4,5.2,7.5): s.column(u,9.15,0.45,3.4,0.13)
    # STAGE3 refinement: piazza architrave, cornice, shutters, end chimneys, steps
    s.box(-6.3,7.8,9.0,9.4,3.15,3.45,mat='trim')
    s.band(-6.3,7.8,-3.8,7.0,5.85,6.2,mat='trim',off=0.13)
    s.band(-6.3,7.8,-3.8,7.0,0,0.5,mat='accent',off=0.07)
    for u in (-4.6,-1.9,3.5,6.1):
        s.box(u-0.92,u-0.58,7.0,7.1,1.0,2.95,mat='accent'); s.box(u+0.58,u+0.92,7.0,7.1,1.0,2.95,mat='accent')
    s.chimney(-5.9,1.6,7.8,10.2,w=0.95,mat='trim'); s.chimney(7.4,1.6,7.8,10.2,w=0.95,mat='trim')
    s.chimney(-4.0,-4.7,5.2,7.4,w=0.8,mat='accent')
    s.steps(((-6.3,9.4),(7.8,9.4)),0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination form, stated dimensions where given, and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
