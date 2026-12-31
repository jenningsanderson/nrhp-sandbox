#!/usr/bin/env python3
"""Meredith Public Library (84000514), 50 Main St., Meredith.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
Brick Benjamin M. Smith Memorial Library, T plan: 1.5-story hip-roof main block parallel Main St, shallow gable entry pavilion center east facade projecting above cornice, hip rear wing west 2 stories same height; facing brick stretcher bond, granite foundation/watertable, corner pilasters, deep classical entablature modillions/dentils, slate roofs copper gutters; semicircular-arch entry granite plaques/clock pediment, tall 1/1 windows transoms granite sills/lintels, 5 bays east, 3 north/south main; rear wing casements, 2 tall brick chimneys rear main roof. Photo 1 east/south viewed. 1985 expansion in footprint NW not modelled.
MATCH: REASSIGNED confident identity_held: tranche candidates near offset NRHP point are neighbouring fragments, rejected by size/identity; exact-name Overture footprint 5b043ae6 'Benjamin M Smith Memorial Library' class library in same 2026-12-16.0 release ~130m NW of NRHP point, west side Main St. Footprint includes 1985 expansion, original modelled only.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000514"; NAME="Meredith Public Library"; GERS="5b043ae6-a465-4f36-bca4-f27333836745"
ANG=0; EAVE=6.5; TOTAL=10.0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.35, 0.34, 0.36, 1]; ACCENT=[0.78, 0.75, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-71.5005968909091, 43.655225404545455)
FOOTPRINTS=[{'gersId': '5b043ae6-a465-4f36-bca4-f27333836745', 'version': 2, 'outline': [[-71.5007981, 43.6552519], [-71.50075, 43.6552156], [-71.5007501, 43.6552108], [-71.5007641, 43.6552032], [-71.5007734, 43.6551925], [-71.5007768, 43.6551801], [-71.5007738, 43.6551679], [-71.5007652, 43.6551573], [-71.5007519, 43.6551495], [-71.5007538, 43.655081], [-71.5004594, 43.6550766], [-71.5004575, 43.6551453], [-71.5004923, 43.6551458], [-71.5004917, 43.6551656], [-71.5003924, 43.6551641], [-71.5003885, 43.6553032], [-71.5004185, 43.6553036], [-71.5004454, 43.6553239], [-71.5004353, 43.6553309], [-71.5004887, 43.6553713], [-71.5004695, 43.6553846], [-71.5005352, 43.6554342], [-71.5007981, 43.6552519]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000017000000885979130de051c02992544bdfd34540355eba490ce051c01dead21aded3454000be254a0ce051c035fe8ef2ddd34540b220de840ce051c0061eceb2ddd345403beddfab0ce051c0d00a0c59ddd345401da622ba0ce051c0b93e07f1dcd34540656c8dad0ce051c0cbf1af8adcd34540653e7b890ce051c02a9ec431dcd345403b7ab2510ce051c0d13e56f0dbd345404196aa590ce051c0919db7b1d9d3454073fedc8607e051c0fcafce8cd9d345406de2e47e07e051c066d01acddbd345409719db1008e051c04e8e4cd1dbd34540d8da560e08e051c06bbb6477dcd34540af4ad86d06e051c0b381cf6adcd34540d9b27c5d06e051c0697baaf9e0d345400ef450db06e051c0bd7905fde0d34540c19b244c07e051c0c2644fa7e1d34540e5d0c72107e051c075c707e2e1d3454020a1c10108e051c0561eee34e3d345404fc939b107e051c0a9a67fa4e3d34540cc9fcac408e051c008d79244e5d34540885979130de051c02992544bdfd34540",-71.5005968909091,43.655225404545455)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(8,16.5,-6.5,8.5,0,6.5)  # main block east, u=east v=north
    s.roof_hip(8,16.5,-6.5,8.5,6.5,10.0,4.2,over=0.35)
    s.walls(-6,8,-5,5,0,6.5)  # rear wing west
    s.roof_hip(-6,8,-5,5,6.5,9.6,4.0,over=0.3)
    s.walls(15.2,16.8,-1.8,2.8,0,7.6)
    s.roof_gable(15.2,16.8,-1.8,2.8,7.6,9.2,axis='u',over=0.2)
    for v in (-5,-2.8,3.8,6.2):
        s.win(((16.5,-6.5),(16.5,8.5)),(v+6.5)/15,1.15,1.6,5.2,'arch')
    s.win(((16.8,-1.8),(16.8,2.8)),0.5,1.7,0.5,4.6,'arch')
    s.win(((16.8,-1.8),(16.8,2.8)),0.5,0.95,6.2,7.3,'disc')
    for seg in [((8,-6.5),(16.5,-6.5)),((8,8.5),(16.5,8.5))]:
        for t in (0.25,0.5,0.75): s.win(seg,t,1.1,1.6,5.2,'arch')
    for seg in [((-6,-5),(8,-5)),((-6,5),(8,5))]:
        for t in (0.25,0.55,0.82):
            s.win(seg,t,1.15,1.2,3.6); s.win(seg,t,1.0,4.4,6.0)
    s.win(((-6,-5),(-6,5)),0.5,1.15,1.2,3.6)
    s.band(8,16.5,-6.5,8.5,0,1.2,mat='accent',off=0.1)
    s.band(8,16.5,-6.5,8.5,6.05,6.55,mat='trim',off=0.14)
    s.band(-6,8,-5,5,6.1,6.55,mat='trim',off=0.1)
    s.chimney(9.2,-3.5,7.5,10.6,w=1.0,mat='wall'); s.chimney(9.2,5.5,7.5,10.6,w=1.0,mat='wall')
    s.steps(((16.8,-1.8),(16.8,2.8)),0.5,w=2.6,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5/total 10.0m from 1.5-story main + hip roof Photo 1 proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
