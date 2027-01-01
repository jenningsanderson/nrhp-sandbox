#!/usr/bin/env python3
"""Lundring Service Station (86001356), 201 First St. E, Canby.
Evidence: 1926 Sinclair English Cottage station, NE corner 1st St/Oscar Ave, angled main facade SW; one-story woodframe, stucco walls, brick base; low-pitched jerkinhead gable roof, irregular wood shingles curving at eaves simulating thatch; gabled canopy on two square piers extending SW over pumps, eyebrow dormer with fanlight atop canopy; SW+SE facades each round-arched door with hanging lamp + round-arched 6/6 sash; main facade three round-arched windows; SE small arched attic window with shutters + window box; concrete chimney brick top at south corner rear; 1960 two-bay flat-roof concrete-block stucco addition north. NPS Section 7 read, Photos viewed.
MATCH: Assumptive nearest: score 25.5, dist 14.5m, 79.6m2 angled rectangle 12.2x6.5m matching angled SW-facing cottage station; larger 610m2 neighbour rejected (oversize commercial block). Identity held flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 46.8deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001356"; NAME="Lundring Service Station"; GERS="0981af2d-3209-4928-a4da-5a2592b9afcb"
ANG=46.8; EAVE=3.4; TOTAL=5.4
WALL=[0.94, 0.9, 0.82, 1]; ROOF=[0.32, 0.26, 0.2, 1]; ACCENT=[0.2, 0.32, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-96.27542707,44.70763375)
FOOTPRINTS=[
 {'gersId': '0981af2d-3209-4928-a4da-5a2592b9afcb', 'version': 4, 'outline': [[-96.2753444, 44.7076538], [-96.2754046, 44.7076938], [-96.2755098, 44.7076137], [-96.2754495, 44.7075737], [-96.2753444, 44.7076538]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c0481e3e9f1158c0f0f15366945a4640c08a9d3aa01158c07e4adfb5955a46408f2edbf3a11158c0cdd9f115935a4640c58cf0f6a01158c03e8166c6915a4640c0481e3e9f1158c0f0f15366945a4640",-96.27542707,44.70763375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-3.2,6.1,-3.25,3.25,0,EAVE)
    s.roof_hip(-3.2,6.1,-3.25,3.25,EAVE,TOTAL,2.4)  # low jerkinhead approx
    s.roof_gable(-6.1,-3.2,-2.6,2.6,3.1,4.3,axis='u')  # SW pump canopy
    for v in (-2.2,2.2): s.box(-6.0,-5.5,v-0.28,v+0.28,0,3.1,mat='wall')  # square piers
    # Stage 2: openings/features
    F=((-3.2,3.25),(-3.2,-3.25)); SE=((-3.2,-3.25),(6.1,-3.25)); NW=((6.1,3.25),(-3.2,3.25)); Bk=((6.1,-3.25),(6.1,3.25))
    for t in (0.28,0.5,0.72): s.win(F,t,0.95,1.0,2.7,'arch')  # three arched main windows
    s.win(SE,0.16,0.95,0.1,2.55,'arch'); s.win(SE,0.42,0.95,1.0,2.6,'arch')
    s.win(SE,0.42,0.6,3.7,4.4,'arch')  # attic window SE gable
    s.win(F,0.08,0.9,0.1,2.55,'door')
    for t in (0.3,0.65): s.win(NW,t,0.9,1.1,2.5,'arch'); s.win(Bk,t,0.9,1.1,2.5,'arch')
    # Stage 3: materials/refinement
    s.band(-3.2,6.1,-3.25,3.25,0.0,0.75,mat='accent',off=0.05)  # brick base (green-brown accent)
    s.dormer(-4.6,0,'W',3.9,w=1.3,h=0.75,depth=1.1)  # eyebrow dormer approx on canopy
    s.chimney(5.4,-2.6,4.4,6.1,0.65)  # concrete/brick chimney, south rear corner
    s.box(-1.2,0.6,-3.55,-3.3,0.75,0.95,mat='accent')  # window box SE
    for u in (-5.75,): s.column(u,0,2.55,3.05,0.05,mat='accent')  # hanging lamp stem
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF / MN SHPO nomination")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
