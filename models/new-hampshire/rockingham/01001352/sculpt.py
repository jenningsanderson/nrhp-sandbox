#!/usr/bin/env python3
"""St. Andrew's By-The-Sea (01001352), Church Rd., 0.2 mi. SE of jct. with South Rd. and Rte. 1A, Rye.
Evidence: NPS nomination Section 7 + photos as noted. 1876 St Andrew's By-The-Sea: random-rubble stone walls, brick quoining/surrounds, slate roof projecting eaves exposed rafter tails, sanctuary west larger + chancel east slightly shorter/narrower, west gable to Church Rd with large round Tiffany window, open belfry pyramidal slate roof on west ridge with weathervane, Celtic cross east ridge, main entrance SW south elevation paired doors in quoined brick arch under gable porch on chamfered posts with king-post truss/cross, south sanctuary 3 arched stained windows, chancel south rear door, east 3 narrow round-arch windows center taller, north 5 arched bays, exterior stone chimney near rear north. Photos viewed.
MATCH: Top d36e17bf score55.2 dist9.2m area256.5 name 'St Andrews by the Sea' class chapel - confident. Rejected 163603e8 small ML block north (parish/auxiliary).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -15deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01001352"; NAME="St. Andrew's By-The-Sea"; GERS="d36e17bf-aac1-4784-af43-5cf0c87994d8"
ANG=-15; EAVE=5.4; TOTAL=9.6
WALL=[0.42, 0.38, 0.33, 1]; ROOF=[0.10, 0.11, 0.13, 1]; ACCENT=[0.16, 0.06, 0.045, 1]; TEXTURE="stone"  # dark random-rubble, brick accent (stage-5)
ANCHOR=(-70.76638545, 42.974090225)
FOOTPRINTS=[
 {'gersId': 'd36e17bf-aac1-4784-af43-5cf0c87994d8', 'version': 2, 'outline': [[-70.7662359, 42.9741123], [-70.7664961, 42.9741692], [-70.766539, 42.9740662], [-70.7662708, 42.9740132], [-70.7662359, 42.9741123]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005ae14c020ab151c0d0903bb6af7c4540bd80a8450eb151c09f628b93b17c4540f20698f90eb151c0cb918433ae7c45404e78ae940ab151c0a8efeb76ac7c45405ae14c020ab151c0d0903bb6af7c4540",-70.76638545,42.974090225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.4,4.0,-5.9,6.0,0,5.4); s.roof_gable(-11.4,4.0,-5.9,6.0,5.4,9.6,axis='u',over=0.45)
    s.walls(4.0,11.2,-5.0,5.1,0,4.7); s.roof_gable(4.0,11.2,-5.0,5.1,4.7,8.3,axis='u',over=0.4)
    s.win(((-11.4,-5.9),(-11.4,6.0)),0.5,2.6,3.6,6.2,'disc')  # round west window
    for u in (-8.0,-4.5,-1.0):  # stage-5: 3 north sanctuary bays on sanctuary wall v=6.0
        s.win(((-11.4,6.0),(4.0,6.0)),(u+11.4)/15.4,1.05,1.7,4.3,'arch')
    for u in (5.9,8.9):  # stage-5: 2 north chancel bays on narrower chancel wall v=5.1, lower eave
        s.win(((4.0,5.1),(11.2,5.1)),(u-4.0)/7.2,1.0,1.7,3.95,'arch')
    for u in (-4.5,-1.0,2.5):
        s.win(((-11.4,-5.9),(4.0,-5.9)),(u+11.4)/15.4,1.05,1.7,4.3,'arch')
    for u in (-9.72,-8.78):  # stage-5: paired doors read as two leaves in quoined arch
        s.win(((-11.4,-5.9),(4.0,-5.9)),(u+11.4)/15.4,0.88,0.15,2.9,'arch')
    s.win(((4.0,-5.0),(11.2,-5.0)),0.55,1.0,0.15,2.5,'door')
    for t,h in ((0.32,3.6),(0.5,4.3),(0.68,3.6)):
        s.win(((11.2,-5.0),(11.2,5.1)),t,0.8,1.9,h,'arch')
    for du in (-0.95,0.95):
        for dv in (-0.95,0.95): s.column(-9.3+du,dv,8.9,11.3,0.13)
    s.pyramid(-9.3,0,1.45,1.45,11.3,13.1)
    s.column(-9.3,0,13.1,13.9,0.05)
    s.roof_gable(-10.7,-7.8,-7.8,-5.75,3.15,4.2,axis='v',over=0.15,gable='trim')  # stage-5 gabled porch
    s.column(-10.35,-7.45,0,3.15,0.12); s.column(-8.15,-7.45,0,3.15,0.12)
    s.column(-9.25,-7.55,3.15,4.05,0.09)  # king post
    s.box(-10.45,-8.05,-7.68,-7.52,3.12,3.30,mat='trim')  # tie beam
    s.box(-9.34,-9.16,-7.68,-7.52,3.30,3.85,mat='trim')
    for cu,cv in ((-11.4,-5.9),(-11.4,6.0),(11.2,-5.0),(11.2,5.1)):  # brick quoining strips
        s.box(cu-0.18,cu+0.18,cv-0.18,cv+0.18,0,4.6,mat='accent')
    s.chimney(8.6,5.35,0,7.6,1.0,mat='wall')
    s.column(10.9,0,8.3,9.3,0.06)  # east Celtic cross post
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4/ridge 9.6m sanctuary from photo proportion (steep slate); belfry to 13.1 not in total_height (ridge).',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
