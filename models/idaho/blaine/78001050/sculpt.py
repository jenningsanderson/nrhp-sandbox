#!/usr/bin/env python3
"""Blaine County Courthouse (78001050), 1st and Croy Sts., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Two-story brick Italianate courthouse on raised cutstone basement, hipped metal roof with front gablet, tall sash windows with pedimented lintels, entrance porch with columns/balcony on northeast front, stone foundation. Photo: front from northeast.
MATCH: Top candidate score 37.4 at 2.6m area 550m2 height 10.4m matching two-story-plus-basement courthouse; rejected 1237m2 low annex block 9.1m away (modern addition scale/height 4.8m). Margin small - size/height convergence recorded.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 29deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001050"; NAME='Blaine County Courthouse'; GERS="a25e8be7-8366-45ff-8260-854ac766f08c"
ANG=29; EAVE=9.2; TOTAL=12.0
x0,x1,y0,y1=(-11, 11, -9, 9)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-114.31273965,43.5190238625)
FOOTPRINTS=[
 {'gersId': 'a25e8be7-8366-45ff-8260-854ac766f08c', 'version': 2, 'outline': [[-114.3125898, 43.5189783], [-114.3127217, 43.5191501], [-114.3127792, 43.5191269], [-114.3127841, 43.5191333], [-114.3129658, 43.5190599], [-114.3128089, 43.5188556], [-114.3126238, 43.5189303], [-114.3126439, 43.5189565], [-114.3125898, 43.5189783]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000b04a67801945cc0b6ea84e16dc24540f88fe0a103945cc0899bae8273c245409eb70c9304945cc0a8fc10c072c245405d0d9aa704945cc0dde1c0f572c245400ef1b4a107945cc02095078e70c2454074d99e0f05945cc059ac3cdc69c24540e13c410702945cc0a5b3dd4e6cc24540cf728f5b02945cc0f8c5a52a6dc245400b04a67801945cc0b6ea84e16dc24540",-114.31273965,43.5190238625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(x0,x1,y0,y1,0,1.9,mat='accent')
    s.walls(x0,x1,y0,y1,1.9,EAVE)
    s.roof_hip(x0,x1,y0,y1,EAVE,TOTAL,5.5,over=0.55)
    s.walls(-3,3,y1,y1+2.2,0,8.6); s.roof_gable(-3,3,y1,y1+2.2,8.6,10.6,axis='v',over=0.4)
    F=((-11,9),(11,9))
    s.win(((-3,11.2),(3,11.2)),0.5,1.9,1.95,4.6,'door')
    for h in (2.9,6.3):
     for t in (0.1,0.26,0.74,0.9): s.win(F,t,1.25,h,h+2.3)
     for t in (0.38,0.62): s.win(((-3,11.2),(3,11.2)),t,1.1,h+0.4,h+2.5)
    for seg in (((-11,9),(-11,-9)),((11,-9),(11,9))):
     for h in (2.9,6.3):
      for t in (0.22,0.5,0.78): s.win(seg,t,1.2,h,h+2.3)
     for t in (0.3,0.7): s.win(seg,t,1.0,0.5,1.6)
    s.box(-3.4,3.4,11.2,13.4,4.9,5.15,mat='roof')
    for u in (-3.0,3.0): s.column(u,13.1,1.9,4.9,0.17)
    s.rail(((-3.3,13.3),(3.3,13.3)),5.15,6.0,n=8)
    s.steps(((-3,11.2),(3,11.2)),0.5,3.2,1.95,7)
    s.band(x0,x1,y0,y1,5.75,6.05,mat='trim')
    s.chimney(7,-3,10.6,12.6,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 12.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
