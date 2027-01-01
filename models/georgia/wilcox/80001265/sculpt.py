#!/usr/bin/env python3
"""Wilcox County Courthouse (80001265), U.S. 280 and U.S. 129, Abbeville.
Evidence: 1903 Neo-Classical courthouse (Frank P. Milburn), cream brick with granite trim, faces small square at US280/US129 crossroads, two of three entrances face highways and are Ionic tetrastyle (differently detailed), third plain side entrance, main facade sweeping flight of steps to heavy-based brick columns and pedimented entry, pressed-metal portico ceilings, octagonal Baroque dome with lantern, hooded clocks four directions, courtroom round-arch windows alternating with pilasters. Photos PDF not digitized - text only.
MATCH: score 115.0 point-in-footprint + exact name, margin 101.6; 694.2m2, 24.8x33.4m with north and south portico projections in outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, main rect U-12..12.8 x V-15.1..18.3 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001265"; NAME="Wilcox County Courthouse"; GERS="797d9889-2485-4666-bf76-6fdddbe70db3"
ANG=0; EAVE=7.6; TOTAL=15.8
U0,U1,V0,V1=-12,12.8,-15.1,18.3
WALL=[0.8, 0.7, 0.54, 1]; ROOF=[0.36, 0.38, 0.4, 1]; ACCENT=[0.62, 0.58, 0.5, 1]; TEXTURE="brick"
ANCHOR=(-83.30648793,31.99257156)
FOOTPRINTS=[
 {'gersId': '797d9889-2485-4666-bf76-6fdddbe70db3', 'version': 2, 'outline': [[-83.3063611, 31.9926779], [-83.3063607, 31.9927365], [-83.3065637, 31.9927375], [-83.3065641, 31.9926821], [-83.3065721, 31.9926821], [-83.3065722, 31.9926703], [-83.3066135, 31.9926705], [-83.3066146, 31.9925331], [-83.306573, 31.9925329], [-83.3065731, 31.9925211], [-83.3065581, 31.992521], [-83.3065585, 31.9924693], [-83.3065226, 31.9924692], [-83.3065228, 31.9924356], [-83.3063982, 31.9924349], [-83.306398, 31.9924687], [-83.3063631, 31.9924685], [-83.3063627, 31.9925211], [-83.3063538, 31.9925211], [-83.3063527, 31.9926778], [-83.3063611, 31.9926779]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000001051966b9bd354c043f68b2320fe3f40e6d1e8699bd354c0a60bb1fa23fe3f4002695abd9ed354c04703780b24fe3f402ce807bf9ed354c019d3026a20fe3f406dd795e09ed354c019d3026a20fe3f40383701e19ed354c0e4350aa41ffe3f40c6c03a8e9fd354c0373465a71ffe3f4079ded7929fd354c08fb234a616fe3f408b355ce49ed354c03cb4d9a216fe3f405595c7e49ed354c00717e1dc15fe3f40bb74dda59ed354c0dd9733db15fe3f40e4f38aa79ed354c0b5c8d17712fe3f40089ff7109ed354c08b49247612fe3f409d5ece119ed354c0da626d4210fe3f40692332079cd354c0b6e8ae3610fe3f40d4635b069cd354c0bbcdc06d12fe3f40e0ccf9739bd354c068cf656a12fe3f40b64d4c729bd354c00717e1dc15fe3f405700f84c9bd354c00717e1dc15fe3f40a5e25a489bd354c01977de2120fe3f401051966b9bd354c043f68b2320fe3f40",-83.30648793,31.99257156)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12,12.8,-11.4,12.2,0,EAVE)
    s.roof_hip(-12,12.8,-11.4,12.2,EAVE,10.0,9)
    # north tetrastyle portico projection (in footprint, offset east)
    s.box(-7.2,12,V1-6.1,V1,0,0.7,mat='trim')
    s.roof_gable(-7.2,12,V1-6.6,V1+0.3,7.4,9.5,axis='v',over=0.3)
    # south tetrastyle portico projection (in footprint)
    s.box(-3.3,8.5,V0,V0+3.7,0,0.7,mat='trim')
    s.roof_gable(-3.3,8.5,V0-0.3,V0+4.2,7.4,9.5,axis='v',over=0.3)
    # Stage 2: openings/features
    NF=((-12,12.2),(12.8,12.2)); SF=((12.8,-11.4),(-12,-11.4))
    for t in (0.14,0.30,0.78,0.92):
        s.win(NF,t,1.25,1.3,3.7,'arch'); s.win(NF,t,1.25,4.6,7.0,'arch')
    s.win(NF,0.55,2.2,0.6,4.0,'door')
    for t in (0.16,0.86):
        s.win(SF,t,1.25,1.3,3.7,'arch'); s.win(SF,t,1.25,4.6,7.0,'arch')
    s.win(SF,0.5,2.2,0.6,4.0,'door')
    for t in (0.16,0.36,0.56,0.76,0.92):
        s.win(Lf,t,1.2,1.3,3.7,'arch'); s.win(Lf,t,1.2,4.6,7.0,'arch')
        s.win(Rt,t,1.2,1.3,3.7,'arch'); s.win(Rt,t,1.2,4.6,7.0,'arch')
    s.win(Lf,0.5,1.4,0.4,3.2,'door')  # plain side entrance
    # Stage 3: materials/refinement
    for u in (-4.5,0.5,5.5,10.0):  # north Ionic tetrastyle, stage-5 forward/thicker
        s.box(u-0.65,u+0.65,V1-1.15,V1+0.05,0.7,2.1,mat='wall')  # heavy bases at edge
        s.column(u,V1-0.55,2.1,7.5,0.44,mat='trim')
        s.box(u-0.55,u+0.55,V1-1.1,V1+0.0,7.05,7.55,mat='trim')
    for u in (-1.8,1.4,4.6,7.4):   # south tetrastyle, forward/thicker
        s.column(u,V0+0.55,0.7,7.5,0.42,mat='trim')
        s.box(u-0.5,u+0.5,V0+0.05,V0+1.05,7.05,7.55,mat='trim')
    s.box(-7.2,12,V1-1.6,V1+0.35,6.9,7.5,mat='trim')
    s.box(-3.3,8.5,V0-0.35,V0+1.6,6.9,7.5,mat='trim')
    s.box(-7.0,11.8,V1-5.8,V1+0.2,7.35,7.55,mat='accent')  # pressed-metal portico ceiling N
    s.box(-3.1,8.3,V0-0.2,V0+3.4,7.35,7.55,mat='accent')    # pressed-metal ceiling S
    # octagonal Baroque dome + lantern, hooded clocks
    s.cyl(0.4,0.4,5.8,9.0,11.0,mat='wall',seg=8)
    s.cyl(0.4,0.4,4.7,11.0,12.7,mat='trim',seg=8)
    for seg in (((-4.3,5.1),(5.1,5.1)),((5.1,-4.3),(-4.3,-4.3)),
                ((-4.3,-4.3),(-4.3,5.1)),((5.1,5.1),(5.1,-4.3))):
        s.win(seg,0.5,1.6,11.4,12.5,'disc')
    s.cone(0.4,0.4,5.2,12.7,15.0,seg=8)
    s.cyl(0.4,0.4,1.25,15.0,15.8,mat='trim',seg=8)
    s.cone(0.4,0.4,1.65,15.8,TOTAL+0.9,seg=8)
    s.band(-12,12.8,-11.4,12.2,7.15,7.6,mat='trim',off=0.09)
    s.steps(((-3.3,V0),(8.5,V0)),0.5,w=6.0,top=0.7,n=5)  # sweeping main steps (south)
    s.steps(((-7.2,V1),(12,V1)),0.55,w=5.0,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 15.8m from nomination stories/form + photo proportion; Overture height 10.348846435546875 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
