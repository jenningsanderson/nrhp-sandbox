#!/usr/bin/env python3
"""African Union Church and Cemetery of Iron Hill (1578 Whittaker Rd., Newark).
Evidence: 1852-56 vernacular frame church, 1.5 story, 3-bay, asbestos shingles
painted brick red over weatherboard, rubble fieldstone foundation, front-
gable asphalt roof. Early-20th-c. one-story vestibule spanning front (E,
shallower front gable, paired red doors, white trim/cross) and rear choir
box spanning W end under hipped roof (boarded windows, S red door). Sides:
three large 1/1 windows with fixed triangular windows above; gable 1/1
window with triangular light above. Contributing social hall + cemetery
are separate resources, NOT modelled (matched footprint is the church).
MATCH: top candidate point-in-footprint score 90, Overture name
'St. Daniels UME Church' = current name in nomination. Front = E (+u).
Frame u at 8.6 deg from east; anchor = footprint ring vertex-mean,
never the NRHP point. Bespoke, no procedural generator."""
import math, sys
from pathlib import Path
REF="100006887"; NAME="African Union Church and Cemetery of Iron Hill"; GERS="9c2e7cb6-d998-4d02-9b9a-5728c42ec480"
ANG=8.6; EAVE=3.6; TOTAL=6.4
WALL=[0.55,0.22,0.18,1]; ROOF=[0.3,0.3,0.31,1]; ACCENT=[0.68,0.14,0.11,1]; TEXTURE="clapboard"
ANCHOR=(-75.76194065, 39.633022475)
FOOTPRINTS=[
 {'gersId': '9c2e7cb6-d998-4d02-9b9a-5728c42ec480', 'version': 2, 'outline': [[-75.7618513, 39.6330676], [-75.7620434, 39.6330452], [-75.76203, 39.6329773], [-75.7618379, 39.6329998], [-75.7618513, 39.6330676]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000917af42bc2f052c01f14ef5b08d143407d48ae51c5f052c0e47107a007d1434089247a19c5f052c0214e716605d143409d56c0f3c1f052c0f1af2f2306d14340917af42bc2f052c01f14ef5b08d14340",-75.76194065,39.633022475)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.25,8.25,-3.75,3.75,0,0.5,mat="trim")           # foundation (white-covered)
    s.walls(-5.5,5.0,-3.6,3.6,0.35,3.6)                     # original main block
    s.roof_gable(-5.5,5.0,-3.6,3.6,3.6,6.4,axis="u",over=0.32)
    s.walls(5.0,8.1,-3.4,3.4,0.35,3.0)                      # front vestibule addition
    s.roof_gable(5.0,8.1,-3.4,3.4,3.0,4.65,axis="u",over=0.3)
    s.walls(-8.1,-5.5,-3.5,3.5,0.35,3.0)                    # rear choir box
    s.roof_hip(-8.1,-5.5,-3.5,3.5,3.0,4.45,1.15,over=0.3)
def openings(s):
    s.win(((8.1,-3.4),(8.1,3.4)),0.5,1.75,0.4,2.55,"door")  # paired front doors
    s.win(((5.0,-3.6),(5.0,3.6)),0.5,0.95,4.15,5.55,mat="roof")  # gable window above vestibule
    for v in (3.6,-3.6):
        for u in (-3.1,0.4,3.9):
            s.win(((u-0.55,v),(u+0.55,v)),0.5,1.05,1.25,3.25,mat="roof")
            s.win(((u-0.42,v),(u+0.42,v)),0.5,0.8,3.28,3.58,mat="trim")  # triangular light above
        s.win(((6.55-0.45,v*0.945),(6.55+0.45,v*0.945)),0.5,0.85,1.35,2.5,mat="roof")  # vestibule side
    for v in (0.0,1.9): s.win(((-8.1,v-0.5),(-8.1,v+0.5)),0.5,0.95,1.35,2.95,mat="trim")  # boarded choir windows
    s.win(((-7.3,-3.5),(-6.1,-3.5)),0.5,1.0,0.4,2.45,"door")  # S choir-box door
def refine(s):
    s.band(-5.5,5.0,-3.6,3.6,3.42,3.62,mat="trim",off=0.1)   # eave returns / white trim
    s.band(5.0,8.1,-3.4,3.4,2.85,3.02,mat="trim",off=0.09)
    s.box(5.02,5.2,-0.07,0.07,3.55,4.35,mat="trim"); s.box(5.02,5.2,-0.34,0.34,3.98,4.1,mat="trim")  # white cross
    s.box(8.1,8.55,-1.05,1.05,0,0.38,mat="trim")             # front step
    for u,v in ((-5.5,3.6),(-5.5,-3.6),(5.0,3.6),(5.0,-3.6)):
        s.box(u-0.11,u+0.11,v-0.11,v+0.11,0.35,3.6,mat="trim")  # corner boards

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One-and-a-half story frame church, eave 3.6 m, front-gable ridge 6.4 m from Sec.7 proportions; Overture height 4.93 m below ridge, not used as total.",photo_credit="NRHP nomination form (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
