#!/usr/bin/env python3
"""Dean House (82000797), Off US 165, Portland, Ashley County, Arkansas.
Evidence: c.1910 one-and-one-half-storey frame (cypress) raised southern cottage, steep gable roof extending to cover large wrap-around porch, high brick-pier foundation, Tuscan porch columns, two centrally located gable-roof dormers with half-timbering, fish-scale shingles on gable ends and accenting front dormers, simple rectangular shape, Charles L. Thompson design. Section 7 read; photo viewed (front long facade with porch and paired central dormers, viewed from east).
MATCH: score 35.6, dist 4.4 m, area 389.4 m2, margin 35.6; rotated rectangular outline incl. wrap porch, front east long facade per photo. Identity confident; footprint oversize (porch/yard merge) - model inset within outline.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -15 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82000797"; NAME="Dean House"; GERS="c1c528c8-9117-404f-8456-9271f46023a1"
ANG=-15; EAVE=4.3; TOTAL=8.8
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.34, 0.33, 0.32, 1]; ACCENT=[0.3, 0.34, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-91.51323705,33.2395257)
FOOTPRINTS=[
 {'gersId': 'c1c528c8-9117-404f-8456-9271f46023a1', 'version': 4, 'outline': [[-91.5133469, 33.2395091], [-91.5132711, 33.2394917], [-91.5132803, 33.2394634], [-91.5131406, 33.2394314], [-91.5130839, 33.2396046], [-91.5132995, 33.239654], [-91.5133469, 33.2395091]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000031c0f4acdae056c015ccf33ba89e4040d81e076fd9e056c0ec94fda9a79e4040978b9d95d9e056c063cb97bca69e4040fdcfab4bd7e056c0585128b0a59e4040aaa6da5dd6e056c04f7c105dab9e4040676325e6d9e056c0842d76fbac9e404031c0f4acdae056c015ccf33ba89e4040",-91.51323705,33.2395257)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: raised 1.5-storey block, steep gable ridge along v, front east (+u)
    s.walls(-4.0,7.0,-6.0,10.0,0.9,4.3)
    s.roof_gable(-4.0,7.0,-6.0,10.0,4.3,8.8,axis='v',over=0.45)
    s.band(-4.0,7.0,-6.0,10.0,0,0.9,mat='accent',off=0.05)  # high brick-pier foundation read
    # STAGE2 openings/features
    F=((7.0,-6.0),(7.0,10.0)); Bk=((-4.0,10.0),(-4.0,-6.0)); Sf=((-4.0,-6.0),(7.0,-6.0)); Nf=((7.0,10.0),(-4.0,10.0))
    s.win(F,0.5,1.4,1.05,3.5,'door')
    for t in (0.16,0.34,0.66,0.84): s.win(F,t,1.2,1.6,3.7)
    for t in (0.2,0.5,0.8): s.win(Bk,t,1.15,1.6,3.7)
    for seg in (Sf,Nf):
        for t in (0.35,0.65): s.win(seg,t,1.15,1.6,3.7)
        s.win(seg,0.5,1.0,5.4,7.0)  # gable-end window in fish-scale field
    # STAGE3 materials/refinement
    s.box(7.0,10.4,-8.4,12.0,0.75,1.0,mat='trim')  # porch deck E (wrap)
    s.box(-4.0,7.0,-8.4,-6.0,0.75,1.0,mat='trim')  # porch deck S
    s.box(-4.0,7.0,10.0,12.0,0.75,1.0,mat='trim')  # porch deck N
    s.roof_shed_u(6.8,10.4,-8.4,12.0,4.45,3.55)  # sweeping porch roof E
    s.roof_shed_v(-4.0,10.4,-8.4,-5.8,3.55,4.45)
    s.roof_shed_v(-4.0,10.4,9.8,12.0,4.45,3.55)
    for v in (-7.6,-4.0,-0.5,3.0,6.5,11.2): s.column(10.0,v,1.0,3.6,0.15,mat='trim')  # Tuscan columns E
    for u in (-3.0,1.0,5.0):
        s.column(u,-8.0,1.0,3.6,0.15,mat='trim'); s.column(u,11.6,1.0,3.6,0.15,mat='trim')
    s.dormer(6.2,0.6,'E',5.0,w=1.5,h=1.6,depth=1.7)  # paired central front dormers
    s.dormer(6.2,3.4,'E',5.0,w=1.5,h=1.6,depth=1.7)
    s.chimney(1.5,-1.5,7.2,9.4,0.8)
    s.steps(((10.4,-1.0),(10.4,5.0)),0.5,w=2.2,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 8.8m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
