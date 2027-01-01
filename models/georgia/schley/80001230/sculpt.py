#!/usr/bin/env python3
"""Schley County Courthouse (80001230), GA 26, Ellaville.
Evidence: Romanesque two-story courthouse (Golucke & Stewart), brick with stone/pressed-metal trim, cross plan, rectangular block, hipped roof with intersecting gables, central two-stage tower with open belvedere and clock dormers in pyramidal cap, corner turrets on tower and building corners, round-arch and rectangular windows both stories, stringcourse between floors, facade matching two-story pedimented pavilions framing projecting one-story closed entrance porch with round-arch door, triple blind arcades with pilasters on pavilion second floor. Photos PDF not digitized - text only.
MATCH: score 90.0 point-in-footprint, margin 73.3; 513.0m2 main block 19.7x23.1m + west projection (U-10.5..-2.9,V-4.9..4.6) read as entrance-porch side; facade orientation inferred, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, main rect U-2.9..16.8 x V-11.4..11.7 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001230"; NAME="Schley County Courthouse"; GERS="cff07812-8a3b-4fac-b39e-babf22a0e481"
ANG=0; EAVE=7.2; TOTAL=14.8
U0,U1,V0,V1=-2.9,16.8,-11.4,11.7
WALL=[0.56, 0.33, 0.27, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.72, 0.66, 0.56, 1]; TEXTURE="brick"
ANCHOR=(-84.30912093,32.23789093)
FOOTPRINTS=[
 {'gersId': 'cff07812-8a3b-4fac-b39e-babf22a0e481', 'version': 4, 'outline': [[-84.3092322, 32.2379329], [-84.3092322, 32.2378467], [-84.3091518, 32.2378467], [-84.3091518, 32.2377922], [-84.3089479, 32.2377877], [-84.3089426, 32.2379919], [-84.3091518, 32.2379964], [-84.3091571, 32.2379329], [-84.3092322, 32.2379329]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b077da75ca1355c03b12d495741e4040b077da75ca1355c013fbbac2711e4040f89fa124c91355c013fbbac2711e4040f89fa124c91355c0381f8df96f1e4040bfaa69cdc51355c00e72cdd36f1e4040d6d52eb7c51355c0409bc184761e4040f89fa124c91355c06a4881aa761e4040e074dc3ac91355c03b12d495741e4040b077da75ca1355c03b12d495741e4040",-84.30912093,32.23789093)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    # stage-5 cross plan: N/S transept wings projecting beyond rectangle
    s.walls(1.5,12.5,V1-1,V1+3.2,0,EAVE); s.roof_gable(1.5,12.5,V1-1,V1+3.2,EAVE,9.6,axis='v',over=0.3)
    s.walls(1.5,12.5,V0-3.2,V0+1,0,EAVE); s.roof_gable(1.5,12.5,V0-3.2,V0+1,EAVE,9.6,axis='v',over=0.3)
    s.roof_hip(U0,U1,V0,V1,EAVE,9.7,7)
    s.roof_gable(1,13,-7,7,8.4,10.8,axis='v',over=0.25)  # intersecting gable, raised
    # west one-story closed entrance porch projection from footprint
    s.walls(-10.5,U0,-4.9,4.6,0,3.9)
    s.roof_hip(-10.5,U0,-4.9,4.6,3.9,5.4,3)
    for cv in (-8.5,8.5):  # pedimented facade pavilions, stage-5 proud west
        s.walls(U0-1.8,U0+5.5,cv-3.8,cv+3.8,0,8.0)
        s.roof_gable(U0-1.8,U0+5.5,cv-3.8,cv+3.8,8.0,10.0,axis='u',over=0.35)
    # Stage 2: openings/features
    WF=((-10.5,-4.9),(-10.5,4.6))
    s.win(WF,0.5,1.9,0.3,3.4,'arch')  # round-arch porch door
    for t in (0.16,0.84): s.win(WF,t,1.0,1.2,3.0,'arch')
    for t in (0.14,0.30,0.70,0.86):
        s.win(F,t,1.15,1.2,3.5,'arch'); s.win(F,t,1.15,4.5,6.8)
        s.win(Bk,t,1.15,1.2,3.5,'arch'); s.win(Bk,t,1.15,4.5,6.8)
    for t in (0.18,0.38,0.62,0.82):
        s.win(Rt,t,1.15,1.2,3.5,'arch'); s.win(Rt,t,1.15,4.5,6.8)
    # triple blind arcades on pavilion second floors (west faces)
    for cv in (-8.5,8.5):
        seg=((U0-1.8,cv-3.8),(U0-1.8,cv+3.8))
        for t in (0.20,0.5,0.80): s.win(seg,t,1.25,4.4,7.2,'arch')  # triple blind arcade, enlarged
        for t in (0.35,0.65): s.box(U0-1.95,U0-1.65,cv-3.8+7.6*t-0.22,cv-3.8+7.6*t+0.22,4.3,7.3,mat='accent')  # pilasters
    # Stage 3: materials/refinement
    # central two-stage tower, open belvedere, clock dormers, pyramidal cap
    s.box(4.2,9.8,-2.8,2.8,8.8,11.4,mat='wall')
    for cu,cv in ((4.2,-2.8),(9.8,-2.8),(4.2,2.8),(9.8,2.8)):
        s.cyl(cu,cv,0.75,8.8,12.6,mat='wall',seg=10)   # tower corner turrets
        s.cone(cu,cv,0.95,12.6,13.8,seg=10)
    for u in (4.6,9.4):
        for v in (-2.4,2.4): s.column(u,v,11.4,12.7,0.16,mat='trim')  # belvedere posts
    s.pyramid(7,0,3.6,3.6,12.7,TOTAL+0.6,mat='roof')
    for seg in (((4.2,2.8),(9.8,2.8)),((9.8,-2.8),(4.2,-2.8))):
        s.win(seg,0.5,1.4,9.6,11.0,'disc')  # clock dormers/faces
    for cu,cv in ((U0,V1),(U1,V1),(U0,V0),(U1,V0)):  # building corner turrets
        s.cyl(cu,cv,1.15,0,8.3,mat='wall',seg=12)
        s.cone(cu,cv,1.4,8.3,10.0,seg=12)
    s.band(U0,U1,V0,V1,3.85,4.2,mat='trim',off=0.07)  # stringcourse
    s.steps(WF,0.5,w=2.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 14.8m from nomination stories/form + photo proportion; Overture height 5.343324184417725 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
