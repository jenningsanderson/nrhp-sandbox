#!/usr/bin/env python3
"""American Legion Post No. 127 Building (92001350), Jct. of Cherry and Armstrong Sts., NE corner, Eudora.
Evidence: 1934 WPA Rustic single-story vertical wood-log institutional building, T-plan with principal gable section running north-south and T extending east near center, asphalt shingle roof, cast-concrete foundation, three chimneys (exterior stone on east and west elevations, brick on north slope of east projecting gable), south front gable end with central double-leaf entrance under gable porch on two log posts, stuccoed pediment with three louvered vents, paired 3/1 sash flanking, east gable end three pair of near-square 3/1 windows around sloping stone chimney, exposed rafters at cornice.
MATCH: Chosen score 90.0 point-in-footprint, area 375.1m2 (16.4x27.2m T outline), margin 90; modelled 9m-wide main N-S section + east cross wing within outline.
Frame: u along front facade at 180deg, front at +v, W=9m D=26.6m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001350"; NAME="American Legion Post No. 127 Building"; GERS="e0b7df0b-012a-40e1-b369-4eb16636eb5c"
ANG=180; EAVE=3.9; TOTAL=6.5; W=9; D=26.6
U0=-1; U1=8; V0=-15; V1=11.6
WALL=[0.45, 0.34, 0.24, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="board"
ANCHOR=(-91.26386502,33.11039978)
FOOTPRINTS=[
 {'gersId': 'e0b7df0b-012a-40e1-b369-4eb16636eb5c', 'version': 2, 'outline': [[-91.2638555, 33.1103635], [-91.2637831, 33.1103651], [-91.2637886, 33.110541], [-91.2639585, 33.1105373], [-91.2639509, 33.1102948], [-91.2638535, 33.110297], [-91.2638555, 33.1103635]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000aad72d02e3d056c007962364208e404033ef82d2e1d056c0558f8f71208e4040b08394e9e1d056c0feee1d35268e4040144031b2e4d056c07b3e1416268e4040fccf5092e4d056c09d75d7231e8e4040d95bcaf9e2d056c068ec4b361e8e4040aad72d02e3d056c007962364208e4040",-91.26386502,33.11039978)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)  # main N-S gable section (front south at +v)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(U0-7.5,U0,-2,7,0,3.7)  # east T wing (u- side in this frame)
    s.roof_gable(U0-7.5,U0,-2,7,3.7,6.0,axis='u',over=0.4)
    # Openings/features

    s.win(F,0.5,1.9,0.2,2.7,'door')
    for t in (0.14,0.28,0.72,0.86): s.win(F,t,0.95,1.0,2.8)
    for t in (0.18,0.42,0.66,0.88):
        s.win(Rt,t,0.95,1.0,2.8)
    for t in (0.15,0.85): s.win(Lf,t,0.95,1.0,2.8)
    s.win(Bk,0.5,1.0,1.2,3.2); s.win(Bk,0.2,0.95,1.0,2.8)
    for t in (0.2,0.5,0.8): s.win(((U0-7.5,-2),(U0-7.5,7)),t,0.95,1.0,2.7)
    # Materials/refinement

    s.box(1.8,5.2,V1,V1+1.9,0,0.3,mat='trim')
    for u in (2.0,5.0): s.column(u,V1+1.7,0.3,2.9,0.16,mat='wall')  # log porch posts
    s.roof_gable(1.8,5.2,V1,V1+1.9,2.9,4.1,axis='v',over=0.25)
    for u in (2.7,3.5,4.3): s.win(F,(u-U0)/(U1-U0),0.45,4.55,5.35)  # three louvered pediment vents
    s.chimney(U1+0.35,2.5,0,6.2,1.1,mat='accent')  # west exterior stone chimney
    s.chimney(U0-7.85,2.5,0,5.9,1.1,mat='accent')  # east exterior stone chimney
    s.chimney(U0-3.5,5.5,5.0,6.8,0.75)  # brick chimney on east gable slope
    s.brackets(F,3.85,n=7); s.brackets(Bk,3.85,n=7)  # exposed rafter rhythm, simplified
    s.steps(F,0.5,w=2.6,top=0.3,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.5m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
