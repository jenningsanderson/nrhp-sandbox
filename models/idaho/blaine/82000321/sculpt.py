#!/usr/bin/env python3
"""St. Charles of the Valley Catholic Church and Rectory (82000321), Pine and S. 1st Sts., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
1914 one-and-half-story brick-veneer Gothic church, rectangular plan, partially outset corner tower left of centered entrance, shingled gable roof, four bays deep pointed stained-glass windows alternating stone-capped buttresses, pointed double doorway, tower steeple with crossed gables, tent roof and cross, one-story rear extension; 1925 rectory side by side (not modelled). Photo: view from east.
MATCH: Chosen named candidate a3e13bd1 'Saint Charles Borromeo Catholic Church' name-sim 0.64 area 227m2; REJECTED nearer unnamed b1501637 (3.4m, 371m2) as rectory/hall-scale block - church identity by name + tower/nave plan. NumCBldg 2 grouping: rectory separate footprint, not modelled here.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 30deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000321"; NAME='St. Charles of the Valley Catholic Church and Rectory'; GERS="a3e13bd1-bc17-4e23-a2cb-218ee6e8a6ca"
ANG=30; EAVE=5.6; TOTAL=9.4
x0,x1,y0,y1=(-13, 9, -5.6, 5.6)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.38, 0.35, 0.33, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-114.3126722,43.51748128333333)
FOOTPRINTS=[
 {'gersId': 'a3e13bd1-bc17-4e23-a2cb-218ee6e8a6ca', 'version': 3, 'outline': [[-114.3128296, 43.5174204], [-114.3127874, 43.5173676], [-114.3125055, 43.5174859], [-114.3125805, 43.5175799], [-114.3126815, 43.5175375], [-114.3126487, 43.5174964], [-114.3128296, 43.5174204]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000214e716605945cc04124e8d43ac24540756671b504945cc04801fd1939c245407d94111700945cc010525cfa3cc245408237a45101945cc092c8e30e40c245401c2444f902945cc0107a36ab3ec24540c368b16f02945cc01ce670523dc24540214e716605945cc04124e8d43ac24540",-114.3126722,43.51748128333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(-2,0))
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.roof_gable(x0,x1,y0,y1,EAVE,8.6,axis='u',over=0.42)
    s.walls(9,12.6,1.6,6.2,0,6.7)  # corner tower, capped to documented total 9.4 m overall
    s.B.c=tuple(T(-14.7,0)); s.walls(-16.5,-13,-4,4,0,3.7,mat='trim'); s.roof_gable(-16.5,-13,-4,4,3.7,5.5,axis='u',over=0.32)  # rear extension lightened
    s.B.c=tuple(T(-2,0))
    s.win(((9,5.6),(9,-5.6)),0.5,1.85,0.15,3.9,'gothic')  # pointed double doorway
    for t in (0.22,0.5,0.78): s.win(((9,5.6),(9,-5.6)),t,0.85,6.0,8.15,'gothic')
    for seg in (((-13,5.6),(9,5.6)),((9,-5.6),(-13,-5.6))):  # four pointed bays deep, both sides
     for t in (0.155,0.405,0.655,0.905): s.win(seg,t,1.18,1.65,5.05,'gothic')
    for seg in (((-13,5.6),(9,5.6)),((9,-5.6),(-13,-5.6))):  # stone-capped buttresses between bays, seated
     for t in (0.03,0.28,0.53,0.78,0.99):
      u=seg[0][0]+(seg[1][0]-seg[0][0])*t; v=seg[0][1]
      s.box(u-0.36,u+0.36,v-0.48,v+0.48,0,3.1,mat='wall')
      s.box(u-0.44,u+0.44,v-0.56,v+0.56,3.1,3.42,mat='trim')
    # tower: louvered belfry, crossed gables, pinnacles, tent roof + cross, all <= 9.4 m
    for seg in (((12.6,6.2),(12.6,1.6)),((9,6.2),(12.6,6.2)),((12.6,1.6),(9,1.6))):
     s.win(seg,0.5,0.9,4.9,6.45,'gothic')
    s.win(((12.6,6.2),(12.6,1.6)),0.5,1.15,0.15,3.1,'gothic')
    s.roof_gable(8.85,12.75,1.45,6.35,6.7,7.75,axis='u',over=0.12)  # crossed gable 1
    s.roof_gable(8.85,12.75,1.45,6.35,6.7,7.75,axis='v',over=0.12)  # crossed gable 2
    for u,v in ((9.15,1.75),(12.45,1.75),(9.15,6.05),(12.45,6.05)):  # corner pinnacles seated on tower corners
     s.box(u-0.2,u+0.2,v-0.2,v+0.2,6.55,7.35,mat='trim')
     s.cone(u,v,0.3,7.35,8.05,mat='roof',seg=8)
    s.pyramid(10.8,3.9,1.55,1.55,7.55,9.05)  # tent roof
    s.box(10.7,10.9,3.8,4.0,9.0,TOTAL,mat='trim')  # cross, capped at 9.4 m
    s.box(10.5,11.1,3.84,3.96,9.22,9.36,mat='trim')
    s.steps(((9,5.6),(9,-5.6)),0.5,2.7,0.4,2)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 9.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
