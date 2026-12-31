#!/usr/bin/env python3
"""Henry, C. D., House (86002628), 1520 Willow St., Florence.
Evidence read/viewed: 1889 Queen Anne fired-brick house, inventory form in Photos PDF (Text not digitized): 1 story, 40x30 ft main block, gable roof sheet-metal sheathing, box cornice, 2/2 wood double-hung windows in segmental-arched openings, corner entry, corner porch with wood columns, stone foundation. Photo: cross-gable massing, light brick walls, pale metal roof, small ridge chimney.
MATCH: chosen GERS score 36.2 dist 3.8m area 324m2 margin 17.4 over next candidate; awaiting judge; footprint 324m2 far exceeds 40x30ft (111m2) inventory block - ML footprint appears merged with additions/outbuildings, modelled as cross-gable wings on the footprint outline, footprintProblem likely merged/too-big.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.4deg, modelled extent 18.1x21.3m, front +v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): shrank merged 324 m2 outline to documented 40x30 ft block centred on anchor, denser regular arched windows all walls, corner porch/entry legible, light fired-brick palette. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002628"; NAME="Henry, C. D., House"; GERS="15410c2d-55c8-46aa-a690-2c21e4eaf5fb"
ANG=-89.41; EAVE=3.6; TOTAL=6.2; W=12.2; D=9.1
WALL=[0.72, 0.42, 0.32, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.16, 0.20, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-111.3896507,33.0304044)
FOOTPRINTS=[
 {'gersId': '15410c2d-55c8-46aa-a690-2c21e4eaf5fb', 'version': 4, 'outline': [[-111.3896166, 33.0303269], [-111.3896168, 33.0303426], [-111.3895325, 33.0303434], [-111.389534, 33.030467], [-111.3896184, 33.0304663], [-111.3896187, 33.030491], [-111.3897623, 33.0304898], [-111.3897611, 33.0303953], [-111.3897236, 33.0303957], [-111.3897227, 33.030326], [-111.3896166, 33.0303269]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000a3be767aefd85bc033d879c0e1834040387e4d7befd85bc07a562d44e2834040aa0eb919eed85bc02153e34ae283404086ab0320eed85bc0ba4db857e6834040df7a0382efd85bc0a810d951e68340403e9a4583efd85bc042e90b21e7834040aeed92ddf1d85bc048eefa16e783404031708ad8f1d85bc0dfb941fee3834040ae1e413bf1d85bc032b89c01e483404090c07a37f1d85bc0f81bedb8e1834040a3be767aefd85bc033d879c0e1834040",-111.3896507,33.0304044)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented 40x30 ft (12.2x9.1 m) block centred on anchor,
    # not the 324 m2 merged ML outline; cross-gables over the one block.
    s.box(-6.3,6.3,-4.75,4.75,0,0.45,mat='trim')  # stone foundation plinth
    s.walls(-6.1,6.1,-4.55,4.55,0.3,EAVE)
    s.roof_gable(-6.1,6.1,-4.55,4.55,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(-6.1,-0.6,-4.55,4.55,EAVE,TOTAL,axis='v',over=0.35)  # cross gable
    # dense regular segmental-arched 2/2 windows on every modelled wall
    for t in (0.14,0.32,0.52): s.win(((-6.1,4.55),(6.1,4.55)),t,1.0,1.05,2.95,'arch')
    s.win(((-6.1,4.55),(6.1,4.55)),0.78,1.2,0.45,2.85,'door')  # corner entry
    for t in (0.16,0.38,0.62,0.84): s.win(((-6.1,-4.55),(6.1,-4.55)),t,1.0,1.05,2.95,'arch')
    for t in (0.2,0.5,0.8):
        s.win(((-6.1,-4.55),(-6.1,4.55)),t,1.0,1.05,2.95,'arch')
        s.win(((6.1,-4.55),(6.1,4.55)),t,1.0,1.05,2.95,'arch')
    # corner porch at the entry corner (+u/+v), wood columns, shed roof
    s.box(1.8,6.1,4.55,6.55,0,0.4,mat='trim')
    for u in (2.1,4.0,5.85): s.column(u,6.3,0.4,2.95,0.1)
    s.column(5.85,5.4,0.4,2.95,0.1)
    s.roof_shed_v(1.7,6.25,4.45,6.7,3.3,2.95,over=0.12)
    s.rail(((1.9,6.45),(6.0,6.45)),0.4,1.25,n=9)
    s.band(-6.1,6.1,-4.55,4.55,3.3,3.6,mat='trim',off=0.09)  # box cornice
    s.chimney(-3.3,0,5.4,6.9,0.65)
    s.steps(((-6.1,6.55),(6.1,6.55)),0.78,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, photo proportion and Overture height 4.425506114959717.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
