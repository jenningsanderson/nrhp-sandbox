#!/usr/bin/env python3
"""Avoca Public School (79003715), Cole Ave. and 2nd St., Avoca.
Evidence: Red brick two-story Avoca Public School, rectangular plan, projecting front-facade entrance extension with gable roof and original bell tower atop it, raised rough-cut stone basement with stone water table, tall double-hung windows with heavy stone sills/lintels, three windows per floor on each end, paired rear windows, five small arched windows in each end gable. Section 7 read; Photos PDF viewed (end elevation with bell tower and chimney).
MATCH: Score 90.0 point-in-footprint, area 225.3 m2, margin 84.5 over next candidate; rotated square-ish footprint 16.4x15.6 m on footprint axes.
Frame: u width 16.4 m at 33.4 deg, v depth 15.6 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003715"; NAME="Avoca Public School"; GERS="4a130b01-f922-4159-962a-083feb5b762b"
ANG=33.4; EAVE=7.5; TOTAL=12.5
U0=-8.2; U1=8.2; V0=-7.8; V1=7.8; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.8, 0.75, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-95.64754308, 43.94713035)
FOOTPRINTS=[
 {'gersId': '4a130b01-f922-4159-962a-083feb5b762b', 'version': 4, 'outline': [[-95.6476748, 43.9471407], [-95.6475634, 43.9470361], [-95.6474114, 43.94712], [-95.6475227, 43.9472246], [-95.6476748, 43.9471407]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000601c018173e957c0f39a0de83bf945408a45c2ad71e957c0d1d09a7a38f94540af8339306fe957c09ab1683a3bf94540bafa0c0371e957c0bc7bdba73ef94540601c018173e957c0f39a0de83bf94540",-95.64754308,43.94713035)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,10.8,axis='v',over=0.35)
    s.walls(CU-2.6,CU+2.6,V1-0.6,V1+1.3,0,7.0)  # projecting entrance extension
    s.roof_gable(CU-2.6,CU+2.6,V1-0.6,V1+1.3,7.0,8.9,axis='v',over=0.25)
 
    # Stage 2: openings/features
    for t in (0.16,0.5,0.84):
        s.win(Lf,t,1.0,1.3,3.6); s.win(Lf,t,1.0,4.4,6.8)
        s.win(Rt,t,1.0,1.3,3.6); s.win(Rt,t,1.0,4.4,6.8)
    for t in (0.3,0.42,0.58,0.7):
        s.win(Bk,t,0.95,1.3,3.6); s.win(Bk,t,0.95,4.4,6.8)
    for t in (0.14,0.86):
        s.win(F,t,1.0,1.3,3.6); s.win(F,t,1.0,4.4,6.8)
    s.win(((CU-2.6,V1+1.3),(CU+2.6,V1+1.3)),0.5,1.5,0.3,3.0,'door')
    for i,t in enumerate((0.32,0.41,0.5,0.59,0.68)):
        s.win(F,t,0.45,8.1,9.1,'arch')  # five small arched gable windows
 
    # Stage 3: materials/refinement
    s.band(U0,U1,V0,V1,0.85,1.15,mat='trim',off=0.09)  # stone water table over raised basement
    s.box(CU-1.15,CU+1.15,V1-0.2,V1+1.5,8.6,10.6,mat='trim')  # bell tower stage
    s.win(((CU-1.15,V1+1.5),(CU+1.15,V1+1.5)),0.5,1.0,9.0,10.3,'arch')
    s.pyramid(CU,V1+0.65,1.45,1.15,10.6,TOTAL,mat='roof')
    s.chimney(U1-1.2,CV,8.2,11.4,0.9)
    s.steps(((CU-2.6,V1+1.3),(CU+2.6,V1+1.3)),0.5,w=2.4,top=0.45,n=3)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5 m / ridge 10.8 m / bell tower total 12.5 m from two stories on raised basement and photo proportion.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
