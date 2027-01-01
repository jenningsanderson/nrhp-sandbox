#!/usr/bin/env python3
"""Blackburn Methodist Church (84003398), D St. and 4th Ave., Blackburn.
Evidence read/viewed: 1904 Blackburn Methodist Church, one-story clapboard Carpenter Gothic, gabled roof, facade north two 1/1 windows, east side same + round window in gable end, south rear three-sided bay shed roof with 1/1 in outer bays + flanking windows + rear door east of bay, brick end chimney, triangular arches above windows, decorative wood trim, round gable windows, bell tower double wood paneled entry stoop iron railings Gothic arch transom, 1/1 window in tower, square belfry original bell, octagonal tent roof steep fish-scale shingles urn finial, native sandstone foundation. Photo viewed: white church, tower projecting on long side near gable end, steep tent spire.
MATCH: score 39.9, dist 0.1m, area 149.0m2, 14.2x10.5m; identity confident.
Frame: u at 1.43deg from east, u -7.09..7.09m, v -5.25..5.25m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84003398"; NAME="Blackburn Methodist Church"; GERS="f0357b14-746e-452f-aca6-d0090bf6fe06"
ANG=1.43; EAVE=4.35; TOTAL=10.6; U0=-7.09; U1=7.09; V0=-5.25; V1=5.25; W=U1-U0; D=V1-V0
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.52, 0.5, 0.48, 1]; ACCENT=[0.35, 0.33, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-96.59485337,36.3719669)
FOOTPRINTS=[
 {'gersId': 'f0357b14-746e-452f-aca6-d0090bf6fe06', 'version': 4, 'outline': [[-96.5949339, 36.3720128], [-96.594931, 36.3719178], [-96.5947728, 36.371921], [-96.5947758, 36.372016], [-96.5949339, 36.3720128]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000008f2a265132658c0c1d88c1d9e2f42401a187959132658c06fe6a1009b2f42403923efc1102658c00ad9791b9b2f4240f15c84ce102658c05ccb64389e2f424008f2a265132658c0c1d88c1d9e2f4240",-96.59485337,36.3719669)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0+2.6,U1,V0+1.2,V1-1.2,0,EAVE)
    s.roof_gable(U0+2.6,U1,V0+1.2,V1-1.2,EAVE,7.15,axis='u',over=0.35)
    # Stage 2: openings/features
    for t in (0.30,0.58,0.86): s.win(Bk,t,0.95,1.25,3.15,'gothic')
    for t in (0.42,0.72): s.win(F,t,0.95,1.25,3.15,'gothic')
    s.win(Rt,0.5,0.85,4.85,5.7,'disc'); s.win(Lf,0.5,0.85,4.85,5.7,'disc')
    # Stage 3: materials/refinement
    s.walls(U0+3.4,U0+6.1,V0-0.55,V0+1.35,0,6.15)
    s.win(((U0+3.4,V0-0.56),(U0+6.1,V0-0.56)),0.5,1.45,0.18,2.85,'gothic')
    s.win(((U0+3.4,V0-0.56),(U0+6.1,V0-0.56)),0.5,0.85,3.55,5.15,'gothic')
    s.box(U0+3.25,U0+6.25,V0-0.72,V0+1.5,6.15,6.42,mat='trim')
    s.cone(U0+4.75,V0+0.4,1.95,6.42,10.15,mat='roof',seg=8)
    s.column(U0+4.75,V0+0.4,10.05,10.6,0.09,mat='accent')
    s.steps(((U0+3.4,V0-0.56),(U0+6.1,V0-0.56)),0.5,w=1.9,top=0.42,n=3)
    s.chimney(U1-0.65,0,6.15,7.55,0.62,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.35m/total 10.6m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
