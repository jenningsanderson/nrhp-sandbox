#!/usr/bin/env python3
"""Tombstone City Hall (72000195), 315 E. Fremont St., Tombstone.
Evidence read/viewed: Two-story fired red brick city hall, long rectangular mass with narrow 3-bay Fremont facade, arched ground openings, segmented window surrounds with brackets, entablature/frieze bands, ornamental Victorian-Renaissance roof pediment with finials and tall flagpole, small central balcony. Photo 1 viewed; Overture height 10.58m.
MATCH: Named 'Old Tombstone City Hall', score 112.6 point-in-footprint, area 341.6m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.4m at 158.6deg, v depth 36.4m, modelled block offset (0.9,3.6) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="72000195"; NAME='Tombstone City Hall'; GERS="d3cde401-75ca-4408-a6a7-b09e37199512"
ANG=158.6; EAVE=8.2; TOTAL=10.6; W=9.4; D=36.4; OX=0.9; OY=3.6
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-110.06721586,31.71361520)
FOOTPRINTS=[
 {'gersId': 'd3cde401-75ca-4408-a6a7-b09e37199512', 'version': 2, 'outline': [[-110.0671228, 31.7137255], [-110.0672152, 31.7137562], [-110.0673555, 31.7134497], [-110.067263, 31.7134191], [-110.0671228, 31.7137255]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000039b46dbd4b845bc03dd2e0b6b6b63f40d372fb404d845bc03651f0b9b8b63f402b6d718d4f845bc04dd7b8a3a4b63f40c64e78094e845bc07dd756a2a2b63f4039b46dbd4b845bc03dd2e0b6b6b63f40",-110.06721586,31.71361520)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+OX,W2+OX,-D2+OY,D2+OY,0,EAVE)
    s.roof_shed_v(-W2+OX,W2+OX,-D2+OY,D2+OY,EAVE+0.15,EAVE+0.75,over=0.25)
    # Stage 2: openings/features on modelled walls
    for t in (0.2,0.5,0.8):
        s.win(F,t,1.45,0.25,3.3,'arch'); s.win(F,t,1.15,4.5,7.3,'arch')
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92):
        s.win(Lf,t,1.0,1.1,3.2,'arch'); s.win(Lf,t,1.0,4.6,7.2,'arch')
        s.win(Rt,t,1.0,1.1,3.2,'arch'); s.win(Rt,t,1.0,4.6,7.2,'arch')
    s.win(Bk,0.5,1.2,0.25,2.8,'door'); s.win(Bk,0.25,1.0,4.6,7.2); s.win(Bk,0.75,1.0,4.6,7.2)
    # Stage 3: materials/refinement (porches attached, documented features only)
    s.band(-W2+OX,W2+OX,-D2+OY,D2+OY,3.85,4.2,mat='trim',off=0.1)
    s.band(-W2+OX,W2+OX,-D2+OY,D2+OY,7.75,8.2,mat='trim',off=0.12)
    # ornamental front pediment: stepped parapet + finials + flagpole (photo)
    s.box(-W2+OX,W2+OX,D2+OY-0.25,D2+OY+0.08,EAVE,TOTAL-0.7,mat='wall')
    s.box(OX-2.2,OX+2.2,D2+OY-0.25,D2+OY+0.08,TOTAL-0.7,TOTAL-0.15,mat='wall')
    for u in (-W2+OX+0.3,OX-2.2,OX+2.2,W2+OX-0.3): s.column(u,D2+OY-0.05,TOTAL-0.75,TOTAL+0.05,0.13,mat='trim')
    s.column(OX,D2+OY-1.2,TOTAL-0.4,TOTAL+4.6,0.05,mat='trim')
    s.box(OX-1.0,OX+1.0,D2+OY,D2+OY+0.75,4.05,4.22,mat='trim')  # central balcony deck attached to facade
    s.rail(((OX-1.0,D2+OY+0.7),(OX+1.0,D2+OY+0.7)),4.22,5.0,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 10.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
