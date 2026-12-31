#!/usr/bin/env python3
"""Danville Meetinghouse (82001876), N. Main St., Danville.
Evidence: NPS nomination Section 7 read + Photos PDF viewed. 2.5-story framed meetinghouse 37x49ft, asphalt gable roof, fieldstone foundation, riven clapboards, entrances center east/south/west, south facade door with flat entablature on pilasters flanked by 2+2 windows 12/12 below 12/8 gallery, gable ends 3 gallery windows + attic window west, north 4 windows + tall central 16/16 pulpit window. Photo 1 viewed from cemetery.
MATCH: Chosen 'Ye Olde Meeting House' 8ae69028 score49.4 dist8.5m 172.3m2 (37x49ft=168m2). Confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -9.3deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="82001876"; NAME="Danville Meetinghouse"; GERS="8ae69028-bede-4aaf-9b43-879c39d46607"
ANG=-9.3; EAVE=7.0; TOTAL=10.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1185098,42.93739574)
FOOTPRINTS=[{'gersId': '8ae69028-bede-4aaf-9b43-879c39d46607', 'version': 2, 'outline': [[-71.1185771, 42.9374454], [-71.1185975, 42.9373446], [-71.1184114, 42.9373222], [-71.1183859, 42.9374211], [-71.1185771, 42.9374454]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007da367c496c751c09064fb35fe774540cbf8f71997c751c0860a69e8fa7745404f9e680d94c751c04a68812cfa774540af3374a293c751c0498a236afd7745407da367c496c751c09064fb35fe774540",-71.1185098,42.93739574)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-6.2,9.4,-6.7,4.5,0,EAVE)  # front (south) v=-6.7
    s.roof_gable(-6.2,9.4,-6.7,4.5,EAVE,TOTAL,axis='u',over=0.35)
#STAGE2
    F=((-6.2,-6.7),(9.4,-6.7)); Bk=((9.4,4.5),(-6.2,4.5))
    s.win(F,0.5,1.7,0.15,2.7,'door')
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,0.95,1.3,3.1,'rect'); s.win(F,t,0.95,4.2,6.0,'rect')
    for seg in [((-6.2,4.5),(-6.2,-6.7)),((9.4,-6.7),(9.4,4.5))]:
        s.win(seg,0.5,1.6,0.15,2.7,'door')
        for t in (0.18,0.82): s.win(seg,t,0.95,1.3,3.1,'rect')
        for t in (0.25,0.5,0.75): s.win(seg,t,0.9,4.2,6.0,'rect')
    s.win(((-6.2,4.5),(-6.2,-6.7)),0.5,0.8,7.6,9.0,'rect')  # west attic
    for t in (0.15,0.35,0.65,0.85): s.win(Bk,t,0.95,1.3,3.1,'rect')
    s.win(Bk,0.5,1.3,2.6,5.6,'rect')  # pulpit window
#STAGE3
    s.band(-6.2,9.4,-6.7,4.5,0,0.55,mat='accent',off=0.07)
    s.box(0.3,2.9,-7.0,-6.6,2.7,3.15,mat='trim')  # door entablature
    s.box(0.45,0.75,-6.95,-6.65,0,2.7,mat='trim'); s.box(2.45,2.75,-6.95,-6.65,0,2.7,mat='trim')
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
