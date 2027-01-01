#!/usr/bin/env python3
"""Morris Industrial School for Indians Dormitory (84001696), Off 4th St., Morris.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1899 Morris Industrial School for Indians Dormitory, 2.5-story rectangular red brick on rusticated stone foundation, hipped roof, regularly spaced single double-hung 6/6 windows with stone sills and segmental-arched lintels first and second stories, two projecting wall chimneys rear removed above roofline, open portico at front central entrance not original (West Central School era), south edge of central mall, now Multiethnic Resource Center.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 335.0m2, margin 72.8, name Multiethnic Resource Center matches documented current use. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.9deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001696"; NAME="Morris Industrial School for Indians Dormitory"; GERS="98dbf47a-feda-410f-8d2c-38a08c524cd2"
ANG=0.9; EAVE=8.2; TOTAL=11.6
WALL=[0.54, 0.28, 0.21, 1]; ROOF=[0.36, 0.33, 0.31, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.90130303,45.58909817)
FOOTPRINTS=[
 {'gersId': '98dbf47a-feda-410f-8d2c-38a08c524cd2', 'version': 2, 'outline': [[-95.9012905, 45.5891642], [-95.9014181, 45.5891629], [-95.9014156, 45.589046], [-95.9014151, 45.5890236], [-95.901138, 45.5890265], [-95.9011409, 45.5891658], [-95.9012905, 45.5891642]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000836c59beaef957c0ac7c85bb69cb464070e18ad5b0f957c01dc29db069cb4640ac860ecbb0f957c079ebfcdb65cb4640b7a7f5c8b0f957c03d49152065cb4640b4cbb73eacf957c01afd683865cb4640a2a5e14aacf957c0fa75f1c869cb4640836c59beaef957c0ac7c85bb69cb4640",-95.90130303,45.58909817)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8.9,12.7,-8.1,7.3,0.8,EAVE)
    s.walls(-9.1,12.9,-8.3,7.5,0,0.8,mat='trim')  # rusticated stone foundation
    s.roof_hip(-8.9,12.7,-8.1,7.3,EAVE,TOTAL,4.2,over=0.5)
    # Stage 2: openings/features
    for t in (0.10,0.24,0.38,0.62,0.76,0.90):
        s.win(((-8.9,7.3),(12.7,7.3)),t,1.0,2.0,4.1,'arch'); s.win(((-8.9,7.3),(12.7,7.3)),t,1.0,5.2,7.3,'arch')
        s.win(((-8.9,-8.1),(12.7,-8.1)),t,1.0,2.0,4.1,'arch'); s.win(((-8.9,-8.1),(12.7,-8.1)),t,1.0,5.2,7.3,'arch')
    for t in (0.25,0.55,0.85):
        s.win(((-8.9,-8.1),(-8.9,7.3)),t,1.0,2.0,4.1,'arch'); s.win(((-8.9,-8.1),(-8.9,7.3)),t,1.0,5.2,7.3,'arch')
        s.win(((12.7,7.3),(12.7,-8.1)),t,1.0,2.0,4.1,'arch'); s.win(((12.7,7.3),(12.7,-8.1)),t,1.0,5.2,7.3,'arch')
    s.win(((-8.9,7.3),(12.7,7.3)),0.5,1.7,0.8,3.9,'door')
    # Stage 3: materials/refinement
    s.box(-0.6,4.4,7.3,9.6,4.15,4.45,mat='roof')  # later open portico
    s.rail(((-0.6,9.6),(4.4,9.6)),4.45,5.35,n=9)  # flat portico balcony rail (photo)
    for u in (-0.2,4.0): s.column(u,9.3,0.8,4.15,0.16,mat='trim')
    s.band(-8.9,12.7,-8.1,7.3,7.75,8.2,mat='trim',off=0.1)
    for u in (-3.5,7.5): s.box(u-0.55,u+0.55,-8.75,-8.05,0,8.2,mat='wall')  # rear wall chimneys, removed above roof
    s.dormer(1.9,5.6,'N',9.3,w=1.4,h=1.4,depth=1.4)
    s.steps(((-8.9,7.3),(12.7,7.3)),0.5,w=2.6,top=0.85,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.6m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
