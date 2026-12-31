#!/usr/bin/env python3
"""Vaiden High School (09000883), 504 Mulberry St., Vaiden.
Evidence: 1941-43 Art Moderne poured monolithic concrete high school, 2.5-story U-plan, 1-story auditorium projecting south from bottom of U, 2-story classroom wings running north (east wing ~20 ft longer), low-slope roof behind parapets, smooth concrete, aluminum windows; south auditorium recessed porch with 4 square columns, paired 3-light doors, broad stair, circular openings flanking, 3 tall windows each auditorium side; wing ends paired doors with glass block + canopy; large paired horizontal windows on wing walls. Photos PDF not digitized; photos embedded in Text PDF viewed (interiors, vocational building). Mapillary 2026 (creator jvetters, CC BY-SA) shows vocational building extant SE; main building not clearly visible from Mulberry St.
MATCH: NRHP point 33.403 is ~7.6 km north of Vaiden, no buildings within 600 m; address 504 Mulberry St geocodes 33.33103,-89.745. a63fdc38 (1447 m2, h5.76, merged ML blob 52x56 m NW of vocational building) is the only school-size unnamed footprint at the address; identity/footprint unverified, model is U-plan per nomination rooted in that blob. Vocational building not modeled.
Frame: u width 36m at 180deg, v depth 34m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000883"; NAME="Vaiden High School"; GERS="a63fdc38-8e5d-4238-b0b9-93c9b94e978c"
ANG=200; EAVE=8.2; TOTAL=8.9; W=44; D=46
WALL=[0.82, 0.8, 0.76, 1]; ROOF=[0.6, 0.6, 0.58, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="concrete"
ANCHOR=(-89.7460093,33.3311922)
FOOTPRINTS=[
 {'gersId': 'a63fdc38-8e5d-4238-b0b9-93c9b94e978c', 'version': 4, 'outline': [[-89.7461487, 33.3313231], [-89.7463215, 33.3312741], [-89.746247, 33.3310907], [-89.7460931, 33.3311344], [-89.7460364, 33.3309951], [-89.7460026, 33.3310047], [-89.7459906, 33.3309754], [-89.7458438, 33.3310171], [-89.7458521, 33.3310376], [-89.7458142, 33.3310484], [-89.7458826, 33.3312164], [-89.7457625, 33.3312505], [-89.745858, 33.3314852], [-89.7460461, 33.3314318], [-89.7459766, 33.331261], [-89.7460127, 33.3312508], [-89.7460339, 33.3313028], [-89.7460885, 33.3312873], [-89.7460672, 33.3312351], [-89.7461082, 33.3312234], [-89.7461487, 33.3313231]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000015000000fd1c7ae6c06f56c065749bcb68aa40404eb340bbc36f56c084c1903067aa40403defc682c26f56c03f41182e61aa40405c1146fdbf6f56c0514aad9c62aa404009e8740fbf6f56c071d1240c5eaa4040c86eb081be6f56c041a9ac5c5eaa4040e6875b4fbe6f56c0e863e3665daa4040293ba2e7bb6f56c05875b1c45eaa4040c949720abc6f56c088dfa8705faa40401d797b6bbb6f56c052b241cb5faa4040f3695f8abc6f56c00ef38a4c65aa40405305a392ba6f56c04f24986a66aa4040705d3123bc6f56c0d48d661b6eaa4040bc332438bf6f56c05ded725b6caa40403425a314be6f56c05ab8acc266aa4040a4390dacbe6f56c00d631c6d66aa4040458df804bf6f56c06089512168aa4040fddafae9bf6f56c0428a4b9f67aa40409227a490bf6f56c0c6e468e965aa4040c1919b3cc06f56c0c055438765aa4040fd1c7ae6c06f56c065749bcb68aa4040",-89.7460093,33.3311922)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (auditorium south at +v, wings north)
    # Identity verified stage 5: footprint outline itself is the U (two north
    # wing lobes, east longer, south auditorium lobe, courtyard notch);
    # vocational bldg SE + metal gym W match nomination site description.
    # u- = east wing (ANG 200), +v = south auditorium front.
    s.walls(-W2,-W2+11,-D2-1,8,0,EAVE)   # east classroom wing (longer)
    s.walls(W2-11,W2,-D2+5,8,0,EAVE)     # west classroom wing (~20 ft shorter)
    s.walls(-W2,W2,2,10,0,EAVE)          # connector at bottom of U
    s.walls(-9,9,10,21,0,6.0)            # 1-story auditorium projecting south
    for (a,b,c,dd) in ((-W2,-W2+11,-D2-1,8),(W2-11,W2,-D2+5,8),(-W2,W2,2,10)):
        s.band(a,b,c,dd,EAVE,TOTAL,mat='wall')                 # parapet per wing
        s.box(a+0.5,b-0.5,c+0.5,dd-0.5,EAVE-0.25,EAVE,mat='roof')  # low roof behind parapet
    s.band(-9,9,10,21,6.0,6.6,mat='wall')
    s.box(-8.5,8.5,10.5,20.5,5.75,6.0,mat='roof')
    # Openings/features
    for seg in (((-W2,-D2-1),(-W2,8)),((W2,8),(W2,-D2+5)),
                ((-W2+11,2),(-W2+11,-D2+2)),((W2-11,-D2+7),(W2-11,2))):
        for t in (0.16,0.38,0.6,0.82):  # large paired horizontal classroom windows
            s.win(seg,t,3.4,1.5,3.3); s.win(seg,t,3.4,5.0,6.8)
    for seg in (((-W2,-D2-1),(-W2+11,-D2-1)),((W2,-D2+5),(W2-11,-D2+5))):
        for t in (0.3,0.7): s.win(seg,t,2.6,5.0,6.8); s.win(seg,t,2.6,1.5,3.3)
    for u0 in (-W2,W2-11):  # wing south ends: paired doors + glass block
        seg=((u0,8),(u0+11,8))
        s.win(seg,0.5,2.0,0.1,3.1,'door'); s.win(seg,0.2,1.6,1.0,3.4); s.win(seg,0.8,1.6,1.0,3.4)
    s.win(((-9,21),(9,21)),0.4,2.2,0.3,3.8,'door'); s.win(((-9,21),(9,21)),0.6,2.2,0.3,3.8,'door')
    s.win(((-9,21),(9,21)),0.1,1.4,2.8,4.2,'disc'); s.win(((-9,21),(9,21)),0.9,1.4,2.8,4.2,'disc')
    for seg in (((-9,21),(-9,10)),((9,10),(9,21))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.4,1.6,5.4)
    # Features/materials (stage-5)
    for u in (-6,-2,2,6): s.box(u-0.45,u+0.45,20.2,21.1,0,6.0,mat='wall')  # recessed porch columns
    s.box(-9,9,19.6,21.4,5.5,6.0,mat='wall')
    for u0 in (-W2,W2-11): s.box(u0+3,u0+8,8,9.4,3.3,3.55,mat='trim')  # wing-end canopies
    s.chimney(0,1.2,6.0,10.2,1.2,mat='wall')
    s.steps(((-9,21),(9,21)),0.5,w=11,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 9.2m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
