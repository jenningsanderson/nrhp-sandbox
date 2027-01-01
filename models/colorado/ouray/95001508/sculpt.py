#!/usr/bin/env python3
"""Jackson, George, House (95001508), 129 Citadel Dr., Ridgway.
Evidence: 2.5-story Queen Anne cross-gabled, sandstone foundation, solid masonry red brick, steeply pitched dark-brown metal roof; 2.5-story rectangular tower at junction west/south gables terminating enclosed porch; large patterned brick chimney west gable ridge, smaller east; tan sandstone watertable/lintels/sills/quoins; porches fill gable intersections except NE, wood decks squared columns brackets frieze shed metal roofs; first-story bay windows south/west gable ends; 1/1 double-hung, round-arched gable windows sandstone hoods; symmetrical pairs north/east gables.
MATCH: point-in-footprint score90 area152m2 14.8x11.1m margin67. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.5m at 0deg, v depth 10.5m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="95001508"; NAME="Jackson, George, House"; GERS="f70ffa5e-1aad-4f3c-8a29-de2d31b752e8"
ANG=0; EAVE=7.6; TOTAL=11.0; W=13.5; D=10.5; CX=0; CY=0
WALL=[0.6, 0.3, 0.22, 1]; ROOF=[0.32, 0.24, 0.2, 1]; ACCENT=[0.82, 0.74, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-107.70385966666667,38.08688733333333)
FOOTPRINTS=[
 {'gersId': 'f70ffa5e-1aad-4f3c-8a29-de2d31b752e8', 'version': 2, 'outline': [[-107.703781, 38.086825], [-107.703781, 38.086925], [-107.703848, 38.086925], [-107.703848, 38.086912], [-107.70395, 38.086912], [-107.70395, 38.086825], [-107.703781, 38.086825]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f5a276bf0aed5ac0d3bce3141d0b4340f5a276bf0aed5ac0371ac05b200b4340b8567bd80bed5ac0371ac05b200b4340b8567bd80bed5ac0a2d0b2ee1f0b43403b014d840ded5ac0a2d0b2ee1f0b43403b014d840ded5ac0d3bce3141d0b4340f5a276bf0aed5ac0d3bce3141d0b4340",-107.70385966666667,38.08688733333333)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,7.6)
    s.roof_gable(X0,X1,Y0,Y1,7.6,11.0,axis='u',over=0.35)
    # Stage 2: openings/features
    for seg in (F,Bk):
        for t in (0.25,0.75): s.win(seg,t,1.05,1.0,3.2); s.win(seg,t,1.05,4.2,6.6)
        s.win(seg,0.5,0.95,7.9,9.6,'arch')
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.05,1.0,3.2); s.win(seg,t,1.05,4.2,6.6)
        s.win(seg,0.5,0.95,7.9,9.6,'arch')
    s.win(F,0.5,1.4,0.2,3.0,'door')
    # Stage 3: materials/refinement
    # cross wing + entry tower SW + porches + chimneys
    s.walls(CX-2.6,CX+2.6,Y0-0.6,Y1+0.6,0,7.6); s.roof_gable(CX-2.6,CX+2.6,Y0-0.6,Y1+0.6,7.6,11.0,axis='v',over=0.35)
    s.walls(X0+0.2,X0+3.4,Y0+0.2,Y0+3.4,0,9.2); s.roof_hip(X0+0.2,X0+3.4,Y0+0.2,Y0+3.4,9.2,10.6,1.2,over=0.3)
    s.win(((X0+0.2,Y0+0.2),(X0+3.4,Y0+0.2)),0.5,1.3,0.2,3.0,'door')
    s.chimney(CX-3.5,CY,9.5,12.0,0.95); s.chimney(X1-0.8,CY,9.0,11.4,0.7)
    s.box(X0,X0+5.5,Y1,Y1+1.9,0.35,0.55,mat='trim'); s.roof_shed_v(X0,X0+5.5,Y1,Y1+1.9,3.6,3.2,over=0.2)
    for u in (X0+0.4,X0+2.8,X0+5.1): s.column(u,Y1+1.7,0.55,3.3,0.13)
    s.band(X0,X1,Y0,Y1,0.55,0.95,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.0m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
