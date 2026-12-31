#!/usr/bin/env python3
"""Newark Passenger Station (S. College Ave. and Amtrak Conrail RR, Newark).
Evidence: Text Sec.7: brick 1.5-story 'T plan' hipped cross-gable, three-bay facade to tracks, doors in outside bays, Gothic-arched windows, segmental door arches, granite foundation/sills, trapezoidal telegraph window projecting center bay supporting porch hood on brackets, rear wing 17'3x16'6 gable intersecting main roof forming facade dormer, six gable dormers, steep ~1.5:1 roofs black slate/asphalt. Photos pp.1,3 viewed.
MATCH: Top candidate chosen: named 'Newark', class train_station, score 37.3, 2.7 m, 177.6 m2, T-plan footprint at S. College Ave/railroad. Newer 'Newark Rail Station' candidate 86 m away rejected (modern station). Identity confident.
Frame u at 21 deg from east; anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="82002346"; NAME="Newark Passenger Station"; GERS="33b633a0-65bb-435d-adc6-71e0ef219c39"
ANG=21; EAVE=4.6; TOTAL=9.8
WALL=[0.48, 0.27, 0.22, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.14, 0.17, 0.22, 1]; TEXTURE="brick"  # stage-5: dark glass/doors, not pale cream
ANCHOR=(-75.7527571125, 39.670361837499996)
FOOTPRINTS=[
 {'gersId': '33b633a0-65bb-435d-adc6-71e0ef219c39', 'version': 2, 'outline': [[-75.7528469, 39.6703341], [-75.7528176, 39.6702706], [-75.7526312, 39.6703283], [-75.7526696, 39.6704049], [-75.7527304, 39.6703881], [-75.7527455, 39.6704205], [-75.7528199, 39.6703999], [-75.7527958, 39.6703483], [-75.7528469, 39.6703341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000004799c3a42ef052c06172fe81cdd543409bf6de292ef052c0333c516dcbd54340c07c0d1c2bf052c0a90a5751cdd54340612c1dbd2bf052c0014ae8d3cfd543401fad20bc2cf052c05490fa46cfd54340842d76fb2cf052c0b308c556d0d54340cb9184332ef052c0efdef6a9cfd543403c646fce2df052c0f0b61cf9cdd543404799c3a42ef052c06172fe81cdd54340",-75.7527571125,39.670361837499996)
T,_th=uv_transform(ANG)
_T0=T; T=lambda u,v: _T0(u,v-2.1)  # stage-5: whole model ~2.1 m south (v-) into the T footprint; track facade to its south edge, rear wing no longer overshoots north

def massing(s):
    s.walls(-8.5,8.5,-5.5,3.5,0,4.6)  # main block, facade south (v-)
    s.walls(-2.6,2.6,3.5,8.3,0,4.6)  # rear T wing
    s.roof_hip(-8.5,8.5,-5.5,3.5,4.6,9.4,inset=4.5,over=0.5)
    s.roof_gable(-2.6,2.6,3.5,8.6,4.6,9.4,axis="v",over=0.4)
    s.box(-1.4,1.4,-7.0,-5.5,0,3.4,mat='wall')  # trapezoidal telegraph bay (rect approx)
def openings(s):
    for u in (-6.5,-4.8,4.8,6.5): s.win(((u-0.5,-5.5),(u+0.5,-5.5)),0.5,0.95,1.0,3.6,"gothic")
    s.win(((-8.5,-5.5),(8.5,-5.5)),0.16,1.5,0.1,3.3,"door"); s.win(((-8.5,-5.5),(8.5,-5.5)),0.84,1.5,0.1,3.3,"door")
    s.win(((-1.4,-7.0),(1.4,-7.0)),0.5,1.8,0.9,3.1,"gothic")
    for v in (-3,0.5): s.win(((-8.5,v-0.5),(-8.5,v+0.5)),0.5,0.95,1.0,3.6,"gothic"); s.win(((8.5,v+0.5),(8.5,v-0.5)),0.5,0.95,1.0,3.6,"gothic")
    s.dormer(-5.5,-4.6,'S',5.2,w=1.5,h=2.2,depth=1.8); s.dormer(5.5,-4.6,'S',5.2,w=1.5,h=2.2,depth=1.8)
    s.dormer(0,-4.8,'S',5.6,w=1.8,h=2.6,depth=2.0)  # cross-gable facade dormer
    s.dormer(-7.6,-1,'W',5.2,w=1.4,h=2.0,depth=1.6); s.dormer(7.6,-1,'E',5.2,w=1.4,h=2.0,depth=1.6)
def refine(s):
    s.band(-8.5,8.5,-5.5,3.5,0,0.55,mat='roof',off=0.08)  # stage-5: dark granite foundation (was cream trim)
    s.band(-8.5,8.5,-5.5,3.5,3.85,4.05,mat='roof',off=0.07)  # dark belt course
    s.roof_shed_v(-8.2,8.2,-7.3,-5.4,3.55,4.15,over=0.15)  # porch hood
    s.brackets(((-8.2,-6.6),(8.2,-6.6)),3.55,n=6)
    s.chimney(0,4.5,8.6,10.4,w=0.9)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Heights from nomination stories + photo proportions; see README.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
