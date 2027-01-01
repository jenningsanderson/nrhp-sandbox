#!/usr/bin/env python3
"""Alapaha Colored School (02000758), Henry St., S of jct. with George St., Alapaha.
Evidence read/viewed: NPS nomination Section 7 + Photos 1, 2, 4. 1924 two-story
frame school, low-pitched hipped metal roof, interior chimney, exposed rafter
tails, novelty-board siding, front shed porch with pressed-metal roof, single and
paired double-hung windows, central double-door entrance, brick piers; 1945
one-story rear ell (metal gable roof, triple windows) off the south classroom.
MATCH: score 38.7, dist 1.3m, area 160.6m2, margin 13.7. The exact-name OSM
candidate 57.9m south was explicitly rejected: nomination UTM/NRHP point converge
on this footprint, whose rotated main block + south rear ell matches the plan.
Frame: u south-southwest at -106.2deg along front, v east-southeast into depth;
front (west, Henry St) at -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000758"; NAME="Alapaha Colored School"; GERS="381a9422-8cb7-4712-ac33-9e2a4e5d5245"
ANG=-106.2; EAVE=6.8; TOTAL=7.9; W=11.46; D=17.14
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.22, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-83.22381742,31.37849012)
FOOTPRINTS=[
 {'gersId': '381a9422-8cb7-4712-ac33-9e2a4e5d5245', 'version': 4, 'outline': [[-83.2238919, 31.3785592], [-83.2239255, 31.3784599], [-83.2237523, 31.3784171], [-83.2237325, 31.3784754], [-83.2238081, 31.378494], [-83.2237942, 31.3785351], [-83.2238919, 31.3785592]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b715b13e54ce54c095997741e9603f4064cf9ecb54ce54c0f1587dbfe2603f40e8b92af551ce54c046bf6cf1df603f4059a31ea251ce54c02c5789c3e3603f401d8535df52ce54c073bb97fbe4603f403582e8a452ce54c05ae322ade7603f40b715b13e54ce54c095997741e9603f40",-83.22381742,31.37849012)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.39,6.07,-8.93,0.73,0,6.8)  # 1924 two-story main block
    s.roof_hip(-5.39,6.07,-8.93,0.73,6.8,7.9,2.6,over=0.45)  # low-pitched metal hip (stage-5 fix)
    s.walls(-0.69,6.02,0.73,8.2,0,3.4)  # 1945 one-story rear ell (south side)
    s.roof_gable(-0.69,6.02,0.73,8.2,3.4,5.3,axis='v',over=0.35)
    # Stage 2: openings/features
    F=((6.07,-8.93),(-5.39,-8.93))
    s.win(F,0.5,1.6,0.25,2.75,'door')  # central double doors
    for t in (0.16,0.42,0.58,0.84): s.win(F,t,0.9,4.1,6.1)  # paired centre + singles, upper
    for t in (0.16,0.84): s.win(F,t,0.9,1.1,3.1)
    N=((-5.39,-8.93),(-5.39,0.73)); S=((6.07,0.73),(6.07,-8.93))
    for seg in (N,S):
        for t in (0.3,0.68):
            s.win(seg,t,0.9,4.1,6.1); s.win(seg,t,0.9,1.1,3.1)
    ES=((6.02,8.2),(6.02,0.73))
    for t in (0.25,0.5,0.75): s.win(ES,t,0.85,1.1,2.9)  # ell triple windows
    s.win(((6.02,8.2),(-0.69,8.2)),0.4,0.9,1.1,2.9)
    s.win(((-0.69,8.2),(-0.69,0.73)),0.5,0.9,1.1,2.9)
    # Stage 3: materials/refinement
    s.box(-3.2,3.4,-10.75,-8.93,0,0.45,mat='trim')  # front porch deck
    for u in (-3.0,-1.0,1.2,3.2): s.column(u,-10.55,0.45,3.05,0.09,mat='trim')
    s.roof_shed_v(-3.4,3.6,-10.85,-8.85,3.05,3.75,over=0.15)  # pressed-metal shed porch roof
    s.steps(F,0.5,w=2.0,top=0.45,n=3)
    s.chimney(0.5,-1.0,7.0,8.6,0.7,mat='accent')  # interior BRICK chimney
    s.band(-5.39,6.07,-8.93,0.73,6.55,6.82,mat='trim',off=0.07)
    s.brackets(F,6.55,n=9)  # exposed rafter tails, front
    for u,v in ((-5.1,-8.6),(5.8,-8.6),(-5.1,0.45),(5.8,0.45),(5.75,7.9),(-0.4,7.9)):
        s.box(u-0.3,u+0.3,v-0.3,v+0.3,0,0.5,mat='accent')  # brick piers
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
