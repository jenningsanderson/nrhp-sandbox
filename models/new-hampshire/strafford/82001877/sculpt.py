#!/usr/bin/env python3
"""Canaan Chapel (82001877), Canaan Rd. Barrington.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1881 one-story wood frame 24x40ft, pitched roof, chimney, white clapboards, split-stone foundation no cellar; road facade entrance door + window right at street level + window center of gable above; three 6/6 windows each east/west side with green shutters; rear blank; 18x76ft 8-bay horseshed behind (not modelled, separate).
MATCH: Top candidate eb3d0f2e score24.6 dist15.4m area77m2 10x7.8m vs nomination 12.2x7.3m accepted assumptive (<=25m, rural Canaan Rd, size convergence). Others >105m rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -160.1deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82001877'; NAME='Canaan Chapel'; GERS='eb3d0f2e-ba3b-4b34-93bd-09907dce22e5'
ANG=-160.1; EAVE=3.6; TOTAL=6.0
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.2, 0.38, 0.28, 1]; TEXTURE='clapboard'
ANCHOR=(-71.10075925000001, 43.2025205)
FOOTPRINTS=[
 {'gersId': 'eb3d0f2e-ba3b-4b34-93bd-09907dce22e5', 'version': 2, 'outline': [[-71.100717, 43.202569], [-71.100834, 43.202538], [-71.100801, 43.202472], [-71.100685, 43.202503], [-71.100717, 43.202569]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ae49b72572c651c07a17efc7ed994540cb14731074c651c03f19e3c3ec994540dd99098673c651c0882d3d9aea994540a88c7f9f71c651c0c32b499eeb994540ae49b72572c651c07a17efc7ed994540',-71.10075925000001,43.2025205)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5,5,-3.9,3.9,0,3.6); s.roof_gable(-5,5,-3.9,3.9,3.6,6.0,axis='u',over=0.35)
    s.band(-5,5,-3.9,3.9,0,0.45,mat='accent',off=0.05)
    F=((-5,3.9),(-5,-3.9))
    s.win(F,0.38,1.05,0.1,2.45,'door'); s.win(F,0.72,0.9,0.9,2.5); s.win(F,0.5,0.8,4.15,5.35)
    for t in (0.22,0.5,0.78):
     s.win(((-5,-3.9),(5,-3.9)),t,0.9,0.95,2.65); s.win(((5,3.9),(-5,3.9)),t,0.9,0.95,2.65)
    for t in (0.22,0.5,0.78):
     for vv in (-4.02,4.02):
      u=-5+10*t; s.box(u-0.85,u-0.52,vv-0.05,vv+0.05,0.95,2.65,mat='accent'); s.box(u+0.52,u+0.85,vv-0.05,vv+0.05,0.95,2.65,mat='accent')
    s.chimney(2.8,0,5.0,6.7,0.65,mat='accent'); s.band(-5,5,-3.9,3.9,3.3,3.6,mat='trim',off=0.08)
    s.steps(((-5,3.9),(-5,-3.9)),0.38,w=1.5,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
