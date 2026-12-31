#!/usr/bin/env python3
"""Little Red School House 1835 District No. 7 (80000320), S of Newport on NH 10, Newport.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. 1835 District No.7 one-room schoolhouse, 1.5-story gable-roofed, fieldstone foundation, entrance on one gabled end, two windows on each of other three walls with 12/8 sash, coved ceiling/stove chimney inside, flagpole and single folding shutters added, District No.7-1835 sign (lettering not modelled). Photo viewed: dark red walls, white trim/shutters, stone foundation, snow roof.
MATCH: Chosen db7d0478 nearest (8.4m,88.8m2,12.4x7.2m) south of Newport on NH 10; size/form match one-room schoolhouse, larger 040cca95/64ebdc02 are neighbouring houses. Assumptive nearest <=25m, identity_held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 42deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000320"; NAME="Little Red School House 1835 District No. 7"; GERS="db7d0478-9c38-4ed1-a87c-d96864b5767c"
ANG=42; EAVE=3.6; TOTAL=5.7
WALL=[0.48, 0.16, 0.13, 1]; ROOF=[0.42, 0.4, 0.4, 1]; ACCENT=[0.93, 0.91, 0.86, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1680605,43.33568755)
FOOTPRINTS=[
 {'gersId': 'db7d0478-9c38-4ed1-a87c-d96864b5767c', 'version': 1, 'outline': [[-72.1679736, 43.3357005], [-72.1680334, 43.335749], [-72.1681474, 43.3356746], [-72.1680876, 43.3356261], [-72.1679736, 43.3357005]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d9a55714c00a52c01c60e63bf8aa4540af68290fc10a52c01555bfd2f9aa454013fa4fedc20a52c0878ca262f7aa45403e377ef2c10a52c08e97c9cbf5aa4540d9a55714c00a52c01c60e63bf8aa4540",-72.1680605,43.33568755)
T,_th=uv_transform(ANG)
W=12.4; D=7.2
F=((-W/2,-D/2),(-W/2,D/2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W/2,W/2,-D/2,D/2,0,EAVE)
    s.roof_gable(-W/2,W/2,-D/2,D/2,EAVE,5.7,axis='u',over=0.3)
    s.win(F,0.5,1.15,0.25,2.55,'door')
    for seg in (((-W/2,-D/2),(W/2,-D/2)),((W/2,D/2),(-W/2,D/2)),((W/2,D/2),(W/2,-D/2))):
     for t in (0.32,0.68): s.win(seg,t,1.0,1.25,2.95)
    s.band(-W/2,W/2,-D/2,D/2,0,0.75,mat='roof',off=0.1)  # dark fieldstone foundation
    for cu in (-W/2,W/2):
     for cv in (-D/2,D/2): s.box(cu-0.14,cu+0.14,cv-0.14,cv+0.14,0.75,EAVE,mat='trim')  # corner boards
    for seg in (((-W/2,-D/2),(W/2,-D/2)),((W/2,D/2),(-W/2,D/2))):
     for t in (0.32,0.68):
      a=(seg[0][0]+(seg[1][0]-seg[0][0])*t,seg[0][1]+(seg[1][1]-seg[0][1])*t)
      s.box(a[0]-0.85,a[0]-0.55,a[1]-0.06,a[1]+0.06,1.25,2.95,mat='trim')
      s.box(a[0]+0.55,a[0]+0.85,a[1]-0.06,a[1]+0.06,1.25,2.95,mat='trim')  # folding shutters
    s.box(-W/2-0.16,-W/2-0.02,-1.15,1.15,2.72,3.28,mat='trim')  # District No.7-1835 sign board (lettering not modelled)
    s.box(-W/2-0.2,-W/2-0.14,-1.02,1.02,2.82,3.18,mat='roof')  # sign face
    s.chimney(3.8,0,5.0,6.15,0.45)  # small stove chimney
    s.column(-W/2-0.7,-D/2-0.7,0,7.2,0.035)  # flagpole at entrance corner
    s.steps(F,0.5,w=1.6,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/ridge 5.7m from 1.5-story one-room form and photo proportions.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
