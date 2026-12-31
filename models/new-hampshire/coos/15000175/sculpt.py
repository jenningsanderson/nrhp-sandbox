#!/usr/bin/env python3
"""Burgess, George E., School-Notre Dame High School (15000175), 411 School St., Berlin.
Evidence: Two-story eleven-bay center section on raised foundation, Neoclassical brick, metal cornice, tapered membrane roof, low stepped parapet over center bay/entry, granite water table, rusticated first story, brick quoins second story, splayed lintels with keystones, elliptical arched second-story entry window, 1949 two-story east classroom wing (3-bay, paired 6/6), 1953-54 west classroom wing + 3-plus-story convent. Text (74pp, photos embedded) + 1-page Photos PDF.
MATCH: confident: point-in-footprint score90, name 'Notre Dame Apartments', 1123.8m2 center+wings+convent outline. GERS 1083c37c-fa96-41d1-bc3b-f2d94ca9d0a4 v2 score 90.0 dist 0.0m area 1123.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="15000175"; NAME='Burgess, George E., School-Notre Dame High School'; GERS="1083c37c-fa96-41d1-bc3b-f2d94ca9d0a4"
ANG=0; EAVE=9.0; TOTAL=10.2
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-71.1747005,44.4748275)
FOOTPRINTS=[{'gersId': '1083c37c-fa96-41d1-bc3b-f2d94ca9d0a4', 'version': 2, 'outline': [[-71.1746051, 44.4747747], [-71.1744633, 44.4747804], [-71.1744649, 44.4748], [-71.174342, 44.474805], [-71.1743545, 44.4749629], [-71.1744813, 44.4749578], [-71.1744821, 44.4749682], [-71.1747745, 44.4749563], [-71.1747732, 44.4749401], [-71.174896, 44.4749351], [-71.1748909, 44.4748716], [-71.1749968, 44.4748672], [-71.1749776, 44.4746281], [-71.1748369, 44.4746338], [-71.1748463, 44.474751], [-71.1748005, 44.4747528], [-71.1748029, 44.4747834], [-71.1747606, 44.4747851], [-71.1747592, 44.4747685], [-71.1746051, 44.4747747]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000bf8ddeba2ccb51c0eebbd86ac53c46408bf61d682acb51c01264a99ac53c464032f3d36e2acb51c00612143fc63c46406e14596b28cb51c0187d0569c63c464045dac69f28cb51c01b289595cb3c4640de509db32acb51c074fdcc6acb3c4640324ff8b62acb51c0ebd10ac2cb3c46402f6b62812fcb51c0bcc3375ecb3c4640e88dee7b2fcb51c08c8752d6ca3c4640e10cfe7e31cb51c07b1c61acca3c46408df7996931cb51c04ce6b397c83c4640e639c72533cb51c0b7f8ca72c83c464016623fd532cb51c09da1139dc03c464094e81b8730cb51c0c149e4ccc03c4640e71489ae30cb51c0245f09a4c43c4640c4b46fee2fcb51c09bd722b3c43c4640beaf80f82fcb51c083d7d3b3c53c4640476815472fcb51c0659016c2c53c4640352b36412fcb51c0e355d636c53c4640bf8ddeba2ccb51c0eebbd86ac53c4640",-71.1747005,44.4748275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: convent lowered below centre parapet, wings
    # articulated (paired 6/6 sash, west-wing windows), rusticated
    # first story, second-story quoins, splayed keystoned lintels.
    s.walls(-8,17,-6,14,0,9.0); s.box(-8,17,-6,14,9.0,9.5,mat='roof')  # 11-bay center
    s.walls(17,28,-3,15,0,8.6); s.box(17,28,-3,15,8.6,9.1,mat='roof')  # 1949 east wing
    s.walls(-23,-11,-21,4,0,10.0); s.box(-23,-11,-21,4,10.0,10.4,mat='roof')  # convent, lowered
    s.walls(-15,-8,-6,12,0,8.6); s.box(-15,-8,-6,12,8.6,9.1,mat='roof')  # west classroom wing
    F=((-8,-6),(17,-6))
    for i in range(11):
        t=(i+0.5)/11; u=-8+25*t
        if i!=5: s.win(F,t,1.15,1.6,4.2)
        s.win(F,t,1.15,5.4,8.2,'arch' if i==5 else 'rect')
        # splayed lintel + keystone over each front window, both stories
        for z in (4.2,8.2):
            if i==5 and z==4.2: continue
            s.box(u-0.85,u+0.85,-6.22,-5.95,z+0.08,z+0.34,mat='trim')
            s.box(u-0.16,u+0.16,-6.3,-5.95,z+0.08,z+0.55,mat='trim')  # keystone
    s.win(F,0.5,1.9,0.8,3.9,'door')
    # wings: paired 6/6 sash per bay (two narrow lights), both stories
    for cu in (19.5,22.5,25.5):
        for du in (-0.55,0.55):
            s.win(((cu+du-0.4,-3),(cu+du+0.4,-3)),0.5,0.8,1.6,4.0)
            s.win(((cu+du-0.4,-3),(cu+du+0.4,-3)),0.5,0.8,5.2,7.8)
            s.box(cu+du-0.55,cu+du+0.55,-3.2,-2.95,7.88,8.12,mat='trim')  # lintel
    for t in (0.25,0.55,0.85):  # west classroom wing front (was blank slab)
        for du in (-0.5,0.5):
            u=-15+7*t+du
            s.win(((u-0.4,-6),(u+0.4,-6)),0.5,0.8,1.6,4.0)
            s.win(((u-0.4,-6),(u+0.4,-6)),0.5,0.8,5.2,7.8)
    for t in (0.2,0.5,0.8):  # convent south + east faces, three stories
        s.win(((-23,-21),(-11,-21)),t,1.1,1.6,4.0); s.win(((-23,-21),(-11,-21)),t,1.1,5.2,7.6)
        s.win(((-23,-21),(-11,-21)),t,1.1,8.0,9.7)
        s.win(((-11,-21),(-11,4)),t,1.1,1.6,4.0); s.win(((-11,-21),(-11,4)),t,1.1,5.2,7.6)
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(((-8,14),(17,14)),t,1.15,1.6,4.2); s.win(((-8,14),(17,14)),t,1.15,5.4,8.2)
    # rusticated first story: horizontal groove bands, centre + wings
    for z in (1.15,2.05,2.95,3.85):
        s.band(-8,17,-6,14,z,z+0.16,mat='accent',off=0.05)
        s.band(17,28,-3,15,z,z+0.16,mat='accent',off=0.05)
        s.band(-15,-8,-6,12,z,z+0.16,mat='accent',off=0.05)
    s.band(-8,17,-6,14,0,1.1,mat='trim',off=0.09)  # granite water table
    s.band(-8,17,-6,14,8.5,9.0,mat='trim',off=0.12)  # metal cornice
    s.band(17,28,-3,15,8.15,8.6,mat='trim',off=0.1)
    s.band(-15,-8,-6,12,8.15,8.6,mat='trim',off=0.1)
    s.band(-23,-11,-21,4,9.55,10.0,mat='trim',off=0.1)  # convent cornice
    # brick quoins, second story, centre corners
    for cu,cv in ((-8,-6),(17,-6),(17,14),(-8,14)):
        for i in range(5):
            z=4.7+i*0.8; w=0.9 if i%2==0 else 0.6
            s.box(cu-w/2,cu+w/2,cv-w/2,cv+w/2,z,z+0.64,mat='trim')
    # stepped parapet over entry: centre step + lower side steps
    s.box(2.5,6.5,-6.4,-5.8,9.0,10.2,mat='wall')
    s.box(0.5,2.5,-6.4,-5.8,9.0,9.7,mat='wall'); s.box(6.5,8.5,-6.4,-5.8,9.0,9.7,mat='wall')
    s.box(2.3,6.7,-6.5,-5.7,10.2,10.42,mat='trim')
    s.chimney(-6,10,9.0,11.4,1.1)
    s.steps(F,0.5,w=3.2,top=0.8,n=5)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 10.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / embedded nomination photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
