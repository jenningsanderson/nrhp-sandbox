#!/usr/bin/env python3
"""Central Pacific Railroad Depot, Lovelock (Stick/Eastlake combination depot).
Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. Large wood-frame depot
on concrete foundation, open wood platform/deck with balustered railings on
E/W/N, wood-shingle roof. Southern (baggage) portion 1.5-story, side-gable,
wide unenclosed eaves, boxcar siding in eaves, decorative weatherboard with
flat-board panel trim (sill/door/window surrounds, cornice, mid-height belt
board on gable end), eave brackets (cross braces on gable, angled pairs on
long sides); W baggage elevation two paired + one single 2/2 sash and three
12-light half-glazed doors with 3-light transoms, E two doors + two window
pairs + two 2-light half windows, S paired window + two gable half windows +
white LOVELOCK sign board + turned/jig-sawn finial. Northern portion full
two stories, front/rear-facing gable, panel trim + three belt courses with
X-panel half-timber imitation and scallop pendant course, vertical-board
upper cladding, tripartite brackets, octagonal bay with shed roof on W
(6/6 centre, 4/4 flanks), double doors NW corner, paired 2/2 second floor W,
finial + gable cross-bracing, N elevation two 2/2 first + three smaller 2/2.
MATCH FLAG (reassigned by size): top candidate 88028739 (163.5 m2, 16.8x9.7 m)
too short for two-part depot; chosen 9f78bc83 (272.1 m2, 26.7x10.1 m, 6.5 m,
score 33.5) overlapping offset trace. Anchor = ring vertex-mean.
Frame u=NE along depot (north end +u), v=NW; front/platform side -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000300"; NAME="Central Pacific Railroad Depot"; GERS="9f78bc83-4251-4196-a0ff-f5c9f982df74"
ANG=61; EAVE=6.1; TOTAL=8.6
WALL=[0.92, 0.88, 0.78, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.25, 0.18, 0.12, 1]; TEXTURE="clapboard"
ANCHOR=(-118.47366525, 40.17987765)
FOOTPRINTS=[
 {'gersId': '9f78bc83-4251-4196-a0ff-f5c9f982df74', 'version': 2, 'outline': [[-118.473642, 40.1800055], [-118.473793, 40.1797936], [-118.473689, 40.1797498], [-118.473537, 40.1799617], [-118.473642, 40.1800055]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c5008926509e5dc0d1cc936b0a174440b804e09f529e5dc0db03087a0317444065deaaeb509e5dc0353b9c0a021744408a1c226e4e9e5dc02b0428fc08174440c5008926509e5dc0d1cc936b0a174440",-118.47366525,40.17987765)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-14.2,14.2,-6.4,6.4,0,0.9,mat='trim')  # platform deck
    s.walls(-13.3,2,-5,5,0.9,4.2)  # southern baggage room
    s.roof_gable(-13.3,2,-5,5,4.2,6.8,axis='u',over=0.7)  # baggage wide eaves, trimmed
    s.walls(2,13.3,-5,5,0.9,6.1)  # northern two-story portion
    s.roof_gable(2,13.3,-5,5,6.1,8.6,axis='v',over=0.55)  # front/rear gable lowered/trimmed to photo (stage 5)
    W((-13.3,-5),(2,-5),[0.14,0.38,0.62,0.86],1.5,1.6,3.6)  # baggage front paired sash
    W((-13.3,-5),(2,-5),[0.26,0.5,0.74],1.0,0.95,3.3,'door')  # three half-glazed doors
    W((2,5),(-13.3,5),[0.2,0.55,0.85],1.5,1.6,3.6); W((2,5),(-13.3,5),[0.38,0.72],1.0,0.95,3.3,'door')
    W((-13.3,-5),(-13.3,5),[0.5],1.6,1.6,3.6); W((-13.3,-5),(-13.3,5),[0.35,0.65],0.8,4.7,5.6)  # S gable pair + half windows
    _bay=[(6.4,-5.0),(9.4,-5.0),(9.4,-5.55),(8.85,-6.15),(6.95,-6.15),(6.4,-5.55)]
    s.prism(_bay,0.9,3.9,mat='wall',cap='wall')  # truly octagonal (half-octagon) bay, W side
    s.prism([(6.3,-4.95),(9.5,-4.95),(9.5,-5.6),(8.9,-6.3),(6.9,-6.3),(6.3,-5.6)],3.9,4.2,mat='roof',cap='roof')  # bay shed roof
    W((6.95,-6.15),(8.85,-6.15),[0.5],1.1,1.5,3.5)  # 6/6 centre
    W((6.4,-5.55),(6.95,-6.15),[0.5],0.55,1.5,3.5); W((8.85,-6.15),(9.4,-5.55),[0.5],0.55,1.5,3.5)  # 4/4 angled flanks
    W((2,-5),(13.3,-5),[0.82],1.7,0.95,3.4,'door'); W((2,-5),(13.3,-5),[0.35],1.6,4.3,5.9)  # NW double doors, 2nd-fl pair
    W((13.3,-5),(13.3,5),[0.3,0.7],1.1,1.6,3.6); W((13.3,-5),(13.3,5),[0.25,0.5,0.75],0.9,4.5,5.8)  # N elevation
    W((13.3,5),(2,5),[0.3,0.65],1.2,1.6,3.6); W((13.3,5),(2,5),[0.45],1.2,4.3,5.9)
    s.band(2,13.3,-5,5,3.55,3.8,mat='accent',off=0.06); s.band(2,13.3,-5,5,4.05,4.3,mat='accent',off=0.06); s.band(2,13.3,-5,5,5.7,5.95,mat='accent',off=0.06)  # three belt courses
    s.band(-13.3,2,-5,5,3.9,4.15,mat='accent',off=0.06)  # cornice/belt trim
    for u in (3.5,6,8.5,11):  # X-panel half-timber as stepped diagonal geometry, front+rear
        for _sgn in (-1,1):
            for _i in range(3):
                _du=-0.45+_i*0.45; _h=3.82+(_i if _sgn>0 else 2-_i)*0.09
                s.box(u+_du-0.16,u+_du+0.16,-5.16,-5.03,_h,_h+0.13,mat='accent')
                s.box(u+_du-0.16,u+_du+0.16,5.03,5.16,_h,_h+0.13,mat='accent')
    for _u in [2.8+i*0.85 for i in range(12)]:  # scallop pendant course under north cornice
        s.win(((2,-5),(13.3,-5)),(_u-2)/11.3,0.34,5.38,5.68,'disc')
    s.brackets(((-13.3,-5.65),(2,-5.65)),4.15,n=14); s.brackets(((-12.7,-5.65),(2.6,-5.65)),4.15,n=14)  # paired angled eave brackets, baggage
    s.brackets(((2,-5.5),(13.3,-5.5)),6.05,n=12); s.brackets(((2.5,-5.5),(13.8,-5.5)),6.05,n=12)  # paired brackets, north
    for _u,_v in ((2.2,-5.1),(7.65,-5.1),(13.1,-5.1)):  # tripartite bracket clusters
        for _o in (-0.32,0,0.32): s.box(_u+_o-0.09,_u+_o+0.09,_v-0.09,_v+0.09,5.55,6.05,mat='accent')
    for _i in range(5):  # gable cross-bracing on front (v=-5) gable, stepped diagonals inside triangle
        _u=5.0+_i*1.35; _h=6.3+_i*0.38
        s.box(_u-0.5,_u+0.5,-5.16,-5.03,_h,_h+0.16,mat='accent')
        s.box(15.3-_u-0.5,15.3-_u+0.5,-5.16,-5.03,_h,_h+0.16,mat='accent')
    s.box(-13.55,-13.35,-1.8,1.8,4.05,4.55,mat='trim')  # LOVELOCK sign board (lettering not modelled)
    s.cone(-13.3,0,0.22,6.7,7.6,mat='accent',seg=8); s.cone(7.65,-5.35,0.22,8.5,9.35,mat='accent',seg=8)  # finials
    s.rail(((-14.2,-6.4),(14.2,-6.4)),0.9,1.85,n=28); s.rail(((14.2,-6.4),(14.2,6.4)),0.9,1.85,n=12)  # platform balustrade
    s.steps(((-13.3,-6.4),(2,-6.4)),0.5,w=2.0,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Baggage eave 4.2/ridge 6.8 m, north eave 6.1/ridge 8.6 m (stage 5, photo proportion) from Photos 1-3 proportion; Overture height 2.58 m rejected as ML roof fragment.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
