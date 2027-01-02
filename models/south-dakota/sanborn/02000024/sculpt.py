#!/usr/bin/env python3
"""Woonsocket State Bank (02000024), South Dakota tranche C. Nomination Section 7 read + photos viewed where digitized (see README); held pending judge. No generic generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'bc2f9b25-cf21-4b15-a3e1-e0eeb7f3cdf4', 'version': 1, 'outline': [[-98.2759221, 44.052772], [-98.2759219, 44.0528417], [-98.2763585, 44.052842], [-98.2763586, 44.0527724], [-98.2759221, 44.052772]]},
]
import math, sys
from pathlib import Path
REF="02000024"; NAME="Woonsocket State Bank"
GERS="bc2f9b25-cf21-4b15-a3e1-e0eeb7f3cdf4"
ANG=0; EAVE=8.8; TOTAL=9.8
WALL=[0.48, 0.22, 0.17, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.18,0.2,0.24,1]; TEXTURE="brick"
ANCHOR=(-98.276140275, 44.052807025)
WKB="0103000000010000000500000098ef2ab5a89158c07f129f3bc1064640033054b4a89158c0baae4e84c30646402fde8fdbaf9158c078edd286c3064640f93dfbdbaf9158c0d310fa3ec106464098ef2ab5a89158c07f129f3bc1064640"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

# Reassigned candidate: 34.9 x 7.7 m = ~115 x 25 ft (nomination 25x125 ft),
# east facade x=17.47, exposed north elevation y=3.87, south common wall.
def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    s.walls(-17.47,17.47,-3.87,3.87,0,EAVE,mat="wall")  # two-story red brick, flat roof
    s.walls(-17.47,17.47,-3.87,3.87,EAVE,TOTAL-0.25,mat="wall")  # parapet
    s.box(-17.47,17.47,-3.87,3.87,TOTAL-0.3,TOTAL-0.18,"roof")
    if stage<2: return s
    E=((17.47,-3.87),(17.47,3.87))  # east facade
    s.win(E,0.24,1.35,0.5,3.3,"door")  # corner entrance, SE
    for v in (-3.15,-0.55): s.column(17.75,v,0.5,3.9,r=0.3,mat="trim")  # engaged Doric columns
    s.box(17.45,17.95,-3.6,-0.1,3.9,4.45,"trim")  # entablature, BANK in limestone (abstracted)
    s.pyramid(17.7,-1.85,0.35,1.9,4.45,5.5,mat="wall")  # brick pediment over entrance
    s.win(E,0.74,2.0,1.2,3.6,"rect")  # north historic window, glass block infill
    for t in (0.3,0.72): s.win(E,t,2.3,5.3,7.9,"rect")  # paired triple-hung, 2nd floor
    N=((-17.47,3.87),(17.47,3.87))  # north elevation
    for i in range(8):  # eight Chicago windows, 2nd floor
        s.win(N,0.07+i*0.115,2.5,5.3,7.9,"rect")
    for i in range(4):  # large plate-glass openings west of vestibule, 1st floor
        s.win(N,0.1+i*0.13,2.7,1.1,4.1,"rect")
    for i in range(3):  # glass-block openings east portion, 1st floor
        s.win(N,0.68+i*0.11,2.4,1.1,4.1,"rect")
    s.box(-1.8,2.2,3.87,5.15,0,4.6,"wall")  # entrance vestibule, centre north
    s.win(((-1.8,5.15),(2.2,5.15)),0.5,2.6,1.2,3.8,"rect")
    s.win(((2.2,3.87),(2.2,5.15)),0.5,1.05,0.4,3.0,"door")
    s.pyramid(0.2,4.5,2.1,0.75,4.6,5.6,mat="wall")  # vestibule pediment
    W=((-17.47,3.87),(-17.47,-3.87))
    for t in (0.3,0.7):
        s.win(W,t,1.6,1.3,3.6,"rect"); s.win(W,t,1.9,5.3,7.9,"rect")
    if stage<3: return s
    s.band(-17.47,17.47,-3.87,3.87,0,0.85,mat="trim",off=0.07)  # limestone watertable/base veneer
    s.band(-17.47,17.47,-3.87,3.87,8.25,8.55,mat="trim",off=0.07)  # limestone band below parapet
    s.band(-17.47,17.47,-3.87,3.87,TOTAL-0.28,TOTAL-0.05,mat="trim",off=0.06)  # limestone parapet cap
    for u in (-17.47,17.47): s.box(u-0.35,u+0.35,3.55,4.05,0,TOTAL-0.2,"wall")  # corner pilasters
    s.pyramid(0.2,3.95,2.6,0.3,TOTAL-0.25,TOTAL+0.55,mat="wall")  # centre north parapet pediment
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo/nomination-estimated (see README); held pending independent judge.")
if __name__=="__main__":
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,
        extras={"held":True,"stage":3,"footprintProblem":None,
                "heldReason":'pending judge; reassigned from top candidate to 5th candidate (25x125ft dims, exposed north elevation, south common wall)'}))
