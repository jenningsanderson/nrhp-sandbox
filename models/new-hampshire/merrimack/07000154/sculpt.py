#!/usr/bin/env python3
"""Rolfe Barn (07000154), 16 Penacook St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Rolfe Barn late-18th-c double English barn seven bays, 85ft long x 33ft deep x 28ft high, long axis east-west oriented south, granite/stone foundation cellar openings east+west ends, clapboard weather walls, wide corner boards flat casings, two wagon openings in each drive bay with two-leaf doors south (hinged + exterior rolling), NW smaller two-leaf door, NE door obscured by north ell, fixed/sliding windows each elevation, north ell single-story 41x25ft clapboard asphalt roof east front three drive bays, leanto addition horizontal boarding. Photo viewed (south long side two drive doors, east gable end, north ell right).
MATCH: Confident: top 24491f92 score39.4 dist0.6m 410.1m2 merged barn+north ell+leanto; south block 26.5x10.5m matches 85x33ft barn, NE block north ell.
Anchor = footprint ring vertex-mean (-71.5892754,43.2834205), never NRHP point [-71.58921344999999, 43.283316239000044].
Frame: u at 18.0deg, dimensions explicit in build(). No procedural generator."""
import math, sys
from pathlib import Path
REF="07000154"; NAME="Rolfe Barn"; GERS="24491f92-29a8-42af-b35f-011e57ef387d"
ANG=18.0; EAVE=5.0; TOTAL=8.5
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.75, 0.72, 0.66, 1]; TEXTURE="clapboard"
ANCHOR=(-71.5892754,43.2834205)
FOOTPRINTS=[
 {'gersId': '24491f92-29a8-42af-b35f-011e57ef387d', 'version': 4, 'outline': [[-71.589432, 43.283369], [-71.589392, 43.283279], [-71.589081, 43.283353], [-71.589172, 43.283558], [-71.589272, 43.283534], [-71.589232, 43.283446], [-71.589317, 43.283426], [-71.589305, 43.283399], [-71.589432, 43.283369]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d1cdfe40b9e551c0a1d9756f45a445408a213999b8e551c061527c7c42a445407a6ccb80b3e551c09b1c3ee944a4454003ee79feb4e551c07442e8a04ba44540b41ce8a1b6e551c0eca694d74aa445406d7022fab5e551c04c1762f547a44540847ea65eb7e551c0056b9c4d47a44540a297512cb7e551c00c5c1e6b46a44540d1cdfe40b9e551c0a1d9756f45a44540",-71.5892754,43.2834205)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # u ENE long axis, v NNW; south front v=-12.0
    s.walls(-13.8,12.7,-12.0,-1.5,0,5.0)  # main barn 26.5x10.5m
    s.roof_gable(-13.8,12.7,-12.0,-1.5,5.0,8.5,axis='u',over=0.35)
    s.walls(0.2,12.7,-1.5,11.9,0,3.4)  # north ell east (41x25ft approx in merged plan)
    s.roof_shed_v(0.2,12.7,-1.5,11.9,5.2,3.4,over=0.25)
    s.walls(-3.0,0.2,-1.5,1.6,0,3.0)  # leanto west of ell
    s.roof_shed_v(-3.0,0.2,-1.5,1.6,4.2,3.0,over=0.2)

    F=((-13.8,-12.0),(12.7,-12.0))
    s.win(F,0.22,3.4,0.1,4.2,'door'); s.win(F,0.68,3.4,0.1,4.2,'door')  # two south wagon doors
    for t in (0.08,0.42,0.52,0.88): s.win(F,t,0.85,1.6,2.7)
    for seg in (((12.7,-12.0),(12.7,-1.5)),((-13.8,-1.5),(-13.8,-12.0))):
        for t in (0.3,0.7): s.win(seg,t,0.8,1.7,2.7)
        s.win(seg,0.5,0.85,5.8,7.3)
    for t in (0.25,0.55,0.85): s.win(((12.7,-1.5),(12.7,11.9)),t,2.6,0.1,3.1,'door')  # ell east drive bays
    for t in (0.3,0.7): s.win(((0.2,11.9),(12.7,11.9)),t,0.8,1.5,2.6)

    s.band(-13.8,12.7,-12.0,-1.5,0,0.7,mat='accent',off=0.05)  # granite foundation
    s.box(-9.6,-6.2,-12.18,-12.0,4.2,4.45,mat='trim')  # rolling-door track heads
    s.box(2.6,6.0,-12.18,-12.0,4.2,4.45,mat='trim')
    for u in (-13.8,12.7): s.box(u-0.16,u+0.16,-12.15,-11.85,0,5.0,mat='trim')  # corner boards
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 8.5m = nomination 28ft height; north ell lower single-story.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
