#!/usr/bin/env python3
"""Danville Town House (00001465), 210 Main St., NH 111A, Danville.
Evidence: NPS nomination Section 7 + photos as noted. 1886 Danville Town Hall, gable-front west to Main St: 2-story main block, 1-story projecting front pavilion, shallow rear addition, granite foundation, clapboard/vinyl imitation, steep asphalt gables with shallow parapets, paired brick interior-end chimneys at front gable, weathervane (original ventilator removed 1930s), open hipped porch across pavilion front on square posts, double doors north half of pavilion front, 3-part colored-glass window above porch, sign, louvered peak opening, main sides 4 evenly spaced 1/1 windows each level (upper with colored transoms), rear addition 10ft deep. Photos 1-2 viewed.
MATCH: Top candidate 86865271 score53.2 dist7.1m area299.6 name 'Danville Town Hall' - confident. Rejected 814dde6c 500m2 rectangle south (other municipal building), 873a536b Danville Baptist Church 128m north.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -4deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="00001465"; NAME='Danville Town House'; GERS="86865271-ab77-4cc4-affa-6e9cc9c344b2"
ANG=-4; EAVE=7.2; TOTAL=11.2
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.35, 0.3, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-71.12270989999999, 42.91528993)
FOOTPRINTS=[
 {'gersId': '86865271-ab77-4cc4-affa-6e9cc9c344b2', 'version': 2, 'outline': [[-71.1228484, 42.9153309], [-71.1228562, 42.9152509], [-71.1227762, 42.9152467], [-71.1227782, 42.9152264], [-71.1225492, 42.9152145], [-71.1225401, 42.9153092], [-71.1225695, 42.9153107], [-71.1225672, 42.9153344], [-71.1228061, 42.9153468], [-71.1228079, 42.9153288], [-71.1228484, 42.9153309]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006b1789bfdcc751c056421c9029754540184740e0dcc751c0399105f1267545408aeeb490dbc751c0ce22cacd267545405a6a1899dbc751c0c937802326754540a98999d8d7c751c09929adbf25754540b57c6eb2d7c751c02ddd13da287545402c7fbe2dd8c751c0e516a9e628754540fde31824d8c751c0af7378ad29754540f5cf1d0edcc751c0c73f7d152a754540308caa15dcc751c0208b7e7e297545406b1789bfdcc751c056421c9029754540",-71.12270989999999,42.91528993)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.3,11.3,-6.5,5.7,0,7.2); s.roof_gable(-8.3,11.3,-6.5,5.7,7.2,11.2,axis='u',over=0.35)
    s.walls(-11.6,-8.3,-5.1,3.7,0,3.8); s.roof_gable(-11.6,-8.3,-5.1,3.7,3.8,6.4,axis='u',over=0.3)
    s.walls(11.3,13.7,-6.5,3.1,0,3.4); s.roof_gable(11.3,13.7,-6.5,3.1,3.4,5.2,axis='u',over=0.25)
    for v in (-6.5,5.7):
        for u in (-4.5,0.5,5.5,10.0):
            t=(u+8.3)/19.6; s.win(((-8.3,v),(11.3,v)),t,0.95,1.2,3.1); s.win(((-8.3,v),(11.3,v)),t,0.95,4.3,6.4)
    s.win(((-11.6,-5.1),(-11.6,3.7)),0.68,1.9,0.15,2.7,'door')
    s.win(((-11.6,-5.1),(-11.6,3.7)),0.5,2.6,4.1,5.6)  # three-part colored window above porch
    s.win(((-11.6,-5.1),(-11.6,3.7)),0.5,0.7,5.85,6.25)  # louvered peak
    s.win(((-8.3,-6.5),(-8.3,5.7)),0.5,0.9,8.2,9.6)  # attic window above pavilion
    s.win(((13.7,-6.5),(13.7,3.1)),0.5,0.9,3.9,4.9)
    s.box(-12.9,-11.5,-5.3,3.9,3.05,3.25,mat='trim')  # porch roof slab (hipped in photo, slab approximation)
    for v in (-4.9,0.0,3.5): s.column(-12.65,v,0,3.05,0.11)
    s.steps(((-11.6,-5.1),(-11.6,3.7)),0.68,w=2.2,top=0.45,n=3)
    s.chimney(-6.8,-3.4,8.6,12.0,0.85,mat='accent'); s.chimney(-6.8,2.6,8.6,12.0,0.85,mat='accent')
    s.band(-8.3,11.3,-6.5,5.7,0,0.55,mat='accent',off=0.07)  # granite foundation
    s.column(-8.3,-0.4,11.2,12.3,0.05)  # weathervane post
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.2/total 11.2m from 2-story form + steep gable in photos; Overture height 5.39 not used as ridge.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
