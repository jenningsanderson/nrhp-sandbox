#!/usr/bin/env python3
"""Chase County Courthouse (89002222), Broadway between 9th and 10th Sts., Imperial.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1910-12 two-story dark-brown-brick Jacobethan/Tudor Revival courthouse on raised battered basement, east front (photo caption: looking W, E facade), pedimented central entry pavilion with stone round arch, faceted columns, recessed double doors, Palladian window and CHASE-COUNTY plaque above, corner towers with round-arched windows and stone coping, 2 bays each side of pavilion on front, 5-bay sides with shallow central pediments, flat asphalt roof behind parapet, limestone lintels/sills/keystones. Photos 1,3,5 viewed.
MATCH: score 29.3, dist 10.7m, area 425.9m2, nearest by far (next 260m); assumptive nearest<=25m on Broadway, identity_held flag. Footprint main block 24.0x15.4m plus centred west rear wing 8.8x6.0m; east entry pavilion protrusion not in ML footprint, modelled from photo. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89002222"; NAME="Chase County Courthouse"; GERS="80267eb9-59fc-44ad-baec-d5d9db89b85e"
ANG=90; EAVE=10.5; TOTAL=12.4
WALL=[0.3, 0.19, 0.15, 1]; ROOF=[0.23, 0.23, 0.25, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-101.6439514125, 40.5204671875)
FOOTPRINTS=[
 {'gersId': '80267eb9-59fc-44ad-baec-d5d9db89b85e', 'version': 2, 'outline': [[-101.6437889, 40.5205775], [-101.64397, 40.5205768], [-101.6439694, 40.5204927], [-101.6440735, 40.5204922], [-101.6440731, 40.5204381], [-101.6439747, 40.5204385], [-101.6439742, 40.5203605], [-101.6437875, 40.5203612], [-101.6437889, 40.5205775]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c8c15bd6336959c048c49448a2424440ba66f2cd366959c03687b542a2424440fc276ecb366959c043273a819f42444019ae0e80386959c05b69087d9f424440ef2e617e386959c0d38b35b79d424440e4fca8e1366959c0268a90ba9d424440f01d90df366959c0abd0402c9b424440b6847cd0336959c0bd0d20329b424440c8c15bd6336959c048c49448a2424440",-101.6439514125,40.5204671875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-12,12,-13.8,1.6,0,EAVE)
    s.walls(-3.2,2.8,1.6,10.3,0,9.2)
    s.box(-12.2,12.2,-14.0,1.8,EAVE,EAVE+0.35,mat='roof')
    s.box(-3.4,3.0,1.6,10.5,9.2,9.5,mat='roof')
    s.walls(-3,3,-15.4,-13.8,0,12.0)
    s.box(-3.2,3.2,-15.6,-13.6,12.0,12.4,mat='trim')
    for u in (-10.8,10.8):
        s.box(u-1.3,u+1.3,-14.1,-11.2,0,11.3,mat='wall')
        s.box(u-1.5,u+1.5,-14.3,-11.0,11.3,11.65,mat='trim')

    F=((12,-13.8),(-12,-13.8)); Bk=((-12,1.6),(12,1.6))
    Lf=((-12,-13.8),(-12,1.6)); Rt=((12,1.6),(12,-13.8))
    for t in (0.16,0.30,0.70,0.84):
        s.win(F,t,1.25,2.2,5.2); s.win(F,t,1.25,6.4,9.6); s.win(F,t,0.9,0.5,1.6)
    for t in (0.045,0.955):
        s.win(F,t,0.85,7.0,9.8,'arch'); s.win(F,t,0.85,2.6,5.2,'arch')
    PF=((3,-15.4),(-3,-15.4))
    s.win(PF,0.5,2.0,0.9,4.4,'arch')
    for t in (0.28,0.5,0.72):
        s.win(PF,t,0.8,5.6,7.6); s.win(PF,t,0.8,8.6,10.4)
    s.win(PF,0.5,1.3,10.7,11.9,'arch')
    for seg in (Lf,Rt):
        for t in (0.14,0.32,0.5,0.68,0.86):
            s.win(seg,t,1.15,2.2,5.2); s.win(seg,t,1.15,6.4,9.6)
    for t in (0.15,0.85):
        s.win(Bk,t,1.1,2.4,5.2); s.win(Bk,t,1.1,6.4,9.6)
    s.win(Bk,0.5,1.1,0.3,2.6,'door')

    s.band(-12,12,-13.8,1.6,1.75,2.0,mat='trim',off=0.09)
    s.band(-12,12,-13.8,1.6,10.15,10.5,mat='trim',off=0.09)
    s.box(-2.6,2.6,-15.55,-15.38,7.95,8.55,mat='trim')
    s.column(-1.7,-15.7,0.9,4.2,0.32,mat='trim'); s.column(1.7,-15.7,0.9,4.2,0.32,mat='trim')
    s.steps(((3,-15.4),(-3,-15.4)),0.5,w=3.4,top=0.9,n=4)
    s.chimney(-6,-6,10.5,11.8,0.9); s.chimney(6,-6,10.5,11.8,0.9)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"eave 10.5/total 12.4m (pavilion) from raised basement + two tall stories in photos; Overture height 7.31m rejected as ML underestimate.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
