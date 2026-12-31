#!/usr/bin/env python3
"""Ashland Town Hall (83001138), 10 Highland St., Ashland.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1871 brick town hall, rectangular gable roof, three bays west gable facade facing Highland St, five bays long sides, tall arched 9/9 windows granite sills arched hood moulds keystones, central double door transom/semicircular window, two arched gable windows and 1871 stone, corbelled rake, brick chimney rear ridge, gabled entry porch. Photo 1 viewed.
MATCH: Chosen 419972c3 v2 score48.6 dist16.4m area242.9 name Ashland Town Hall exact. Rejected 96803702 unnamed 0.7m - NRHP point duplicates St Mark's point; name convergence wins. Identity: confident by name: Ashland Town Hall; nearer unnamed footprint is St Mark's point-error neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 27.8deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="83001138"; NAME='Ashland Town Hall'; GERS="419972c3-05c9-4b06-8f3d-dda3aee4b6cf"
ANG=27.8; EAVE=6.6; TOTAL=11.2
WALL=[0.52, 0.27, 0.22, 1]; ROOF=[0.34, 0.32, 0.32, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-71.63194405, 43.696718325)
FOOTPRINTS=[
 {'gersId': '419972c3-05c9-4b06-8f3d-dda3aee4b6cf', 'version': 2, 'outline': [[-71.6320908, 43.6967237], [-71.6320217, 43.6966281], [-71.6317973, 43.696713], [-71.6318664, 43.6968085], [-71.6320908, 43.6967237]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008f86f82c74e851c08fec003e2ed9454030f7240b73e851c0c07c0d1c2bd94540df4cf15d6fe851c05ad93ee42dd945403edcc47f70e851c094895b0531d945408f86f82c74e851c08fec003e2ed94540",-71.63194405,43.696718325)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.2,10.2,-5.95,5.95,0,6.6); s.roof_gable(-10.2,10.2,-5.95,5.95,6.6,11.2,axis='u',over=.4)
    s.chimney(8.6,0,9.2,12.0,.9,mat='wall')

    F=((-10.2,-5.95),(-10.2,5.95))
    for v in (-3.7,3.7): s.win(F,(v+5.95)/11.9,1.35,1.3,5.1,'arch')
    s.win(F,.5,1.8,.25,4.0,'door'); s.win(F,.5,1.5,4.15,5.5,'arch')
    for v in (-2.2,2.2): s.win(F,(v+5.95)/11.9,1.15,7.2,9.5,'arch')
    for sd in (-5.95,5.95):
     seg=((-10.2,sd),(10.2,sd))
     for t in (.14,.32,.5,.68,.86): s.win(seg,t,1.3,1.3,5.1,'arch')
    for v in (-2.2,2.2): s.win(((10.2,5.95),(10.2,-5.95)),(v+5.95)/11.9,1.1,7.2,9.4,'arch')

    s.band(-10.2,10.2,-5.95,5.95,5.95,6.6,mat='accent',off=.09)
    s.roof_gable(-11.9,-10.05,-1.9,1.9,4.35,5.65,axis='u',over=.18)
    for v in (-1.65,1.65): s.column(-11.65,v,.25,4.35,.13)
    s.box(-10.45,-10.18,-.75,.75,9.75,10.35,mat='trim'); s.steps(F,.5,w=2.6,top=.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 11.2m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
