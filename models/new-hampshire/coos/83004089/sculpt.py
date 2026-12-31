#!/usr/bin/env python3
"""Stark Union Church (83004089), NH 110, Stark, Coos County NH.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-coos-1). 1853 Stark Union Church: 1-story clapboard on split granite, long elevation borders NH110, main 36ft wide x46ft deep +9ft apse, south gable front central 12/12 window flanked by 2 doorways, low pediment lintels, side elevations 3 bays 12/12 windows, panelled pilaster cornerboards Greek Revival, 2-stage square tower above entrance with arched belfry, pilaster strips, crenellation between pointed pinnacles both stages, partial chimney behind tower. Southwest/front photo viewed (road along long side).
MATCH: REJECT top 4017fa0b Stark Town Hall 115.8m and ac8b63f4 Stark Village Inn 35.5m NW. Chosen 667d5b06 dist29.4m area139.6, 9.1x15.1m unnamed ML rectangle south of NRHP point, long axis NE-SW paralleling NH110, south gable end, size near 36x55ft incl apse (ML shrink), latitude matches published church lat. 25-50m WITH size/orientation/road convergence; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point [-71.40776890699993, 44.60121140700005].
Frame: u width 9.1m at -26deg, v depth 15.1m. Heights eave 4.3m/total 11.8m from nomination form/photo proportion (Overture height None not used as total).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004089"; NAME="Stark Union Church"; GERS="667d5b06-e96e-42ef-af5e-02d0d07040de"
ANG=-26; EAVE=4.3; TOTAL=11.8; W=9.1; D=15.1
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.2, 0.25, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.407567500,44.600905500)
FOOTPRINTS=[
 {'gersId': '667d5b06-e96e-42ef-af5e-02d0d07040de', 'version': 4, 'outline': [[-71.407474, 44.600949], [-71.407577, 44.600985], [-71.407661, 44.600862], [-71.407558, 44.600826], [-71.407474, 44.600949]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000019fed30d14da51c02ec896e5eb4c46408466d7bd15da51c07b319413ed4c4640b3b6291e17da51c05fb4c70be94c4640484e266e15da51c0124bcadde74c464019fed30d14da51c02ec896e5eb4c4640",-71.407567500,44.600905500)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.55,4.55,-7.55,5.2,0,4.3)  # main body
    s.roof_gable(-4.55,4.55,-7.55,5.2,4.3,7.3,axis='v',over=0.35)
    s.walls(-3.2,3.2,5.2,7.55,0,3.6)  # apse
    s.roof_gable(-3.2,3.2,5.2,7.55,3.6,5.6,axis='v',over=0.25)
    s.walls(-1.35,1.35,-7.3,-4.6,6.4,8.7)  # tower stage 1 on ridge/front
    s.walls(-1.15,1.15,-7.1,-4.8,8.7,10.9)  # belfry stage
    s.box(-1.45,1.45,-7.4,-4.5,10.9,11.15,mat='trim')  # crenellated cap slab
    s.chimney(0,-3.6,6.8,8.4,w=0.6,mat='accent')

    s.win(((-4.55,-7.55),(4.55,-7.55)),0.5,1.25,1.5,3.5,'rect')  # central 12/12
    for t in (0.18,0.82): s.win(((-4.55,-7.55),(4.55,-7.55)),t,1.05,0.15,2.75,'door')
    for v in (-4.5,-0.5,3.5):  # 3-bay sides
        s.win(((-4.55,v-1),(-4.55,v+1)),0.5,1.2,1.5,3.5,'rect')
        s.win(((4.55,v+1),(4.55,v-1)),0.5,1.2,1.5,3.5,'rect')
    s.win(((-1.15,-7.1),(1.15,-7.1)),0.5,1.15,9.15,10.6,'arch')  # belfry arch front
    s.win(((-1.15,-4.8),(-1.15,-7.1)),0.5,1.15,9.15,10.6,'arch')
    s.win(((1.15,-7.1),(1.15,-4.8)),0.5,1.15,9.15,10.6,'arch')

    for u in (-4.55,4.55): s.box(u-0.22,u+0.22,-7.75,-7.35,0,4.3,mat='trim')  # pilaster cornerboards
    for u in (-2.7,0,2.7): s.box(u-0.85,u+0.85,-7.8,-7.5,3.55,3.8,mat='trim')  # pediment lintels approx
    for (u,v) in ((-1.35,-7.3),(1.35,-7.3),(-1.35,-4.6),(1.35,-4.6)):
        s.cone(u,v,0.22,8.55,9.5,mat='trim',seg=6)  # stage-1 pinnacles
        s.cone(u*0.92,v+0.12,0.2,11.05,11.8,mat='trim',seg=6)  # cap pinnacles
    s.band(-4.55,4.55,-7.55,5.2,0,0.4,mat='accent',off=0.06)  # granite slabs
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 11.8m from nomination + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
