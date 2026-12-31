#!/usr/bin/env python3
"""Crossett Methodist Church (10000018), 500 Main St., Crossett, Ashley County, Arkansas.
Evidence: 1949 Tudor/Gothic Revival red-brick church (John Parks Almand) + 1959 fellowship hall/daycare: five separate masses in linear N-S layout connected by loggias/hallway - fellowship hall (N, cross-gabled), chapel wing (front-gabled, L plan), central sanctuary (1.5-story front-gabled, steep multi-color clay-tile roof, flared eaves, east parapet tapering to thin metal steeple with bell cut-out, recessed pointed-arch cast-stone entry with angel statues and stained-glass trefoil, five pointed-arch stained-glass side windows with flat buttresses), Yarborough/classroom wing (half-hipped), daycare wing (S, hipped); loggias pierced by four pointed-arch openings with cast-stone tracery; green tile/doors/muntins. Section 7 read; photo pages viewed.
MATCH: score 90.0 point-in-footprint, area 3863.9 m2, 25-point outline 94x84 m: merged/complex footprint extending far west of the five described masses (likely neighbouring/administration mass merged in OSM). Identity of church complex certain; footprint_problem merged/complex. Model builds the five documented masses + loggias in the eastern portion fronting Main St; western merged lobe not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="10000018"; NAME="Crossett Methodist Church"; GERS="bae02bc6-d7ef-45d3-88f3-f612a3e4f00e"
ANG=0; EAVE=6.2; TOTAL=13.0
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.3, 0.45, 0.38, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-91.96207129,33.13041772)
FOOTPRINTS=[
 {'gersId': 'bae02bc6-d7ef-45d3-88f3-f612a3e4f00e', 'version': 2, 'outline': [[-91.9618978, 33.1303137], [-91.9618947, 33.1302112], [-91.9617378, 33.1302145], [-91.9617422, 33.1303636], [-91.961643, 33.1303656], [-91.961646, 33.1304642], [-91.961683, 33.1304634], [-91.9616961, 33.1308988], [-91.9621691, 33.1308888], [-91.9621656, 33.130772], [-91.9619264, 33.130777], [-91.961919, 33.13053], [-91.9622616, 33.1305228], [-91.9622613, 33.1305103], [-91.9626472, 33.1305022], [-91.9626409, 33.1302903], [-91.9624376, 33.1302945], [-91.9624329, 33.130136], [-91.962268, 33.1301395], [-91.9622729, 33.1303015], [-91.9621626, 33.1303038], [-91.9621602, 33.1302238], [-91.9620213, 33.1302267], [-91.9620238, 33.1303111], [-91.9618978, 33.1303137]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000000a46cabb8ffd56c042dc8b1eae90404087acc9ae8ffd56c055c9b6c2aa904040ed94b31c8dfd56c0857b65deaa904040b80b282f8dfd56c05f4b23c1af90404059db148f8bfd56c0ff42ead1af9040401215aa9b8bfd56c03f26080db3904040a087da368cfd56c098295206b3904040358ccc6d8cfd56c0f68ab84ac1904040316eb42d94fd56c0d3b4d5f6c09040408555061f94fd56c0c39d0b23bd9040402d4abf3390fd56c0d508fd4cbd904040aa99b51490fd56c0cd920035b5904040968cadb195fd56c0f1b09af8b4904040366d6bb095fd56c04425bf8fb4904040816500039cfd56c02d87cc4bb4904040b0d293e89bfd56c036be405aad904040351ce09398fd56c0a12c7c7dad9040400b86298098fd56c02104e44ba8904040307f85cc95fd56c07a354069a8904040efd412e195fd56c0548f34b8ad904040cc1b711294fd56c0b3c57fcbad904040d220600894fd56c09714692cab9040408c63c9c191fd56c073c8bc44ab90404050be45cc91fd56c02467bc08ae9040400a46cabb8ffd56c042dc8b1eae904040",-91.96207129,33.13041772)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: five documented masses, linear N-S, fronts east to Main St
    s.walls(10.0,34.0,38.0,52.5,0,5.6); s.roof_gable(10.0,34.0,38.0,52.5,5.6,9.2,axis='u',over=0.3)  # fellowship hall
    s.walls(12.0,35.5,19.0,35.0,0,5.6); s.roof_gable(12.0,35.5,19.0,35.0,5.6,9.4,axis='u',over=0.3)  # chapel wing
    s.walls(6.0,35.0,-6.0,16.0,0,6.2); s.roof_gable(6.0,35.0,-6.0,16.0,6.2,11.2,axis='u',over=0.3)  # sanctuary
    s.walls(12.0,35.5,-21.0,-9.0,0,5.4); s.roof_hip(12.0,35.5,-21.0,-9.0,5.4,8.8,5.0,over=0.3)  # Yarborough wing
    s.walls(14.0,37.0,-30.5,-24.0,0,4.6); s.roof_hip(14.0,37.0,-30.5,-24.0,4.6,7.2,3.2,over=0.3)  # daycare wing
    for v0,v1 in ((35.0,38.0),(16.0,19.0),(-9.0,-6.0),(-24.0,-21.0)):
        s.walls(27.0,35.0,v0,v1,0,4.2); s.roof_gable(27.0,35.0,v0,v1,4.2,6.0,axis='v',over=0.25)  # loggias/hallway
    # STAGE2 openings/features
    E=((35.0,-6.0),(35.0,16.0))
    s.win(E,0.5,2.4,0.2,4.6,'gothic')  # recessed pointed-arch sanctuary entry
    for seg in (((6.0,16.0),(35.0,16.0)),((35.0,-6.0),(6.0,-6.0))):
        for t in (0.22,0.38,0.54,0.70,0.86): s.win(seg,t,1.2,1.6,5.2,'gothic')  # five stained-glass windows
    for v0,v1 in ((35.0,38.0),(16.0,19.0),(-9.0,-6.0)):
        seg=((35.0,v0),(35.0,v1))
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,0.55,0.4,3.4,'gothic')  # four loggia arches (read)
    for cu,cv,hh in ((35.5,27.0,5.6),(34.0,45.0,5.6),(35.5,-15.0,5.4)):
        s.win(((cu,cv-4.0),(cu,cv+4.0)),0.5,1.6,0.2,3.4,'gothic')
    for seg in (((12.0,35.0),(35.5,35.0)),((35.5,-21.0),(12.0,-21.0)),((10.0,52.5),(34.0,52.5))):
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.1,1.4,3.6)
    # STAGE3 materials/refinement
    s.box(34.2,35.6,2.6,7.4,6.2,10.6,mat='wall')  # east parapet tapering to steeple (simplified)
    s.win(((35.6,2.6),(35.6,7.4)),0.5,0.9,8.2,9.8,'gothic')  # bell cut-out
    s.cone(34.9,5.0,0.55,10.6,13.0,mat='accent',seg=8)  # thin metal steeple
    for u in (12.0,18.0,24.0,30.0):
        s.box(u-0.35,u+0.35,15.7,16.35,0,5.4,mat='wall'); s.box(u-0.35,u+0.35,-6.35,-5.7,0,5.4,mat='wall')  # flat buttresses
    s.band(6.0,35.0,-6.0,16.0,1.25,1.55,mat='trim',off=0.07)  # stone beltcourse
    s.chimney(8.0,5.0,8.0,11.5,0.55,mat='accent')  # rear metal chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 13.0m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
