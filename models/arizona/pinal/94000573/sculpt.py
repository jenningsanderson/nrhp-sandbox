#!/usr/bin/env python3
"""First Presbyterian Church of Florence (94000573), 225 E. Butte Ave., Florence.
Evidence read/viewed: 1931 Spanish Colonial Revival church, Section 7 + photos: red common brick, mission tile roof, approx 80 ft N-S, nave 32 ft wide, south single-story wings 60 ft wide, bell tower west side 12 ft square, walls 31 ft high, open belfry with wood balusters and tile roof, buttressed sanctuary side walls with 8-ft bays, semicircular arched main entry with white tile cross in tympanum, circular stained-glass rose window above, pent tile roofs over wing parapets, two chimneys.
MATCH: chosen GERS score 32.0 dist 8.0m area 338m2 margin 22.3 over next candidate; awaiting judge; identity assumptive - score 32.0, nearest 8.0m, margin 22.3, size/form converge with Section 7 dimensions.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.1deg, modelled extent 25.3x15.2m, front -u.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): saturated red common-brick walls, dark glass accent, enlarged semicircular arched entry + rose window + tile cross on front, dense arched bays with buttresses both sides, open belfry all faces. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000573"; NAME="First Presbyterian Church of Florence"; GERS="f15d8752-31bf-45a5-b85c-d140aa28c98e"
ANG=89.14; EAVE=6.0; TOTAL=9.0; W=25.3; D=15.2
WALL=[0.54, 0.21, 0.15, 1]; ROOF=[0.7, 0.36, 0.24, 1]; ACCENT=[0.14, 0.18, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-111.3850538,33.0309632)
FOOTPRINTS=[
 {'gersId': 'f15d8752-31bf-45a5-b85c-d140aa28c98e', 'version': 4, 'outline': [[-111.3851284, 33.0308382], [-111.3849662, 33.0308361], [-111.3849621, 33.0310654], [-111.3850694, 33.0310668], [-111.3850708, 33.0309859], [-111.3851257, 33.0309866], [-111.3851284, 33.0308382]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b1b096f1a5d85bc0d73b9281f28340402fc44549a3d85bc0a284f46ff2834040c46c1338a3d85bc0c28476f3f98340402fec1ffaa4d85bc0e5fe34fff98340404029ffffa4d85bc08d919158f7834040589643e6a5d85bc09fce705ef7834040b1b096f1a5d85bc0d73b9281f2834040",-111.3850538,33.0309632)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: red common brick (saturated) + dark glass accent so the
    # semicircular arched entry and rose window read on the front (-u).
    s.walls(-13.9,2.5,-8.4,6.8,0,EAVE)
    s.roof_gable(-13.9,2.5,-8.4,6.8,EAVE,TOTAL,axis='u',over=0.45)  # mission tile nave gable
    s.walls(2.5,11.4,-8.4,1.6,0,3.8)  # south single-story wings
    s.box(2.5,11.4,-8.4,1.6,3.8,4.15,mat='roof')
    s.roof_shed_v(2.5,11.4,-8.95,-7.85,4.15,3.8,over=0.08)  # pent tile over parapet
    s.roof_shed_v(2.5,11.4,0.55,1.7,3.8,4.15,over=0.08)
    s.walls(-11.2,-7.6,3.2,6.8,0,9.4)  # bell tower, west/front side
    s.pyramid(-9.4,5.0,2.2,2.2,9.4,10.9)  # tile belfry cap
    # front: large semicircular arch entry, rose window, white tile cross
    s.win(((-13.9,6.8),(-13.9,-8.4)),0.5,2.5,0.15,4.1,'arch')
    s.win(((-13.9,6.8),(-13.9,-8.4)),0.5,1.9,5.0,6.9,'disc')  # rose window
    s.box(-14.12,-13.82,-1.0,-0.62,4.25,5.35,mat='trim')
    s.box(-14.12,-13.82,-1.35,-0.27,4.68,5.02,mat='trim')  # tile cross in tympanum
    for t in (0.16,0.86): s.win(((-13.9,6.8),(-13.9,-8.4)),t,1.1,1.5,4.4,'arch')
    # dense arched sanctuary windows in 8-ft bays, buttresses both sides
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((-13.9,-8.4),(2.5,-8.4)),t,1.15,1.5,4.9,'arch')
        s.win(((-13.9,6.8),(2.5,6.8)),t,1.15,1.5,4.9,'arch')
    for u in (-12.2,-8.9,-5.6,-2.3,1.0):
        s.box(u-0.3,u+0.3,-8.98,-8.35,0,5.7,mat='wall')
        s.box(u-0.3,u+0.3,6.75,7.38,0,5.7,mat='wall')  # buttresses
    for t in (0.16,0.38,0.62,0.86): s.win(((2.5,-8.4),(11.4,-8.4)),t,1.05,1.1,3.0,'arch')
    for t in (0.25,0.55,0.85):
        s.win(((11.4,1.6),(11.4,-8.4)),t,1.05,1.1,3.0,'arch')
        s.win(((2.5,1.6),(11.4,1.6)),t,1.05,1.1,3.0,'arch')
    # open belfry: arched openings + baluster rails on all tower faces
    for seg in (((-11.2,6.8),(-7.6,6.8)),((-7.6,6.8),(-7.6,3.2)),
                ((-11.2,3.2),(-11.2,6.8)),((-7.6,3.2),(-11.2,3.2))):
        s.win(seg,0.5,1.6,7.55,9.25,'arch')
    s.rail(((-11.2,6.9),(-7.6,6.9)),7.45,8.3,n=8)
    s.rail(((-11.3,3.2),(-11.3,6.8)),7.45,8.3,n=8)
    s.chimney(9.5,-2.0,4.0,5.7,0.65); s.chimney(4.0,0.6,4.0,5.7,0.65)
    s.steps(((-13.9,6.8),(-13.9,-8.4)),0.5,w=3.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.0m from nomination form, photo proportion and Overture height 6.492897033691406.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
